#!/usr/bin/env python3
"""
Page-এ ThemeKit (রঙ বদলানোর toggle) বসায় বা update করে — বারবার চালালেও একবারই থাকবে।

Usage:
  python3 tools/add_themekit.py demos/<নাম>/index.html demos/<নাম>/themekit.config.js

config.js-এ শুধু `window.THEMEKIT = {...};` থাকবে (presets + map)।
Kit-এর master copy: templates/themekit/themekit.html — সেটা বদলালে সব page-এ আবার চালান:
  for d in demos/*/; do [ -f $d/themekit.config.js ] && python3 tools/add_themekit.py $d/index.html $d/themekit.config.js; done
"""
import re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
KIT = (ROOT / "templates/themekit/themekit.html").read_text(encoding="utf-8")
START, END = "<!-- THEMEKIT:START -->", "<!-- THEMEKIT:END -->"

def main():
    if len(sys.argv) != 3:
        print(__doc__); sys.exit(1)
    page, cfg = Path(sys.argv[1]), Path(sys.argv[2])
    html = page.read_text(encoding="utf-8")
    block = f"{START}\n<script>\n{cfg.read_text(encoding='utf-8').strip()}\n</script>\n{KIT.strip()}\n{END}\n"
    if START in html:
        html = re.sub(re.escape(START) + r".*?" + re.escape(END) + r"\n?", lambda m: block, html, flags=re.S)
    else:
        i = html.rindex("</body>")
        html = html[:i] + block + html[i:]
    page.write_text(html, encoding="utf-8")
    print("ThemeKit ok:", page)

if __name__ == "__main__":
    main()
