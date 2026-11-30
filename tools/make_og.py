#!/usr/bin/env python3
"""
প্রতিটা demo-র share preview ছবি (OG image, 1200x630) বানায় আর <head>-এ meta tag বসায়।
Facebook/WhatsApp-এ link দিলে এই ছবি দেখায়।

Usage:  python3 tools/make_og.py            # সব demo
        python3 tools/make_og.py modhubon-fcommerce
ছবি: demos/<নাম>/og.jpg  (desktop + mobile screenshot, demo-র logo, BanglaAI branding)
নোট: Facebook-এর জন্য og:image-এ পুরো URL লাগে — hosting হলে OG_BASE বসান (নিচে)।
"""
import re, sys, json, tempfile
from pathlib import Path
from playwright.sync_api import sync_playwright
sys.path.insert(0, str(Path(__file__).resolve().parent))
from brand_assets import BRANDS
from fontshim import use_local_fonts

ROOT = Path(__file__).resolve().parent.parent
OG_BASE = ""   # যেমন "https://demo.banglaai.io/" — খালি থাকলে relative path
HIDE = ".bai-rib,.tk-btn,.tk-panel,.fab,.mbar,.call-float,.wa-float,dialog{display:none!important}*{animation:none!important;transition:none!important}.reveal{opacity:1!important;transform:none!important}"

CARD = """<!doctype html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Hind+Siliguri:wght@500;600;700&display=swap" rel="stylesheet">
<style>
*{box-sizing:border-box;margin:0}
body{width:1200px;height:630px;overflow:hidden;font-family:'Hind Siliguri','Noto Sans Bengali',sans-serif;background:#0B1533;color:#fff;position:relative}
.glow{position:absolute;border-radius:50%;filter:blur(10px)}
.g1{width:620px;height:620px;right:-120px;top:-200px;background:radial-gradient(circle,BRANDGLOW,transparent 65%)}
.g2{width:520px;height:520px;left:-200px;bottom:-260px;background:radial-gradient(circle,rgba(255,138,31,.35),transparent 65%)}
.left{position:absolute;left:64px;top:64px;width:430px}
.mark{width:84px;height:84px;border-radius:22px;display:block}
h1{margin-top:26px;font-size:60px;line-height:1.1;font-weight:700}
.tag{margin-top:10px;font-size:26px;color:#C8D0EA;font-weight:500}
.pill{display:inline-flex;align-items:center;gap:10px;margin-top:30px;background:rgba(255,138,31,.15);border:1.5px solid rgba(255,138,31,.6);color:#FFB067;border-radius:999px;padding:8px 18px;font-size:22px;font-weight:600}
.pill b{color:#fff}.pill b span{color:#FF9A3D}
.foot{position:absolute;left:64px;bottom:50px;font-size:22px;color:#C8D0EA;font-weight:600}
.foot b{color:#FFB067}
.desk{position:absolute;right:120px;top:92px;width:560px;border-radius:14px;overflow:hidden;box-shadow:0 30px 70px rgba(0,0,0,.55);border:1px solid rgba(255,255,255,.18);background:#fff}
.bar{height:26px;background:#E9ECF3;display:flex;align-items:center;gap:6px;padding:0 10px}
.bar i{width:9px;height:9px;border-radius:50%;background:#C5CAD6}
.desk img{display:block;width:100%}
.phone{position:absolute;right:56px;top:250px;width:178px;border-radius:26px;overflow:hidden;border:6px solid #11131A;box-shadow:0 30px 60px rgba(0,0,0,.6);background:#fff}
.phone img{display:block;width:100%}
</style></head><body>
<div class="glow g1"></div><div class="glow g2"></div>
<div class="left"><img class="mark" src="MARK"><h1>NAME</h1><div class="tag">TAG</div>
<div class="pill">Demo website by <b>Bangla<span>AI</span></b></div></div>
<div class="foot">www.banglaai.io &nbsp;·&nbsp; WhatsApp <b>01400857305</b></div>
<div class="desk"><div class="bar"><i></i><i></i><i></i></div><img src="DESK"></div>
<div class="phone"><img src="MOB"></div>
</body></html>"""

def meta_block(title, desc, img):
    return ("<!-- OG:START -->\n"
            f'<meta property="og:type" content="website">\n<meta property="og:title" content="{title}">\n'
            f'<meta property="og:description" content="{desc}">\n<meta property="og:image" content="{img}">\n'
            '<meta property="og:image:width" content="1200">\n<meta property="og:image:height" content="630">\n'
            '<meta name="twitter:card" content="summary_large_image">\n<!-- OG:END -->\n')

def main():
    only = sys.argv[1:]
    tmp = Path(tempfile.mkdtemp())
    with sync_playwright() as p:
        b = p.chromium.launch()
        ctx = use_local_fonts(b.new_context())
        for d, br in BRANDS.items():
            if only and d not in only: continue
            folder = ROOT / "demos" / d; page = folder / "index.html"
            url = page.as_uri()
            for name, vp in (("desk", (1280, 760)), ("mob", (390, 780))):
                pg = ctx.new_page(); pg.set_viewport_size({"width": vp[0], "height": vp[1]})
                pg.goto(url); pg.wait_for_timeout(1200); pg.add_style_tag(content=HIDE); pg.wait_for_timeout(400)
                pg.screenshot(path=str(tmp / f"{d}-{name}.png")); pg.close()
            glow = "rgba(255,138,31,.30)"
            html = (CARD.replace("BRANDGLOW", br["fg"] + "66").replace("MARK", (folder / "logo-mark.svg").as_uri())
                    .replace("NAME", br["name"]).replace("TAG", br["tag"])
                    .replace("DESK", (tmp / f"{d}-desk.png").as_uri()).replace("MOB", (tmp / f"{d}-mob.png").as_uri()))
            cf = tmp / f"{d}-card.html"; cf.write_text(html, encoding="utf-8")
            pg = ctx.new_page(); pg.set_viewport_size({"width": 1200, "height": 630}); pg.goto(cf.as_uri()); pg.wait_for_timeout(900)
            pg.screenshot(path=str(folder / "og.jpg"), type="jpeg", quality=84); pg.close()
            # meta
            s = page.read_text(encoding="utf-8")
            title = re.search(r"<title>(.*?)</title>", s, re.S).group(1).strip()
            dm = re.search(r'<meta name="description" content="([^"]*)"', s)
            desc = dm.group(1) if dm else title
            block = meta_block(title.replace('"', "&quot;"), desc, OG_BASE + "og.jpg")
            s = re.sub(r'\s*<meta property="og:[^>]*>|\s*<meta name="twitter:card"[^>]*>', "", s)
            if "<!-- OG:START -->" in s:
                s = re.sub(r"<!-- OG:START -->.*?<!-- OG:END -->\n?", lambda m: block, s, flags=re.S)
            else:
                s = s.replace("</title>", "</title>\n" + block, 1)
            page.write_text(s, encoding="utf-8")
            print("og ok:", d, (folder / "og.jpg").stat().st_size // 1024, "KB")
        b.close()

if __name__ == "__main__":
    main()
