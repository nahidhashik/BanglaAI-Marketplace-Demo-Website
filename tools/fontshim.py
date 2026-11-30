"""
Sandbox-এ Google Fonts block হয় — screenshot/OG ছবিতে তখন ভুল font আসে।
এই helper Playwright-এ Google Fonts-এর request ধরে npm-এর @fontsource file থেকে font দেয়।

একবার font install:
  mkdir -p /tmp/fonts && cd /tmp/fonts && npm init -y && npm i @fontsource/hind-siliguri @fontsource/anek-bangla \\
    @fontsource/tiro-bangla @fontsource/noto-serif-bengali @fontsource/inter @fontsource/poppins @fontsource/sora \\
    @fontsource/outfit @fontsource/dm-sans @fontsource/plus-jakarta-sans @fontsource/playfair-display \\
    @fontsource/fraunces @fontsource/bebas-neue
ব্যবহার:  from fontshim import use_local_fonts;  use_local_fonts(browser_context)
"""
import os, re
from pathlib import Path

FONT_DIR = Path(os.environ.get("FONTSOURCE_DIR", "/tmp/fonts/node_modules/@fontsource"))
FAKE = "https://fonts.gstatic.com/__local__/"
_css_cache = {}

def _css_for(family_slug):
    if family_slug in _css_cache: return _css_cache[family_slug]
    d = FONT_DIR / family_slug
    if not d.exists(): return ""
    parts = []
    for f in sorted(d.glob("*.css")):
        if re.fullmatch(r"(?:[a-z-]+-)?\d{3}(?:-italic)?\.css", f.name) and not f.name.startswith("index"):
            # শুধু subset ছাড়া weight file (400.css, 700-italic.css) — ভেতরে সব subset আছে
            if re.fullmatch(r"\d{3}(?:-italic)?\.css", f.name):
                parts.append(f.read_text().replace("./files/", FAKE + family_slug + "/files/"))
    css = "\n".join(parts); _css_cache[family_slug] = css
    return css

def use_local_fonts(ctx):
    def css_route(route):
        url = route.request.url
        fams = re.findall(r"family=([^:&]+)", url)
        css = "\n".join(_css_for(f.replace("+", "-").lower()) for f in fams)
        route.fulfill(status=200, content_type="text/css", body=css)
    def file_route(route):
        rel = route.request.url.split("/__local__/", 1)[1]
        p = FONT_DIR / rel
        if p.exists(): route.fulfill(status=200, content_type="font/woff2", body=p.read_bytes())
        else: route.abort()
    ctx.route("https://fonts.googleapis.com/**", css_route)
    ctx.route(FAKE + "**", file_route)
    return ctx
