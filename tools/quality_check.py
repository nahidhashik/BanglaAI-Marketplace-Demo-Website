#!/usr/bin/env python3
"""
Quality check for a demo landing page:
  1. Lighthouse (mobile) scores: Performance, Accessibility, Best Practices, SEO
  2. Text contrast check (WCAG AA) using Playwright

Usage:
  python3 tools/quality_check.py demos/labonno-beauty            # one demo
  python3 tools/quality_check.py --all                            # every demo
  python3 tools/quality_check.py demos/x --no-lighthouse          # contrast only
  python3 tools/quality_check.py demos/x --themes                 # ThemeKit-এর সব রঙেও contrast

Needs: pip playwright (chromium) and `npm i -g lighthouse`.
Targets: Performance >= 80, Accessibility >= 90, Best Practices >= 90, SEO >= 90,
and 0 contrast failures on solid backgrounds.
"""
import json, os, subprocess, sys, threading, http.server, socketserver, functools, shutil, tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PORT = 8765

CONTRAST_JS = r"""
() => {
  const parse = c => {
    let m = c.match(/rgba?\(([^)]+)\)/);
    if (m) { const p = m[1].split(',').map(x => parseFloat(x)); return {r:p[0], g:p[1], b:p[2], a: p.length > 3 ? p[3] : 1}; }
    m = c.match(/color\(srgb\s+([\d.e-]+)\s+([\d.e-]+)\s+([\d.e-]+)(?:\s*\/\s*([\d.e-]+))?\)/);   // color-mix() result
    if (m) return {r:+m[1]*255, g:+m[2]*255, b:+m[3]*255, a: m[4] !== undefined ? +m[4] : 1};
    return null; };
  const lum = ({r,g,b}) => { const f = v => { v /= 255; return v <= 0.03928 ? v/12.92 : Math.pow((v+0.055)/1.055, 2.4); };
    return 0.2126*f(r) + 0.7152*f(g) + 0.0722*f(b); };
  const ratio = (a,b) => { const L1 = lum(a), L2 = lum(b); return (Math.max(L1,L2)+0.05)/(Math.min(L1,L2)+0.05); };
  const bgOf = el => {
    for (let n = el; n && n !== document.documentElement; n = n.parentElement) {
      const cs = getComputedStyle(n);
      if (cs.backgroundImage && cs.backgroundImage !== 'none') return {unknown:true};
      const c = parse(cs.backgroundColor); if (c && c.a > 0.95) return c;
      if (c && c.a > 0.05) return {unknown:true};
    }
    return {r:255,g:255,b:255,a:1};
  };
  const out = []; const seen = new Set();
  const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  while (walker.nextNode()) {
    const t = walker.currentNode; const txt = t.textContent.trim(); if (!txt) continue;
    const el = t.parentElement; if (!el || seen.has(el)) continue; seen.add(el);
    const cs = getComputedStyle(el); const rect = el.getBoundingClientRect();
    if (cs.visibility === 'hidden' || cs.display === 'none' || rect.width === 0 || parseFloat(cs.opacity) === 0) continue;
    if (el.closest('[aria-hidden="true"],dialog:not([open]),script,style')) continue;
    const overImg = (() => { for (let n = el.parentElement, k = 0; n && k < 4; n = n.parentElement, k++) {
        for (const im of n.querySelectorAll('img')) { const r = im.getBoundingClientRect();
          if (r.left < rect.right && r.right > rect.left && r.top < rect.bottom && r.bottom > rect.top) return true; } } return false; })();
    if (overImg) continue;
    const fg = parse(cs.color); const bg = bgOf(el); if (!fg || bg.unknown) continue;
    const size = parseFloat(cs.fontSize), bold = parseInt(cs.fontWeight) >= 700;
    const large = size >= 24 || (bold && size >= 18.66);
    const need = large ? 3 : 4.5; const r = ratio(fg, bg);
    if (r < need) out.push({text: txt.slice(0,40), ratio: Math.round(r*100)/100, need, color: cs.color, bg: `rgb(${bg.r},${bg.g},${bg.b})`});
  }
  return out;
}
"""

def serve():
    handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(ROOT))
    class Q(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a): pass
    handler = functools.partial(Q, directory=str(ROOT))
    socketserver.TCPServer.allow_reuse_address = True
    httpd = socketserver.TCPServer(("127.0.0.1", PORT), handler)
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    return httpd

def chrome_path():
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        return p.chromium.executable_path

def lighthouse(url, chrome):
    lh = shutil.which("lighthouse")
    if not lh:
        return {"error": "lighthouse not installed (npm i -g lighthouse)"}
    out = Path(tempfile.mkdtemp()) / "lh.json"
    env = dict(os.environ, CHROME_PATH=chrome)
    cmd = [lh, url, "--quiet", "--output=json", f"--output-path={out}",
           "--only-categories=performance,accessibility,best-practices,seo",
           "--max-wait-for-load=30000", "--chrome-flags=--headless=new --no-sandbox --disable-gpu"]
    try:
        r = subprocess.run(cmd, env=env, capture_output=True, text=True, timeout=150)
    except subprocess.TimeoutExpired:
        return {"error": "timeout (150s) — page-এ কোনো external resource আটকে আছে কিনা দেখুন"}
    if not out.exists():
        return {"error": (r.stderr or r.stdout)[-300:]}
    data = json.loads(out.read_text())
    scores = {k: round((v.get("score") or 0) * 100) for k, v in data["categories"].items()}
    fails = []
    for cat in ("accessibility", "seo", "best-practices"):
        for ref in data["categories"][cat]["auditRefs"]:
            a = data["audits"][ref["id"]]
            if a.get("score") is not None and a["score"] < 1 and ref.get("weight", 0) > 0:
                items = (a.get("details") or {}).get("items") or []
                nodes = [((i.get("node") or {}).get("snippet") or "")[:90] for i in items[:3]]
                fails.append(f"{cat}: {a['title']}" + "".join(f"\n       · {n}" for n in nodes if n))
    return {"scores": scores, "fails": fails}

THEME_TESTS = [("#1E1E1E", "#FFD400"), ("#7A0019", "#00C2A8"), ("#E8F0FF", "#3366FF")]  # custom picker stress test

def contrast(url, themes=False):
    from playwright.sync_api import sync_playwright
    res = {}
    with sync_playwright() as p:
        b = p.chromium.launch()
        for w in (1366, 390):
            pg = b.new_page(viewport={"width": w, "height": 900})
            pg.goto(url); pg.wait_for_timeout(800)
            pg.evaluate("document.querySelectorAll('.reveal').forEach(e=>e.classList.add('in'))")
            pg.wait_for_timeout(700)
            res[w] = pg.evaluate(CONTRAST_JS)
            if themes and pg.evaluate("!!window.ThemeKit"):
                n = pg.evaluate("ThemeKit.count()")
                for i in range(1, n):
                    pg.evaluate(f"ThemeKit.apply({i})"); pg.wait_for_timeout(150)
                    res[f"{w} theme#{i}"] = pg.evaluate(CONTRAST_JS)
                for tb, ta in THEME_TESTS:
                    pg.evaluate(f"ThemeKit.apply(-1, {{brand:'{tb}', accent:'{ta}'}})"); pg.wait_for_timeout(150)
                    res[f"{w} custom {tb}/{ta}"] = pg.evaluate(CONTRAST_JS)
                pg.evaluate("ThemeKit.apply(0); localStorage.clear()")
            pg.close()
        b.close()
    return res

def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    flags = [a for a in sys.argv[1:] if a.startswith("--")]
    targets = sorted(p for p in (ROOT / "demos").iterdir() if (p / "index.html").exists()) if "--all" in flags \
        else [ROOT / a for a in args]
    if not targets:
        print(__doc__); sys.exit(1)
    httpd = serve()
    chrome = chrome_path()
    for t in targets:
        rel = t.relative_to(ROOT).as_posix()
        # multi-page site: demos/x/about.html-এর মতো নির্দিষ্ট page-ও দেওয়া যায়
        url = f"http://127.0.0.1:{PORT}/{rel}" if rel.endswith(".html") else f"http://127.0.0.1:{PORT}/{rel}/index.html"
        print(f"\n=== {rel} ===")
        if "--no-lighthouse" not in flags:
            lh = lighthouse(url, chrome)
            if "error" in lh:
                print("  Lighthouse error:", lh["error"])
            else:
                s = lh["scores"]
                print(f"  Lighthouse (mobile): Performance {s.get('performance')} | Accessibility {s.get('accessibility')} | Best Practices {s.get('best-practices')} | SEO {s.get('seo')}")
                for f in lh["fails"][:12]:
                    print("   -", f)
        c = contrast(url, themes="--themes" in flags)
        for w, items in c.items():
            print(f"  Contrast @ {w}: {len(items)} problem(s)")
            for i in items[:10]:
                print(f"   - \"{i['text']}\" ratio {i['ratio']} (need {i['need']}) {i['color']} on {i['bg']}")
    httpd.shutdown()

if __name__ == "__main__":
    main()
