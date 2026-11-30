#!/usr/bin/env python3
"""
Page-এর CSS-এ সরাসরি লেখা রঙগুলোকে :root variable-এর color-mix()-এ রূপান্তর করে,
যাতে ThemeKit variable বদলালে সেই tint/glow/shadow-ও বদলায়। আসল চেহারা প্রায় হুবহু থাকে।

Usage:
  python3 tools/themeify.py demos/<নাম>/index.html --vars=--navy,--blue,--orange [--alias=255,107,74:--coral] [--dry]

--vars   : কোন variable-গুলো ধরে tint খুঁজবে (brand/accent ধরনের; ink/muted দেবেন না)
--alias  : পুরনো রঙের rgba (যেমন আগে গাঢ় করার আগের coral) কোন variable ধরবে
নিয়ম:
  hex  ≈ var হুবহু                  → var(--x)
  hex  ≈ var + সাদা/কালো মিশ্রণ     → color-mix(in srgb,var(--x) P%,white|black)
  rgba(r,g,b,a) ≈ var বা alias      → color-mix(in srgb,var(--x) A%,transparent)
যা মেলে না তা রিপোর্ট করে — সেগুলো হাতে দেখুন (সাধারণত success-green, social রঙ — ওগুলো থাকুক)।
"""
import re, sys, math
from pathlib import Path

SKIP = {'1877F2','FDF497','FD5949','D6249F','285AEB','FF0000','25D366','0A66C2','229ED9'}  # social brand রঙ

def hx(h):
    h = h.lstrip('#')
    if len(h) == 3: h = ''.join(c*2 for c in h)
    return tuple(int(h[i:i+2], 16) for i in (0, 2, 4))

def dist(a, b): return math.sqrt(sum((x-y)**2 for x, y in zip(a, b)))

def best_mix(target, base, end):
    # target ≈ base*p + end*(1-p)
    num = sum((t-e)*(b-e) for t, b, e in zip(target, base, end))
    den = sum((b-e)**2 for b, e in zip(base, end)) or 1
    p = max(0.0, min(1.0, num/den))
    mixed = tuple(b*p + e*(1-p) for b, e in zip(base, end))
    return p, dist(mixed, target)

def main():
    args = sys.argv[1:]
    page = Path([a for a in args if not a.startswith('--')][0])
    opt = dict(a[2:].split('=', 1) for a in args if a.startswith('--') and '=' in a)
    dry = '--dry' in args
    names = [v.strip() for v in opt.get('vars', '').split(',') if v.strip()]
    aliases = {}
    for a in opt.get('alias', '').split(';'):
        if ':' in a:
            rgb, v = a.split(':'); aliases[tuple(int(x) for x in rgb.split(','))] = v
    s = page.read_text(encoding='utf-8')
    a, b = s.index('<style>'), s.index('</style>')
    css = s[a:b]
    root_m = re.search(r':root\{[^}]*\}', css)
    root = root_m.group(0)
    vals = {}
    for n in names:
        m = re.search(re.escape(n) + r':\s*(#[0-9A-Fa-f]{3,6})', root)
        if m: vals[n] = hx(m.group(1))
    body = css[:root_m.start()] + "\0ROOT\0" + css[root_m.end():]
    report, changed = [], 0

    def conv_hex(m):
        nonlocal changed
        h = m.group(0); t = hx(h)
        if h.upper().lstrip('#') in SKIP: return h
        best = None
        for n, v in vals.items():
            if dist(t, v) < 2.5: return f"var({n})"
            for end, word in (((255,255,255), 'white'), ((0,0,0), 'black')):
                p, e = best_mix(t, v, end)
                if 0.03 <= p <= 0.97 and e < 14 and (best is None or e < best[0]):
                    best = (e, f"color-mix(in srgb,var({n}) {round(p*100)}%,{word})")
        if best: changed += 1; return best[1]
        report.append(h); return h

    def conv_rgba(m):
        nonlocal changed
        r, g, bb, al = m.group(1), m.group(2), m.group(3), m.group(4)
        t = (int(r), int(g), int(bb)); al = float(al)
        if t in ((255,255,255), (0,0,0)): return m.group(0)
        if t in aliases:
            changed += 1; return f"color-mix(in srgb,var({aliases[t]}) {round(al*100)}%,transparent)"
        cand = sorted((dist(t, v), n) for n, v in vals.items())
        if cand and cand[0][0] < 40:
            changed += 1; return f"color-mix(in srgb,var({cand[0][1]}) {round(al*100)}%,transparent)"
        report.append(m.group(0)); return m.group(0)

    # শুধু property value-র ভেতরের রঙ (selector/url-এর ভেতর নয়)
    out = []
    for part in re.split(r'(url\([^)]*\))', body):
        if part.startswith('url('): out.append(part); continue
        part = re.sub(r'rgba\(\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)\s*,\s*([0-9.]+)\s*\)', conv_rgba, part)
        part = re.sub(r'(?<=[:\s,(])#[0-9A-Fa-f]{6}\b|(?<=[:\s,(])#[0-9A-Fa-f]{3}\b(?![0-9A-Fa-f])', conv_hex, part)
        out.append(part)
    body = ''.join(out).replace("\0ROOT\0", root)
    print(f"{page}: {changed} রঙ variable-এ আনা হয়েছে")
    keep = sorted(set(report) - {'#fff', '#FFF', '#ffffff', '#FFFFFF', '#000', '#000000'})
    if keep: print("  হাতে দেখুন (বদলায়নি):", ', '.join(keep))
    if not dry:
        page.write_text(s[:a] + body + s[b:], encoding='utf-8')

if __name__ == '__main__':
    main()
