"""Export-proof single file: img/... ছবিগুলো base64 data URI হিসেবে HTML-এর ভেতরে বসায়।
Artifact export / download করলে শুধু একটা .html যায় — তাই ছবি আলাদা folder-এ থাকলে দেখায় না।
ব্যবহার: python3 tools/standalone.py            # সব demo → dist/<demo>/index.html
"""
import base64, re, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
MIME = {".webp": "image/webp", ".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".png": "image/png", ".svg": "image/svg+xml"}
def build(d, page="index.html"):
    src = d / page; html = src.read_text(encoding="utf-8"); miss = []
    def rep(m):
        p = d / m.group(1)
        if not p.exists(): miss.append(m.group(1)); return m.group(0)
        return "data:%s;base64,%s" % (MIME[p.suffix.lower()], base64.b64encode(p.read_bytes()).decode())
    out = re.sub(r"(?<=[\"'(])(img/[A-Za-z0-9_.\-/]+\.(?:webp|jpe?g|png|svg))(?=[\"')])", rep, html)
    # JS template-এ বানানো path (যেমন `img/poster-${id}.webp`) — বাকি ছবিগুলো map-এ রেখে src বদলে দেওয়া
    # JS template-এ img/${...} থাকলে HTML-এ আগে থেকে থাকা ছবিও template দিয়ে আবার আসতে পারে (যেমন hero ছবি মেনু card-এও) — তখন সব ছবি map-এ রাখা
    dyn = re.search(r"img/[^\"'`<>]*\$\{", html) is not None
    rest = [f for f in sorted((d / "img").glob("*")) if f.suffix.lower() in MIME ] if (d / "img").exists() and dyn else []
    if rest:
        mp = ",".join('"img/%s":"data:%s;base64,%s"' % (f.name, MIME[f.suffix.lower()], base64.b64encode(f.read_bytes()).decode()) for f in rest)
        js = ('<script>/*STANDALONE*/(function(){var M={%s};function fx(n){if(n.tagName==="IMG"){var s=n.getAttribute("src");if(s&&M[s])n.setAttribute("src",M[s]);}'
              'if(n.querySelectorAll)n.querySelectorAll("img[src^=\'img/\']").forEach(fx);}'
              'new MutationObserver(function(r){r.forEach(function(x){x.addedNodes.forEach(function(n){if(n.nodeType===1)fx(n);});if(x.type==="attributes")fx(x.target);});})'
              '.observe(document.documentElement,{childList:true,subtree:true,attributes:true,attributeFilter:["src"]});})();</script>') % mp
        out = out.replace("</head>", js + "\n</head>", 1)
    dst = ROOT / "dist" / d.name / page; dst.parent.mkdir(parents=True, exist_ok=True)
    dst.write_text(out, encoding="utf-8")
    left = re.findall(r"[\"'(]img/[^\"')]+", out)
    print(f"{d.name + ('/' + page if page != 'index.html' else ''):22} {len(html)//1024:5}KB → {len(out)//1024:5}KB  missing={miss} left={len(left)}")
dirs = [ROOT / "demos" / a for a in sys.argv[1:]] or sorted(p for p in (ROOT / "demos").iterdir() if (p / "index.html").exists())
for d in dirs:
    # multi-page site: folder-এর সব .html (index-blue.html-এর মতো variant বাদ — শুধু index.html থাকলে সেটাই)
    pages = sorted(p.name for p in d.glob("*.html")) if (d / "src" / "build.py").exists() else ["index.html"] + (["admin.html"] if (d / "admin.html").exists() else [])
    for pg in pages: build(d, pg)
