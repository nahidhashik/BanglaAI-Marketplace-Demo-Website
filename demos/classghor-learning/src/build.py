"""ক্লাসঘর (Classghor) — রেকর্ড করা ক্লাসের video learning platform (demo)।
চালান: python3 demos/classghor-learning/src/build.py
data.py-র ("বাংলা", "English") জোড়াগুলো নিজে থেকে i18n dict-এ যায়; বাকি UI লেখা i18n.en.json-এ।
"""
import json, html, pathlib, subprocess, sys, re
SRC = pathlib.Path(__file__).resolve().parent
OUT = SRC.parent
ROOT = OUT.parent.parent
sys.path.insert(0, str(SRC))
from data import INSTRUCTORS, COURSES, PLANS, QUOTES, FAQ

BRAND, BRAND_EN, PFX = "ক্লাসঘর", "Classghor", "classghor"
CSS = (SRC / "style.css").read_text(encoding="utf-8")
APP_JS = (SRC / "app.js").read_text(encoding="utf-8")
PAGE_JS = (SRC / "pages.js").read_text(encoding="utf-8")
BN = str.maketrans("0123456789", "০১২৩৪৫৬৭৮৯")
def bn(x): return str(x).translate(BN)
def tk(n): return "৳" + bn(f"{n:,}")
esc = html.escape
AUTO = {}
def B(p):
    """("বাংলা","English") → বাংলা, আর জোড়াটা i18n-এর জন্য মনে রাখে।"""
    if isinstance(p, tuple):
        if p[0] != p[1]: AUTO[p[0]] = p[1]
        return p[0]
    return p

# ---------------- data প্রস্তুত ----------------
INS = {t["id"]: t for t in INSTRUCTORS}
CI = {c["id"]: c for c in COURSES}
ALL = []
for c in COURSES:
    for i, l in enumerate(c["lessons"]):
        l.update(id=f'{c["id"]}-{i + 1}', num=i + 1, c=c)
        ALL.append(l)
LI = {l["id"]: l for l in ALL}
def secs(d): m, s = d.split(":"); return int(m) * 60 + int(s)
def mins(sec): return f"{round(sec / 60)} মিনিট"
for c in COURSES: c["total"] = sum(secs(l["dur"]) for l in c["lessons"])
NEW_IDS = ["fbmarketing-3", "python-3", "design-3", "english-3", "freelance-3", "excel-3"]   # "নতুন ভিডিও"
POP_IDS = ["excel-1", "freelance-1", "design-2", "english-1", "fbmarketing-2", "python-1"]

# ---------------- icons ----------------
P = {
 "home": '<path d="M3 11l9-7 9 7"/><path d="M5 10v10h14V10"/><path d="M10 20v-6h4v6"/>',
 "grid": '<rect x="3" y="3" width="7" height="7" rx="1.5"/><rect x="14" y="3" width="7" height="7" rx="1.5"/><rect x="3" y="14" width="7" height="7" rx="1.5"/><rect x="14" y="14" width="7" height="7" rx="1.5"/>',
 "book": '<path d="M4 5a2 2 0 0 1 2-2h13v16H6a2 2 0 0 0-2 2z"/><path d="M4 19V5"/><path d="M8 7h7"/>',
 "chart": '<path d="M4 20V10"/><path d="M10 20V4"/><path d="M16 20v-7"/><path d="M22 20H2"/>',
 "play": '<path d="M7 4.5v15l12.5-7.5z" fill="currentColor" stroke="none"/>',
 "playo": '<circle cx="12" cy="12" r="9"/><path d="M10 8.5v7l6-3.5z"/>',
 "user": '<circle cx="12" cy="8" r="4"/><path d="M4 21c1.5-4 4.5-6 8-6s6.5 2 8 6"/>',
 "search": '<circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4"/>',
 "mic": '<rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5 11a7 7 0 0 0 14 0"/><path d="M12 18v3"/>',
 "bell": '<path d="M6 16V11a6 6 0 0 1 12 0v5l2 2H4z"/><path d="M10 21h4"/>',
 "check": '<path d="M5 12.5l4.5 4.5L19 7.5"/>',
 "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 "file": '<path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5"/><path d="M9 13h6M9 17h4"/>',
 "dl": '<path d="M12 4v11"/><path d="M7 11l5 5 5-5"/><path d="M5 20h14"/>',
 "lock": '<rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/>',
 "crown": '<path d="M3 8l4.5 4L12 5l4.5 7L21 8l-2 11H5z"/>',
 "help": '<circle cx="12" cy="12" r="9"/><path d="M9.5 9a2.5 2.5 0 1 1 3.5 2.3c-.7.3-1 .9-1 1.7"/><path d="M12 17h.01"/>',
 "flag": '<path d="M5 21V4"/><path d="M5 4h11l-2 4 2 4H5"/>',
 "msg": '<path d="M4 5h16v11H8l-4 4z"/>',
 "menu": '<path d="M4 7h16M4 12h16M4 17h16"/>',
 "x": '<path d="M6 6l12 12M18 6L6 18"/>',
 "left": '<path d="M15 6l-6 6 6 6"/>', "right": '<path d="M9 6l6 6-6 6"/>',
 "pen": '<path d="M4 20h4L19 9l-4-4L4 16z"/><path d="M13.5 6.5l4 4"/>',
 "list": '<path d="M9 6h11M9 12h11M9 18h11"/><path d="M4 6h.01M4 12h.01M4 18h.01"/>',
 "award": '<circle cx="12" cy="9" r="6"/><path d="M8.5 14L7 22l5-3 5 3-1.5-8"/>',
 "target": '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1.5"/>',
 "link": '<path d="M10 14a4 4 0 0 0 5.7 0l3-3a4 4 0 0 0-5.7-5.7l-1 1"/><path d="M14 10a4 4 0 0 0-5.7 0l-3 3a4 4 0 0 0 5.7 5.7l1-1"/>',
 "users": '<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20c1-3.5 3.5-5 6.5-5s5.5 1.5 6.5 5"/><circle cx="17" cy="9" r="2.5"/><path d="M17 14c2.3 0 4 1.3 4.6 4"/>',
 "info": '<circle cx="12" cy="12" r="9"/><path d="M12 11v6"/><path d="M12 7.5h.01"/>',
 "spark": '<path d="M12 3l2 6 6 2-6 2-2 6-2-6-6-2 6-2z"/>',
 "quiz": '<rect x="4" y="3" width="16" height="18" rx="2"/><path d="M8 8h8M8 12h8M8 16h5"/>',
 "steps": '<path d="M4 20h5v-5h5v-5h6"/>',
 "fb": '<path d="M14 8h3V4h-3a4 4 0 0 0-4 4v3H7v4h3v6h4v-6h3l1-4h-4V8a0 0 0 0 1 0 0z" fill="currentColor" stroke="none"/>',
 "yt": '<rect x="2" y="5" width="20" height="14" rx="4" fill="currentColor" stroke="none"/><path d="M10 9v6l5-3z" fill="#fff" stroke="none"/>',
 "ig": '<rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="currentColor"/>',
 "wa": '<path d="M4 20l1.3-4A8 8 0 1 1 8 18.7z"/><path d="M9 9.5c.5 2 2.5 4 4.5 4.5l1.2-1.1 1.8.9-.4 1.7c-3.4.3-7.4-3.7-7.1-7.1l1.7-.4.9 1.8z" fill="currentColor" stroke="none"/>',
 "in": '<rect x="3" y="3" width="18" height="18" rx="3"/><path d="M8 10v7M8 7v.01M12 17v-4a2 2 0 0 1 4 0v4M12 10v7"/>',
}
def ic(n, s=20, w=2): return f'<svg width="{s}" height="{s}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{P[n]}</svg>'
MARK = '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="5" width="18" height="13" rx="3"/><path d="M10.5 9v5l4-2.5z" fill="currentColor"/><path d="M8 21h8"/></svg>'

def ph(img, alt="", w=800, h=450, lazy=True, cls="", color="#EA5B24"):
    alt_attr = f'alt="{esc(alt)}"' if alt else 'alt=""'
    return (f'<div class="ph {cls}" style="--pc:{color}"><img src="img/{img}.webp" {alt_attr} width="{w}" height="{h}"'
            f'{" loading=\"lazy\"" if lazy else ""} decoding="async" onerror="this.remove()"><span class="pi" aria-hidden="true">{ic("playo", 34, 1.6)}</span></div>')

# ---------------- search index (বাংলা + Banglish + English) ----------------
def sidx(l):
    c = l["c"]
    return esc(" ".join([l["t"][0], l["t"][1], c["t"][0], c["t"][1], c["cat"][0], c["cat"][1], c["kw"], INS[c["ins"]]["n"][0], INS[c["ins"]]["n"][1]] + [g[0] for g in l["gl"]]).lower())

# ---------------- cards ----------------
def vc(l, lazy=True):
    c = l["c"]
    tag = f'<span class="fr" data-free-tag>ফ্রি</span>' if l["free"] else f'<span class="pro" data-pro-tag>{ic("crown", 13, 2.2)} Pro</span>'
    return f'''<article class="vc" data-l="{l["id"]}" data-c="{c["id"]}" data-s="{sidx(l)}" data-new="{NEW_IDS.index(l["id"]) if l["id"] in NEW_IDS else 99}">
  <a class="vthumb" href="watch-{l["id"]}.html" aria-label="ভিডিও দেখুন: {esc(B(l["t"]))}">{ph(c["img"], "", 640, 360, lazy, color=c["color"])}<span class="ep">পর্ব {bn(l["num"])}</span><span class="dur">{bn(l["dur"])}</span><span class="pl">{ic("play", 22)}</span>{tag}<span class="pbar" aria-hidden="true"><i></i></span></a>
  <div class="vb"><a class="vcat" href="course-{c["id"]}.html" style="--cc:{c["color"]}">{B(c["t"])}</a><h3><a href="watch-{l["id"]}.html">{B(l["t"])}</a></h3>
  <div class="vmeta"><span>{ic("book", 15)} Ebook</span><span>{ic("list", 15)} গাইডলাইন</span><span data-vdone hidden>{ic("check", 15, 2.6)} দেখা শেষ</span></div></div></article>'''

def cc(c, lazy=True):
    t = INS[c["ins"]]
    return f'''<article class="cc" data-c="{c["id"]}" style="--cc:{c["color"]}">
  <a class="cthumb" href="course-{c["id"]}.html" tabindex="-1" aria-hidden="true">{ph(c["img"], "", 640, 360, lazy, color=c["color"])}<span class="lvl">{B(c["lvl"])}</span></a>
  <div class="cb"><span class="ccat">{B(c["cat"])}</span><h3><a href="course-{c["id"]}.html">{B(c["t"])}</a></h3><p>{B(c["d"])}</p>
  <div class="cmeta"><span>{ic("playo", 15)} {bn(len(c["lessons"]))}টা ভিডিও</span><span>{ic("clock", 15)} {bn(mins(c["total"]))}</span><span>{ic("book", 15)} {bn(len(c["lessons"]))}টা ebook</span></div>
  <div class="cfoot"><span class="ins">{ph(t["img"], "", 80, 80, lazy, "av", c["color"])}{B(t["n"])}</span><span class="cprog" data-cprog aria-hidden="true"><i></i></span></div></div></article>'''

def head(eb, h2, sub="", right=""):
    return f'<div class="sh reveal"><div>{f"<span class=\"eb\">{eb}</span>" if eb else ""}<h2>{h2}</h2>{f"<p>{sub}</p>" if sub else ""}</div>{right}</div>'

def crumbs(items):
    return '<nav class="crumbs" aria-label="আপনি এখানে">' + ' <span aria-hidden="true">›</span> '.join(f'<a href="{h}">{t}</a>' if h else f'<span aria-current="page">{t}</span>' for h, t in items) + '</nav>'

def social():
    return f'''<div class="social" aria-label="Social media"><a href="#" aria-label="Facebook">{ic("fb", 18)}</a><a href="#" aria-label="YouTube">{ic("yt", 18)}</a><a href="#" aria-label="Instagram">{ic("ig", 18)}</a><a href="#" aria-label="LinkedIn">{ic("in", 18)}</a><a href="#" aria-label="WhatsApp">{ic("wa", 18)}</a></div>'''

# ---------------- shell ----------------
SIDE_MAIN = [("index.html", "home", "হোম"), ("courses.html", "grid", "সব কোর্স"), ("ebooks.html", "book", "Ebook লাইব্রেরি"), ("learning.html", "chart", "আমার শেখা")]
SIDE_HELP = [("plans.html", "crown", "Plan ও দাম"), ("instructors.html", "users", "Instructor"), ("faq.html", "help", "প্রশ্নোত্তর"), ("report.html", "flag", "সমস্যা জানান"), ("help.html", "msg", "সাহায্য ও যোগাযোগ")]

def shell(cur, body):
    def a(h, i, l):
        on = cur == h or (h == "courses.html" and (cur.startswith("course-") or cur.startswith("watch")))
        return f'<a href="{h}"{" aria-current=\"page\"" if on else ""}>{ic(i, 20)}<span>{l}</span></a>'
    def ca(c):
        on = cur == f'course-{c["id"]}.html' or cur.startswith(f'watch-{c["id"]}-')
        return f'<a href="course-{c["id"]}.html" class="sc"{" aria-current=\"page\"" if on else ""}><i style="--cc:{c["color"]}" aria-hidden="true"></i><span>{B(c["t"])}</span></a>'
    tabs = [("index.html", "home", "হোম"), ("courses.html", "grid", "কোর্স"), ("learning.html", "chart", "আমার শেখা"), ("ebooks.html", "book", "Ebook")]
    return f'''<a class="skip" href="#main">মূল অংশে যান</a>
<div class="app">
<aside class="side" id="side" aria-label="সাইডবার">
  <div class="sbrand"><a class="logo" href="index.html" aria-label="{BRAND} — হোম"><span class="mk" data-brand-logo>{MARK}</span><span class="lt"><b data-brand-name>{BRAND}</b><small>Recorded Classes</small></span></a>
  <button class="scol" id="scol" type="button" aria-label="সাইডবার ছোট করুন" aria-pressed="false">{ic("left", 18)}</button></div>
  <nav class="snav" aria-label="প্রধান মেনু">
    <div class="sg"><span class="sgt">শুরু</span>{"".join(a(*x) for x in SIDE_MAIN)}</div>
    <div class="sg"><span class="sgt">কোর্স</span>{"".join(ca(c) for c in COURSES)}</div>
    <div class="sg"><span class="sgt">সাহায্য</span>{"".join(a(*x) for x in SIDE_HELP)}</div>
  </nav>
  <div class="sup" data-pro-hide><b>{ic("crown", 18)} Pro-তে সব ভিডিও</b><p>১৮টা ভিডিও, সব ebook আর certificate — {tk(299)}/মাস</p><a class="btn btn-acc btn-sm" href="plans.html">Pro নিন</a></div>
  <div class="sup pro-on" data-pro-show hidden><b>{ic("crown", 18)} আপনি Pro সদস্য</b><p>সব ভিডিও আর ebook খোলা।</p></div>
</aside>
<div class="scrim" id="scrim" hidden></div>
<div class="mainc">
<header class="top">
  <button class="ib burger" id="burger" type="button" aria-label="মেনু খুলুন" aria-expanded="false" aria-controls="side">{ic("menu", 22)}</button>
  <a class="logo mlogo" href="index.html" aria-label="{BRAND} — হোম"><span class="mk">{MARK}</span><b>{BRAND}</b></a>
  <form class="search" role="search" data-search><label class="sr-only" for="q-top">ভিডিও, কোর্স বা বিষয় খুঁজুন</label>{ic("search", 19)}<input id="q-top" type="search" placeholder="ভিডিও খুঁজুন — বাংলা, Banglish বা English…" autocomplete="off"><button class="mic" type="button" data-mic hidden aria-label="কথা বলে খুঁজুন">{ic("mic", 19)}</button><button class="go" type="submit" aria-label="খুঁজুন">{ic("search", 18)}</button></form>
  <div class="tr">
    <button class="ib msearch" type="button" id="msearch" aria-label="খুঁজুন">{ic("search", 21)}</button>
    <button class="langbtn" type="button" data-i18n-toggle data-i18n-skip lang="en" aria-label="View in English">EN</button>
    <div class="notif"><button class="ib" type="button" id="bell" aria-expanded="false" aria-controls="npanel" aria-label="নতুন ভিডিওর খবর">{ic("bell", 21)}<span class="dot" id="bdot" hidden></span></button>
      <div class="npanel" id="npanel" hidden><b class="nt">নতুন ভিডিও</b><div id="nlist"></div><a class="nall" href="courses.html#new">সব নতুন ভিডিও →</a></div></div>
    <a class="uchip" href="login.html" id="uchip"><span class="av">{ic("user", 18)}</span><span class="ut"><small data-uhi>স্বাগতম</small><b data-uname>Login করুন</b></span></a>
  </div>
</header>
<main id="main">
{body}
</main>
<footer class="ft"><div class="wrap">
  <div class="fgrid">
    <div class="fabout"><a class="logo" href="index.html"><span class="mk">{MARK}</span><span class="lt"><b>{BRAND}</b><small>Recorded Classes</small></span></a>
      <p>রেকর্ড করা ক্লাস, সাথে ebook আর learning guideline — নিজের সময়ে, নিজের গতিতে শিখুন (demo)।</p>{social()}</div>
    <div><h3>শিখুন</h3><ul>{"".join(f'<li><a href="course-{c["id"]}.html">{B(c["t"])}</a></li>' for c in COURSES)}</ul></div>
    <div><h3>সাহায্য</h3><ul><li><a href="plans.html">Plan ও দাম</a></li><li><a href="faq.html">প্রশ্নোত্তর</a></li><li><a href="report.html">সমস্যা জানান</a></li><li><a href="help.html">যোগাযোগ</a></li><li><a href="about.html">আমাদের কথা</a></li></ul></div>
    <div><h3>যোগাযোগ</h3><ul class="fcon"><li>অর্ডার করতে কল করুন: <a href="tel:+8801XXXXXXXXX">01XXX-XXXXXX</a></li><li>সকাল ১০টা – রাত ১০টা (প্রতিদিন)</li><li>hello@classghor.demo</li></ul>
      <div class="pay" aria-label="Payment মাধ্যম"><img src="img/pay-bkash.webp" alt="bKash" width="79" height="36" loading="lazy"><img src="img/pay-nagad.webp" alt="Nagad" width="79" height="36" loading="lazy"></div></div>
  </div>
  <div class="fbar"><span>© ২০২৬ {BRAND} (demo) · <a href="privacy.html">গোপনীয়তা</a> · <a href="terms.html">শর্তাবলি</a> · <a href="admin.html">Admin</a></span><span>Designed &amp; developed by <a href="https://www.banglaai.io" target="_blank" rel="noopener">www.banglaai.io</a></span></div>
</div></footer>
</div></div>
<nav class="tabbar" aria-label="নিচের মেনু">{"".join(f'<a href="{h}"{" aria-current=\"page\"" if cur == h else ""}>{ic(i, 21)}<span>{l}</span></a>' for h, i, l in tabs)}<button type="button" id="tabmenu">{ic("menu", 21)}<span>মেনু</span></button></nav>
<div class="toast" id="toast" role="status" aria-live="polite"></div>'''

LJS = {l["id"]: {"c": l["c"]["id"], "n": l["num"], "t": l["t"][0], "d": l["dur"], "f": l["free"]} for l in ALL}
CJS = {c["id"]: {"t": c["t"][0], "color": c["color"], "img": c["img"], "n": [l["id"] for l in c["lessons"]]} for c in COURSES}
# admin একবারও না খুললে website যেন demo নোটিশ আর coupon পায় (admin.config.js-এর seed-এর সাথে মিলিয়ে)
NT0 = [{"id": "NT-100", "title": "নতুন কোর্স আসছে: Google Sheets", "msg": "আগামী সপ্তাহে ৫টা নতুন ভিডিও — Pro সদস্যরা আগে পাবেন।", "link": "courses.html", "banner": False, "ago": 180},
       {"id": "NT-101", "title": "বিজয় দিবসের ছাড় — বার্ষিক Pro-তে ৳৫০০ কম", "msg": "Code BIJOY500 — ১৬ ডিসেম্বর পর্যন্ত।", "link": "plans.html", "banner": True, "ago": 30}]
CP0 = [{"code": "NEW20", "type": "pct", "val": 20, "plan": "pro", "until": 0, "limit": 0, "on": True, "used": 46},
       {"code": "BIJOY500", "type": "tk", "val": 500, "plan": "year", "until": "dec16", "limit": 200, "on": True, "used": 7},
       {"code": "YEAR500", "type": "tk", "val": 500, "plan": "year", "until": 0, "limit": 0, "on": True, "used": 18},
       {"code": "BACK20", "type": "pct", "val": 20, "plan": "all", "until": 0, "limit": 0, "on": True, "used": 12}]
DATA_JS = "window.CG_DATA=" + json.dumps({"L": LJS, "C": CJS, "NEW": NEW_IDS, "PFX": PFX, "NT0": NT0, "CP0": CP0}, ensure_ascii=False) + ";"

def page(fname, title, desc, body, js=""):
    return f'''<!doctype html>
<html lang="bn">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} | {BRAND} (Demo)</title>
<meta name="description" content="{esc(desc)}">
<meta name="theme-color" content="#141530">
<link rel="icon" href="data:,">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+Bengali:wght@400;500;600;700;800&family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<style>
{CSS}
</style>
</head>
<body>
{shell(fname, body)}
<script>{DATA_JS}{APP_JS}{PAGE_JS}{js}</script>
<script>{I18N_JS}</script>
</body>
</html>
'''

PAGES = {}
def plan_cards():
    out = []
    for p in PLANS:
        out.append(f'''<div class="plan reveal{" best" if p.get("best") else ""}">{'<span class="pbest">সবচেয়ে জনপ্রিয়</span>' if p.get("best") else ""}<h3>{B(p["n"])}</h3>
  <p class="pp"><b>{tk(p["p"]) if p["p"] else "৳০"}</b><span>/ {B(p["per"])}</span></p><ul>{"".join(f"<li>{ic('check', 17, 2.6)}<span>{B(x)}</span></li>" for x in p["f"])}</ul>
  {f'<a class="btn btn-line" href="courses.html">ফ্রি ভিডিও দেখুন</a>' if not p["p"] else f'<button class="btn {"btn-acc" if p.get("best") else "btn-dark"}" type="button" data-sub="{p["id"]}">{B(p["n"])} নিন</button>'}</div>''')
    return '<div class="plans">' + "".join(out) + '</div>'

def quotes():
    return '<div class="quotes">' + "".join(f'<figure class="q reveal"><span class="stars" aria-label="৫ তারা">★★★★★</span><blockquote>“{B(t)}”</blockquote><figcaption>{B(n)}</figcaption></figure>' for t, n in QUOTES) + '</div>'

def faq_html(items):
    return '<div class="faq">' + "".join(f'<details class="reveal"{" open" if i == 0 else ""}><summary>{B(q)}</summary><p>{B(a)}</p></details>' for i, (q, a) in enumerate(items)) + '</div>'

FEATS = [("playo", "রেকর্ড করা ভিডিও", "ছোট ছোট পর্ব — যেখানে থেমেছিলেন, সেখান থেকেই আবার চলে। গতি ০.৭৫× থেকে ২×।"),
         ("book", "প্রতিটা ভিডিওর ebook", "ভিডিওর সব কথা গুছিয়ে PDF-এ — পড়ুন, print করুন, offline-এ রাখুন।"),
         ("list", "Learning guideline", "শেখার লক্ষ্য, ধাপের checklist, practice task আর ছোট quiz — শেখাটা মনে থাকে।")]

# ---------------- home ----------------
HL = LI["excel-1"]
PAGES["index.html"] = ("রেকর্ড করা ক্লাস, সাথে ebook ও গাইডলাইন", "ক্লাসঘর — রেকর্ড করা ভিডিও ক্লাস, প্রতিটা ভিডিওর সাথে ebook আর learning guideline। Excel, Canva, Spoken English, Freelancing, Python আর Facebook Marketing — নিজের সময়ে শিখুন।", f'''
<section class="wrap hgrid">
  <div class="hero reveal">
    {ph("hero", "সন্ধ্যায় ল্যাপটপে অনলাইন ক্লাস দেখছেন একজন তরুণী", 1600, 900, False, "hbg", "#2E2A6B")}
    <div class="htx"><span class="eb light">{ic("spark", 15)} নিজের সময়ে, নিজের গতিতে</span>
      <h1>রেকর্ড করা ক্লাস, সাথে <em>ebook আর গাইডলাইন</em></h1>
      <p>৬টা কোর্স, ১৮টা ভিডিও — প্রতিটা ভিডিওর সাথে PDF ebook, ধাপের checklist আর ছোট quiz। প্রতিটা কোর্সের প্রথম ভিডিও ফ্রি।</p>
      <div class="hbtn"><a class="btn btn-acc" href="watch-{HL["id"]}.html">{ic("play", 18)} ফ্রি ভিডিও দেখুন</a><a class="btn btn-glass" href="courses.html">সব কোর্স দেখুন</a></div>
      <ul class="hstat"><li><b>১৮</b><span>ভিডিও</span></li><li><b>১৮</b><span>ebook</span></li><li><b>১২,৪০০+</b><span>শিক্ষার্থী (demo)</span></li></ul></div>
  </div>
  <aside class="hside reveal" aria-labelledby="new-h"><div class="hsh"><h2 id="new-h">{ic("bell", 18)} নতুন ভিডিও</h2><a href="courses.html#new">সব →</a></div>
    <div class="hnew" id="hnew">{"".join(f'<a class="hn" href="watch-{LI[i]["id"]}.html" data-l="{i}">{ph(LI[i]["c"]["img"], "", 240, 135, color=LI[i]["c"]["color"])}<span><small style="--cc:{LI[i]["c"]["color"]}">{B(LI[i]["c"]["t"])}</small><b>{B(LI[i]["t"])}</b><em>{ic("clock", 13)} {bn(LI[i]["dur"])} · {ic("book", 13)} Ebook</em></span></a>' for i in NEW_IDS[:4])}</div></aside>
</section>
<section class="wrap sec" id="cont" hidden aria-labelledby="cont-h">
  {head("", "<span id=\"cont-h\">যেখানে থেমেছিলেন</span>", "", '<a class="more" href="learning.html">আমার শেখা →</a>')}
  <div class="row" id="controw"></div>
</section>
<section class="wrap sec" aria-labelledby="f-h">
  <div class="feat reveal"><div class="ftxt"><span class="eb">প্রতিটা ভিডিওর সাথে</span><h2 id="f-h">শুধু ভিডিও না — <em>পুরো শেখার প্যাকেজ</em></h2><p>দেখা, পড়া আর নিজে করা — তিনটা একসাথে হলে শেখা মনে থাকে।</p></div>
  <div class="fitems">{"".join(f'<div class="fi"><i>{ic(i, 24)}</i><b>{t}</b><span>{d}</span></div>' for i, t, d in FEATS)}</div></div>
</section>
<section class="wrap sec" aria-labelledby="c-h">
  {head("", "<span id=\"c-h\">জনপ্রিয় কোর্স</span>", "অফিস, ডিজাইন, ভাষা, ক্যারিয়ার, কোডিং আর মার্কেটিং — কাজে লাগে এমন skill।", '<a class="more" href="courses.html">সব কোর্স →</a>')}
  <div class="cgrid">{"".join(cc(c) for c in COURSES)}</div>
</section>
<section class="wrap sec" aria-labelledby="fr-h">
  {head("", "<span id=\"fr-h\">ফ্রি দিয়ে শুরু করুন</span>", "প্রতিটা কোর্সের প্রথম ভিডিও, তার ebook আর গাইডলাইন — একদম ফ্রি।", '<div class="rnav"><button class="ib" type="button" data-scroll="-1" data-for="frrow" aria-label="আগের">' + ic("left", 18) + '</button><button class="ib" type="button" data-scroll="1" data-for="frrow" aria-label="পরের">' + ic("right", 18) + '</button></div>')}
  <div class="row" id="frrow">{"".join(vc(c["lessons"][0]) for c in COURSES)}</div>
</section>
<section class="wrap sec" aria-labelledby="pop-h">
  {head("", "<span id=\"pop-h\">সবচেয়ে বেশি দেখা</span>", "", '<div class="rnav"><button class="ib" type="button" data-scroll="-1" data-for="poprow" aria-label="আগের">' + ic("left", 18) + '</button><button class="ib" type="button" data-scroll="1" data-for="poprow" aria-label="পরের">' + ic("right", 18) + '</button></div>')}
  <div class="row" id="poprow">{"".join(vc(LI[i]) for i in POP_IDS)}</div>
</section>
<section class="wrap sec" aria-labelledby="how-h">
  {head("কীভাবে শিখবেন", "<span id=\"how-h\">৪ ধাপে একটা ভিডিও</span>")}
  <ol class="how">{"".join(f'<li class="reveal"><span class="hn2">{bn(k)}</span><i>{ic(icn, 24)}</i><b>{t}</b><span>{d}</span></li>' for k, (icn, t, d) in enumerate([("playo", "ভিডিও দেখুন", "১০–১৫ মিনিটের পর্ব, দরকার হলে গতি কমান।"), ("pen", "নোট নিন", "সময়সহ নোট — ক্লিক করলে ভিডিওর সেই জায়গায় যায়।"), ("list", "গাইডলাইন ধরে করুন", "ধাপের checklist আর practice task শেষ করুন।"), ("quiz", "Quiz দিন, ebook রাখুন", "ছোট quiz-এ যাচাই, ebook PDF রেখে দিন।")], 1))}</ol>
</section>
<section class="wrap sec" aria-labelledby="ins-h">
  {head("", "<span id=\"ins-h\">যাঁরা শেখাচ্ছেন</span>", "", '<a class="more" href="instructors.html">সবাই →</a>')}
  <div class="igrid">{"".join(f'<div class="ins reveal">{ph(t["img"], B(t["n"]), 300, 300, color="#2E2A6B")}<b>{B(t["n"])}</b><span>{B(t["role"])}</span></div>' for t in INSTRUCTORS)}</div>
</section>
<section class="wrap sec" aria-labelledby="pl-h">
  {head("Plan", "<span id=\"pl-h\">ফ্রিতে শুরু, দরকার হলে <em>Pro</em></span>", "bKash বা Nagad-এ পেমেন্ট — অর্ডার করতে কল করুন: 01XXX-XXXXXX")}
  {plan_cards()}
</section>
<section class="wrap sec">{head("শিক্ষার্থীরা বলছেন", "তাঁদের <em>অভিজ্ঞতা</em>", "Demo — কাল্পনিক মতামত।")}{quotes()}</section>
<section class="wrap sec">{head("", "সাধারণ প্রশ্ন", "", '<a class="more" href="faq.html">সব প্রশ্ন →</a>')}{faq_html(FAQ[:3])}</section>''')

# ---------------- courses (সব কোর্স + ভিডিও, filter, search) ----------------
PAGES["courses.html"] = ("সব কোর্স ও ভিডিও", "ক্লাসঘরের সব কোর্স আর ১৮টা ভিডিও — বিষয়, ফ্রি/Pro আর নতুন অনুযায়ী খুঁজুন। বাংলা, Banglish বা English-এ search করুন।", f'''
<section class="wrap pghead">{crumbs([("index.html", "হোম"), ("", "সব কোর্স")])}<h1>সব কোর্স ও <em>ভিডিও</em></h1><p>৬টা কোর্স, ১৮টা ভিডিও — প্রতিটার সাথে ebook আর গাইডলাইন।</p></section>
<section class="wrap sec tight"><div class="cgrid small">{"".join(cc(c) for c in COURSES)}</div></section>
<section class="wrap sec" aria-labelledby="all-h">
  <div class="sh"><div><h2 id="all-h">সব ভিডিও</h2><p id="vcount" aria-live="polite"></p></div></div>
  <div class="filters">
    <div class="chips" role="group" aria-label="কোর্স filter"><button class="chip" type="button" data-cf="all" aria-pressed="true">সব</button>{"".join(f'<button class="chip" type="button" data-cf="{c["id"]}" aria-pressed="false"><i style="--cc:{c["color"]}" aria-hidden="true"></i>{B(c["cat"])}</button>' for c in COURSES)}</div>
    <div class="ftools"><label class="sr-only" for="q">এই তালিকায় খুঁজুন</label><input class="inp" id="q" type="search" placeholder="নাম, বিষয় বা Banglish…">
      <label class="sr-only" for="fty">ধরন</label><select class="inp" id="fty"><option value="all">ফ্রি + Pro</option><option value="free">শুধু ফ্রি</option><option value="pro">শুধু Pro</option></select>
      <label class="sr-only" for="fso">সাজান</label><select class="inp" id="fso"><option value="course">কোর্স অনুযায়ী</option><option value="new">নতুন আগে</option><option value="short">ছোট ভিডিও আগে</option></select></div>
  </div>
  <div class="vgrid" id="vgrid">{"".join(vc(l) for l in ALL)}</div>
  <div class="empty" id="vempty" hidden><b>কিছু পাওয়া যায়নি</b><p>অন্য শব্দে খুঁজুন — যেমন "excel", "canva", "ইংরেজি" বা "freelancing"।</p><button class="btn btn-line" type="button" id="freset">সব দেখুন</button></div>
</section>''', "CG.coursesPage();")

# ---------------- course pages ----------------
for c in COURSES:
    t = INS[c["ins"]]
    rows = "".join(f'''<li class="lrow" data-l="{l["id"]}"><a href="watch-{l["id"]}.html"><span class="ln">{bn(l["num"])}</span><span class="lt2"><b>{B(l["t"])}</b><small>{ic("clock", 13)} {bn(l["dur"])} · {ic("book", 13)} Ebook · {ic("list", 13)} গাইডলাইন</small></span>{'<span class="fr">ফ্রি</span>' if l["free"] else f'<span class="pro">{ic("crown", 13, 2.2)} Pro</span>'}<span class="lst" data-lst aria-hidden="true">{ic("playo", 22)}</span></a></li>''' for l in c["lessons"])
    ebooks = "".join(f'<li><span class="ebi" style="--cc:{c["color"]}">{ic("file", 18)}</span><span><b>{B(l["t"])}</b><small>Ebook PDF · গাইডলাইন PDF</small></span><a class="btn btn-line btn-sm" href="media/ebook-{l["id"]}.pdf" target="_blank" rel="noopener" data-dl="{l["id"]}" aria-label="Ebook খুলুন: {esc(B(l["t"]))}">{ic("dl", 16)} Ebook</a></li>' for l in c["lessons"])
    PAGES[f'course-{c["id"]}.html'] = (B(c["t"]), f'{B(c["t"])} — {B(c["d"])} {bn(len(c["lessons"]))}টা ভিডিও, প্রতিটার সাথে ebook আর গাইডলাইন।', f'''
<section class="wrap chero" style="--cc:{c["color"]}">
  {ph(c["img"], "", 1280, 720, False, "chbg", c["color"])}
  <div class="chtx">{crumbs([("index.html", "হোম"), ("courses.html", "সব কোর্স"), ("", B(c["t"]))])}<span class="ccat light">{B(c["cat"])} · {B(c["lvl"])}</span><h1>{B(c["t"])}</h1><p>{B(c["d"])}</p>
    <div class="cmeta light"><span>{ic("playo", 16)} {bn(len(c["lessons"]))}টা ভিডিও</span><span>{ic("clock", 16)} {bn(mins(c["total"]))}</span><span>{ic("book", 16)} {bn(len(c["lessons"]))}টা ebook</span><span>{ic("award", 16)} Certificate (Pro)</span></div>
    <div class="hbtn"><a class="btn btn-acc" href="watch-{c["lessons"][0]["id"]}.html" data-cstart="{c["id"]}">{ic("play", 18)} <span data-cstart-t>শুরু করুন — ফ্রি</span></a><span class="cbig" data-cprog-big aria-live="polite"></span></div></div>
</section>
<section class="wrap cgrid2">
  <div>
    <div class="box reveal"><h2>যা শিখবেন</h2><ul class="outs">{"".join(f"<li>{ic('check', 18, 2.6)}<span>{B(o)}</span></li>" for o in c["out"])}</ul></div>
    <div class="box reveal"><h2>ভিডিওর তালিকা</h2><ol class="lessons" id="lessons" data-c="{c["id"]}">{rows}</ol><p class="note" id="upnote" hidden>{ic("spark", 15)} নতুন upload করা ভিডিও তালিকার শেষে।</p></div>
  </div>
  <aside>
    <div class="box insb reveal">{ph(t["img"], B(t["n"]), 160, 160, color=c["color"])}<div><span class="eb">Instructor</span><b>{B(t["n"])}</b><small>{B(t["role"])}</small></div><p>{B(t["bio"])}</p></div>
    <div class="box reveal"><h2>এই কোর্সের ebook</h2><ul class="ebl">{ebooks}</ul></div>
  </aside>
</section>
<section class="wrap sec">{head("", "অন্য কোর্সও দেখুন", "", '<a class="more" href="courses.html">সব কোর্স →</a>')}<div class="cgrid small">{"".join(cc(x) for x in COURSES if x["id"] != c["id"])[:999]}</div></section>''', f"CG.coursePage('{c['id']}');")

# ---------------- watch pages ----------------
def guide_panel(l):
    c = l["c"]
    steps = "".join(f'<li><label><input type="checkbox" data-step="{k}"><span>{B(s)}</span></label></li>' for k, s in enumerate(l["steps"]))
    q = l["quiz"]
    opts = "".join(f'<label class="qo"><input type="radio" name="qz" value="{k}"><span>{B(o)}</span></label>' for k, o in enumerate(q["o"]))
    return f'''<div class="gwrap">
  <div class="gcard"><h3>{ic("target", 19)} শেখার লক্ষ্য</h3><p class="gsub">এই ভিডিও শেষে আপনি পারবেন:</p><ul class="gobj">{"".join(f"<li>{B(p)}</li>" for p in l["pts"])}</ul></div>
  <div class="gcard"><h3>{ic("steps", 19)} ধাপে ধাপে করুন <span class="gcount" data-gcount></span></h3><ol class="gsteps" data-steps="{l["id"]}">{steps}</ol></div>
  <div class="gcard task"><h3>{ic("pen", 19)} Practice task</h3><p>{B(l["task"])}</p><label class="gdone"><input type="checkbox" data-task="{l["id"]}"> task শেষ করেছি</label></div>
  <div class="gcard"><h3>{ic("quiz", 19)} ছোট quiz</h3><fieldset class="quiz" data-quiz="{l["id"]}" data-a="{q["a"]}"><legend>{B(q["q"])}</legend>{opts}<button class="btn btn-dark btn-sm" type="button" data-qcheck>উত্তর মিলান</button><p class="qres" data-qres role="status"></p></fieldset></div>
  <a class="btn btn-line" href="media/guide-{l["id"]}.pdf" target="_blank" rel="noopener" data-dl="{l["id"]}">{ic("dl", 17)} গাইডলাইন PDF</a>
</div>'''

def ebook_panel(l):
    c = l["c"]
    return f'''<div class="ebwrap">
  <div class="ebcover" style="--cc:{c["color"]}" aria-hidden="true"><small>{BRAND} Ebook · পর্ব {bn(l["num"])}</small><b>{B(l["t"])}</b><span>{B(c["t"])}</span></div>
  <div class="ebinfo"><h3>এই ebook-এ যা আছে</h3><ol class="ebtoc"><li>ভূমিকা — ভিডিওর সারাংশ</li><li>মূল ধারণা ({bn(len(l["pts"]))}টা)</li><li>ধাপে ধাপে কাজ</li><li>উদাহরণ</li><li>অনুশীলন আর quiz</li><li>শব্দকোষ</li></ol>
    <p class="note">PDF · ৪ পাতা · বাংলায় · print করা যায়</p>
    <div class="hbtn"><a class="btn btn-acc" href="media/ebook-{l["id"]}.pdf" target="_blank" rel="noopener" data-dl="{l["id"]}">{ic("book", 17)} Ebook পড়ুন</a><a class="btn btn-line" href="media/ebook-{l["id"]}.pdf" download data-dl="{l["id"]}">{ic("dl", 17)} Download</a></div></div>
</div>'''

for l in ALL:
    c, t = l["c"], INS[l["c"]["ins"]]
    ls = c["lessons"]; i = l["num"] - 1
    prev = ls[i - 1] if i > 0 else None; nxt = ls[i + 1] if i + 1 < len(ls) else None
    pl = "".join(f'''<li><a href="watch-{x["id"]}.html" data-l="{x["id"]}"{" aria-current=\"page\"" if x["id"] == l["id"] else ""}><span class="pn">{bn(x["num"])}</span><span class="pt"><b>{B(x["t"])}</b><small>{bn(x["dur"])}{" · ফ্রি" if x["free"] else " · Pro"}</small></span><span class="ps" data-ps aria-hidden="true"></span></a></li>''' for x in ls)
    gl = "".join(f'<dt>{g[0]}</dt><dd>{B((g[2], g[3]))}</dd>' for g in l["gl"])
    PAGES[f'watch-{l["id"]}.html'] = (B(l["t"]), f'{B(l["t"])} — {B(l["sum"])} {B(c["t"])}, পর্ব {bn(l["num"])}। সাথে ebook আর learning guideline।', f'''
<div class="wrap watch">
 <div class="wmain">
  {crumbs([("index.html", "হোম"), (f'course-{c["id"]}.html', B(c["t"])), ("", f'পর্ব {bn(l["num"])}')])}
  <div class="stage" id="stage" data-l="{l["id"]}">
    <video id="vid" controls preload="metadata" playsinline poster="img/{c["img"]}.webp" aria-label="ভিডিও: {esc(B(l["t"]))}"><source src="media/v-{l["id"]}.mp4" type="video/mp4"></video>
    <div class="lock" id="lock" hidden><i>{ic("crown", 30)}</i><h2>এটা Pro ভিডিও</h2><p>এই ভিডিও, ebook আর গাইডলাইন দেখতে Pro নিন — মাসে {tk(299)}। প্রতিটা কোর্সের প্রথম ভিডিও ফ্রি।</p>
      <div class="hbtn"><a class="btn btn-acc" href="plans.html">Plan দেখুন</a><button class="btn btn-glass" type="button" data-demo-pro>Demo-তে Pro চালু করুন</button></div></div>
    <div class="resume" id="resume" hidden><span>আগের জায়গা থেকে চালাবেন? <b id="rtime"></b></span><button class="btn btn-acc btn-sm" type="button" id="rgo">চালান</button><button class="btn btn-glass btn-sm" type="button" id="rno">শুরু থেকে</button></div>
  </div>
  <div class="wbar">
    <div class="wl">{f'<a class="btn btn-line btn-sm" href="watch-{prev["id"]}.html">{ic("left", 16)} আগের</a>' if prev else ""}{f'<a class="btn btn-line btn-sm" href="watch-{nxt["id"]}.html" data-next>পরের {ic("right", 16)}</a>' if nxt else ""}</div>
    <div class="wr"><label class="spd"><span>গতি</span><select class="inp" id="spd" aria-label="ভিডিওর গতি"><option value="0.75">০.৭৫×</option><option value="1" selected>১×</option><option value="1.25">১.২৫×</option><option value="1.5">১.৫×</option><option value="2">২×</option></select></label>
      <button class="btn btn-line btn-sm" type="button" id="share">{ic("link", 16)} Link copy</button><button class="btn btn-dark btn-sm" type="button" id="done" aria-pressed="false">{ic("check", 16, 2.6)} <span>শেষ করেছি</span></button></div>
  </div>
  <h1 class="wt">{B(l["t"])}</h1>
  <div class="wmeta"><a href="course-{c["id"]}.html" style="--cc:{c["color"]}" class="vcat">{B(c["t"])}</a><span>পর্ব {bn(l["num"])}/{bn(len(ls))}</span><span>{ic("clock", 14)} {bn(l["dur"])}</span><span>{ic("user", 14)} {B(t["n"])}</span>{'<span class="fr">ফ্রি</span>' if l["free"] else f'<span class="pro">{ic("crown", 13, 2.2)} Pro</span>'}</div>
  <div class="tabs" role="tablist" aria-label="ভিডিওর সাথে">
    <button role="tab" id="t-sum" aria-controls="p-sum" aria-selected="true" type="button">{ic("info", 17)} সারাংশ</button>
    <button role="tab" id="t-guide" aria-controls="p-guide" aria-selected="false" tabindex="-1" type="button">{ic("list", 17)} গাইডলাইন</button>
    <button role="tab" id="t-ebook" aria-controls="p-ebook" aria-selected="false" tabindex="-1" type="button">{ic("book", 17)} Ebook</button>
    <button role="tab" id="t-notes" aria-controls="p-notes" aria-selected="false" tabindex="-1" type="button">{ic("pen", 17)} আমার নোট <span class="ncount" id="ncount"></span></button>
  </div>
  <div class="tpanel" role="tabpanel" id="p-sum" aria-labelledby="t-sum"><p class="lead">{B(l["sum"])}</p>
    <h3>মূল কথা</h3><ul class="pts">{"".join(f"<li>{ic('check', 17, 2.6)}<span>{B(p)}</span></li>" for p in l["pts"])}</ul>
    <div class="exbox"><b>উদাহরণ</b><p>{B(l["ex"])}</p></div><h3>শব্দকোষ</h3><dl class="gl">{gl}</dl></div>
  <div class="tpanel" role="tabpanel" id="p-guide" aria-labelledby="t-guide" hidden>{guide_panel(l)}</div>
  <div class="tpanel" role="tabpanel" id="p-ebook" aria-labelledby="t-ebook" hidden>{ebook_panel(l)}</div>
  <div class="tpanel" role="tabpanel" id="p-notes" aria-labelledby="t-notes" hidden><div class="notes">
    <label for="ntext">ভিডিওর এই মুহূর্তের নোট <span class="ntime" id="ntime">০০:০০</span></label><textarea id="ntext" class="inp" placeholder="যেমন: SUM-এর range ভুল দিলে মোট ভুল আসে"></textarea>
    <button class="btn btn-dark btn-sm" type="button" id="nsave">{ic("pen", 16)} সময়সহ সেভ</button><ul class="nlist" id="nlist"></ul><p class="note" id="nempty">এখনও কোনো নোট নেই। নোটের সময়ে ক্লিক করলে ভিডিও সেই জায়গায় যাবে।</p></div></div>
 </div>
 <aside class="wside">
  <div class="box pbox"><div class="pbh"><a href="course-{c["id"]}.html"><b>{B(c["t"])}</b></a><span id="cprog" aria-live="polite"></span></div><div class="cbar" aria-hidden="true"><i id="cbar"></i></div><ol class="plist" id="plist">{pl}</ol></div>
  <div class="box withb"><h2>এই ভিডিওর সাথে</h2>
    <a class="wi" href="media/ebook-{l["id"]}.pdf" target="_blank" rel="noopener" data-dl="{l["id"]}"><i style="--cc:{c["color"]}">{ic("book", 20)}</i><span><b>Ebook (PDF)</b><small>৪ পাতা · পড়ুন বা download করুন</small></span>{ic("dl", 18)}</a>
    <a class="wi" href="media/guide-{l["id"]}.pdf" target="_blank" rel="noopener" data-dl="{l["id"]}"><i style="--cc:{c["color"]}">{ic("list", 20)}</i><span><b>Learning guideline (PDF)</b><small>লক্ষ্য, ধাপ, task আর quiz</small></span>{ic("dl", 18)}</a>
    <a class="wi" href="report.html#{l["id"]}"><i>{ic("flag", 20)}</i><span><b>সমস্যা জানান</b><small>ভিডিও চলছে না বা ভুল তথ্য?</small></span>{ic("right", 18)}</a></div>
 </aside>
</div>''', f"CG.watchPage('{l['id']}', {json.dumps(nxt['id'] if nxt else '')});")

# upload করা ভিডিওর page (admin থেকে) — hash-এ id
PAGES["watch.html"] = ("নতুন ভিডিও", "ক্লাসঘরে admin থেকে upload করা নতুন ভিডিও — সাথে ebook আর learning guideline।", f'''
<div class="wrap watch">
 <div class="wmain">
  <nav class="crumbs" aria-label="আপনি এখানে"><a href="index.html">হোম</a> <span aria-hidden="true">›</span> <a href="#" id="ucourse">কোর্স</a> <span aria-hidden="true">›</span> <span aria-current="page">নতুন ভিডিও</span></nav>
  <div class="stage" id="stage"><video id="vid" controls preload="metadata" playsinline aria-label="ভিডিও"></video><div class="ystage" id="ystage" hidden></div>
    <div class="lock" id="lock" hidden><i>{ic("crown", 30)}</i><h2>এটা Pro ভিডিও</h2><p>এই ভিডিও, ebook আর গাইডলাইন দেখতে Pro নিন — মাসে {tk(299)}।</p><div class="hbtn"><a class="btn btn-acc" href="plans.html">Plan দেখুন</a><button class="btn btn-glass" type="button" data-demo-pro>Demo-তে Pro চালু করুন</button></div></div>
    <div class="lock" id="nofound" hidden><i>{ic("info", 30)}</i><h2>ভিডিওটা পাওয়া যায়নি</h2><p>Admin থেকে মুছে ফেলা হয়েছে, লুকানো আছে, বা অন্য browser-এ upload করা হয়েছে (demo-তে ভিডিও শুধু যে browser-এ upload হয়েছে সেখানেই থাকে)।</p><div class="hbtn"><a class="btn btn-acc" href="courses.html">সব ভিডিও দেখুন</a></div></div></div>
  <div class="wbar"><div class="wl"></div><div class="wr"><label class="spd"><span>গতি</span><select class="inp" id="spd" aria-label="ভিডিওর গতি"><option value="0.75">০.৭৫×</option><option value="1" selected>১×</option><option value="1.25">১.২৫×</option><option value="1.5">১.৫×</option><option value="2">২×</option></select></label><button class="btn btn-dark btn-sm" type="button" id="done" aria-pressed="false">{ic("check", 16, 2.6)} <span>শেষ করেছি</span></button></div></div>
  <h1 class="wt" id="utitle">নতুন ভিডিও</h1><div class="wmeta" id="umeta"></div>
  <div class="tabs" role="tablist" aria-label="ভিডিওর সাথে">
    <button role="tab" id="t-sum" aria-controls="p-sum" aria-selected="true" type="button">{ic("info", 17)} সারাংশ</button>
    <button role="tab" id="t-guide" aria-controls="p-guide" aria-selected="false" tabindex="-1" type="button">{ic("list", 17)} গাইডলাইন</button>
    <button role="tab" id="t-ebook" aria-controls="p-ebook" aria-selected="false" tabindex="-1" type="button">{ic("book", 17)} Ebook</button>
    <button role="tab" id="t-notes" aria-controls="p-notes" aria-selected="false" tabindex="-1" type="button">{ic("pen", 17)} আমার নোট <span class="ncount" id="ncount"></span></button>
  </div>
  <div class="tpanel" role="tabpanel" id="p-sum" aria-labelledby="t-sum"><p class="lead" id="usum"></p></div>
  <div class="tpanel" role="tabpanel" id="p-guide" aria-labelledby="t-guide" hidden><div class="gwrap">
    <div class="gcard"><h3>{ic("target", 19)} শেখার লক্ষ্য</h3><ul class="gobj" id="uobj"></ul></div>
    <div class="gcard"><h3>{ic("steps", 19)} ধাপে ধাপে করুন <span class="gcount" data-gcount></span></h3><ol class="gsteps" id="usteps"></ol></div>
    <div class="gcard task"><h3>{ic("pen", 19)} Practice task</h3><p id="utask"></p></div></div></div>
  <div class="tpanel" role="tabpanel" id="p-ebook" aria-labelledby="t-ebook" hidden><div class="ebwrap"><div class="ebcover" id="ucover" aria-hidden="true"><small>{BRAND} Ebook</small><b id="ucovt"></b><span id="ucovc"></span></div>
    <div class="ebinfo"><h3>Ebook</h3><p id="uebn" class="note"></p><div class="hbtn"><button class="btn btn-acc" type="button" id="uebo">{ic("book", 17)} Ebook পড়ুন</button><button class="btn btn-line" type="button" id="uebd">{ic("dl", 17)} Download</button></div></div></div></div>
  <div class="tpanel" role="tabpanel" id="p-notes" aria-labelledby="t-notes" hidden><div class="notes">
    <label for="ntext">ভিডিওর এই মুহূর্তের নোট <span class="ntime" id="ntime">০০:০০</span></label><textarea id="ntext" class="inp" placeholder="যা মনে রাখতে চান লিখুন"></textarea>
    <button class="btn btn-dark btn-sm" type="button" id="nsave">{ic("pen", 16)} সময়সহ সেভ</button><ul class="nlist" id="nlist"></ul><p class="note" id="nempty">এখনও কোনো নোট নেই।</p></div></div>
 </div>
 <aside class="wside"><div class="box pbox"><div class="pbh"><b id="ucname">কোর্স</b></div><ol class="plist" id="plist"></ol></div></aside>
</div>''', "CG.uploadPage();")

# ---------------- ebooks library ----------------
eb_cards = "".join(f'''<article class="ebc" data-c="{l["c"]["id"]}" data-l="{l["id"]}"><div class="ebcover sm" style="--cc:{l["c"]["color"]}" aria-hidden="true"><small>পর্ব {bn(l["num"])}</small><b>{B(l["t"])}</b><span>{B(l["c"]["t"])}</span></div>
  <div class="ebb"><h3>{B(l["t"])}</h3><small>{B(l["c"]["t"])} · {"ফ্রি" if l["free"] else "Pro"}</small><div class="ebbtn"><a class="btn btn-acc btn-sm" href="media/ebook-{l["id"]}.pdf" target="_blank" rel="noopener" data-dl="{l["id"]}" aria-label="Ebook পড়ুন: {esc(B(l["t"]))}">{ic("book", 15)} Ebook</a><a class="btn btn-line btn-sm" href="media/guide-{l["id"]}.pdf" target="_blank" rel="noopener" data-dl="{l["id"]}" aria-label="গাইডলাইন: {esc(B(l["t"]))}">{ic("list", 15)} গাইডলাইন</a><a class="btn btn-line btn-sm" href="watch-{l["id"]}.html" aria-label="ভিডিও দেখুন: {esc(B(l["t"]))}">{ic("play", 14)}</a></div></div></article>''' for l in ALL)
PAGES["ebooks.html"] = ("Ebook লাইব্রেরি", "ক্লাসঘরের সব ebook আর learning guideline PDF — প্রতিটা ভিডিওর জন্য একটা। পড়ুন, download করুন, print করুন।", f'''
<section class="wrap pghead">{crumbs([("index.html", "হোম"), ("", "Ebook লাইব্রেরি")])}<h1>Ebook <em>লাইব্রেরি</em></h1><p>প্রতিটা ভিডিওর ebook আর গাইডলাইন PDF এক জায়গায় — ফ্রি ভিডিওরগুলো সবাই, বাকিগুলো Pro সদস্যরা।</p></section>
<section class="wrap sec tight"><div class="chips" role="group" aria-label="কোর্স filter"><button class="chip" type="button" data-ef="all" aria-pressed="true">সব</button>{"".join(f'<button class="chip" type="button" data-ef="{c["id"]}" aria-pressed="false"><i style="--cc:{c["color"]}" aria-hidden="true"></i>{B(c["cat"])}</button>' for c in COURSES)}</div>
<div class="ebgrid" id="ebgrid">{eb_cards}</div></section>''', "CG.ebooksPage();")

# ---------------- my learning ----------------
PAGES["learning.html"] = ("আমার শেখা", "ক্লাসঘরে আপনার শেখার হিসাব — দেখা ভিডিও, কোর্সের progress, নোট, quiz আর certificate।", f'''
<section class="wrap pghead">{crumbs([("index.html", "হোম"), ("", "আমার শেখা")])}<h1>আমার <em>শেখা</em></h1><p>এই browser-এ সেভ থাকে (demo) — login করলে আসল website-এ সব device-এ পাবেন।</p></section>
<section class="wrap sec tight"><div class="stats" id="stats"></div></section>
<section class="wrap sec tight" id="lcont-s"><div class="sh"><div><h2>আবার দেখুন</h2></div></div><div class="row" id="lcont"></div><div class="empty" id="lempty" hidden><b>এখনও কোনো ভিডিও দেখা হয়নি</b><p>ফ্রি ভিডিও দিয়ে শুরু করুন — যেখানে থামবেন, এখানে দেখাবে।</p><a class="btn btn-acc" href="watch-excel-1.html">{ic("play", 16)} প্রথম ভিডিও দেখুন</a></div></section>
<section class="wrap sec tight"><div class="sh"><div><h2>কোর্সের progress</h2></div></div><div class="cplist" id="cplist"></div></section>
<section class="wrap sec tight"><div class="sh"><div><h2>Certificate</h2><p>Pro-তে কোনো কোর্সের সব ভিডিও শেষ করলে certificate পাবেন।</p></div></div><div class="certs" id="certs"></div></section>
<section class="wrap sec tight"><div class="sh"><div><h2>আমার নোট</h2></div></div><ul class="allnotes" id="allnotes"></ul></section>
<dialog class="dlg cdlg" id="cdlg" aria-labelledby="cd-t"><div class="cert" id="certbox"></div><div class="hbtn"><button class="btn btn-acc" type="button" id="cprint">Print / PDF</button><button class="btn btn-line" type="button" data-dclose>বন্ধ করুন</button></div></dialog>''', "CG.learningPage();")

# ---------------- plans ----------------
PAGES["plans.html"] = ("Plan ও দাম", "ক্লাসঘরের plan — ফ্রি, Pro মাসিক ৳২৯৯ আর Pro বার্ষিক ৳২,৪৯০। bKash বা Nagad-এ পেমেন্ট।", f'''
<section class="wrap pghead">{crumbs([("index.html", "হোম"), ("", "Plan ও দাম")])}<h1>Plan ও <em>দাম</em></h1><p>ফ্রিতে শুরু করুন। সব ভিডিও, ebook আর certificate চাইলে Pro। অর্ডার করতে কল করুন: <a href="tel:+8801XXXXXXXXX">01XXX-XXXXXX</a></p></section>
<section class="wrap sec tight">{plan_cards()}</section>
<section class="wrap sec"><div class="paybox reveal"><h2>কীভাবে টাকা দেবেন</h2><ol class="psteps"><li>Plan বেছে "নিন" চাপুন</li><li>bKash বা Nagad-এ <b>01XXX-XXXXXX</b> নম্বরে Send Money (demo)</li><li>Transaction ID লিখে জমা দিন</li><li>যাচাইয়ের পর ১ ঘণ্টার মধ্যে Pro চালু (demo-তে সাথে সাথে)</li></ol>
<div class="pay"><img src="img/pay-bkash.webp" alt="bKash" width="79" height="36" loading="lazy"><img src="img/pay-nagad.webp" alt="Nagad" width="79" height="36" loading="lazy"></div></div></section>
<section class="wrap sec">{head("", "Plan নিয়ে প্রশ্ন")}{faq_html([FAQ[2], FAQ[3], FAQ[5]])}</section>
<dialog class="dlg" id="sdlg" aria-labelledby="sd-t"><form id="sform" novalidate><h2 id="sd-t">Pro নিন</h2><p class="note" id="sd-p"></p>
  <div class="f2"><div><label for="s-name">নাম</label><input class="inp" id="s-name" required autocomplete="name"></div><div><label for="s-phone">মোবাইল</label><input class="inp" id="s-phone" required inputmode="tel" autocomplete="tel" placeholder="01XXXXXXXXX"></div></div>
  <fieldset class="pm"><legend>কীভাবে দিচ্ছেন</legend><label><input type="radio" name="pm" value="bKash" checked> <img src="img/pay-bkash.webp" alt="" width="60" height="27"> bKash</label><label><input type="radio" name="pm" value="Nagad"> <img src="img/pay-nagad.webp" alt="" width="60" height="27"> Nagad</label></fieldset>
  <p class="note">01XXX-XXXXXX নম্বরে Send Money করে Transaction ID দিন (demo)।</p>
  <div><label for="s-trx">Transaction ID</label><input class="inp" id="s-trx" required placeholder="যেমন 8N7A2KQ9" autocomplete="off"></div>
  <div><label for="cp-in">Coupon code (থাকলে)</label><div class="cprow"><input class="inp" id="cp-in" placeholder="যেমন NEW20" autocomplete="off" autocapitalize="characters"><button class="btn btn-line" type="button" id="cp-go">প্রয়োগ</button></div><p class="cpr" id="cp-r" role="status"></p></div>
  <p class="err" id="s-err" hidden>নাম, ১১ অঙ্কের মোবাইল আর Transaction ID দিন।</p>
  <div class="hbtn"><button class="btn btn-acc" type="submit">জমা দিন</button><button class="btn btn-line" type="button" data-dclose>বাতিল</button></div></form>
  <div id="s-ok" hidden><h2>ধন্যবাদ! 🎉</h2><p>আপনার অনুরোধ নম্বর <b id="s-id"></b>। যাচাইয়ের পর Pro চালু হবে — demo-তে এখনই চালু করে দেওয়া হলো।</p><div class="hbtn"><a class="btn btn-acc" href="courses.html">ভিডিও দেখুন</a></div></div></dialog>''', "CG.plansPage();")

# ---------------- instructors ----------------
PAGES["instructors.html"] = ("Instructor", "ক্লাসঘরের instructor — অফিস productivity, programming, design, English আর digital marketing-এর অভিজ্ঞ শিক্ষক।", f'''
<section class="wrap pghead">{crumbs([("index.html", "হোম"), ("", "Instructor")])}<h1>যাঁরা <em>শেখাচ্ছেন</em></h1><p>কাজের জগতের মানুষ — যা শেখান, তা নিজে প্রতিদিন করেন (demo)।</p></section>
<section class="wrap sec tight"><div class="ilist">{"".join(f'''<article class="ibig reveal">{ph(t["img"], B(t["n"]), 300, 300, color="#2E2A6B")}<div><h2>{B(t["n"])}</h2><span class="eb">{B(t["role"])}</span><p>{B(t["bio"])}</p><div class="itags">{"".join(f'<a class="vcat" href="course-{c["id"]}.html" style="--cc:{c["color"]}">{B(c["t"])}</a>' for c in COURSES if c["ins"] == t["id"])}</div></div></article>''' for t in INSTRUCTORS)}</div></section>''')

# ---------------- FAQ ----------------
PAGES["faq.html"] = ("প্রশ্নোত্তর", "ক্লাসঘর নিয়ে সাধারণ প্রশ্ন — রেকর্ড করা ভিডিও, ebook, গাইডলাইন, ফ্রি ভিডিও, পেমেন্ট আর certificate।", f'''
<section class="wrap pghead">{crumbs([("index.html", "হোম"), ("", "প্রশ্নোত্তর")])}<h1>সাধারণ <em>প্রশ্নোত্তর</em></h1><p>উত্তর না পেলে <a href="help.html">যোগাযোগ করুন</a>।</p></section>
<section class="wrap sec tight narrow">{faq_html(FAQ)}</section>''')

# ---------------- report ----------------
lesson_opts = "".join(f'<optgroup label="{B(c["t"])}">' + "".join(f'<option value="{l["id"]}">{bn(l["num"])}. {B(l["t"])}</option>' for l in c["lessons"]) + '</optgroup>' for c in COURSES)
PAGES["report.html"] = ("সমস্যা জানান", "ক্লাসঘরে কোনো ভিডিও চলছে না, ebook খুলছে না বা ভুল তথ্য? জানান — ২৪ ঘণ্টায় ঠিক করি।", f'''
<section class="wrap pghead">{crumbs([("index.html", "হোম"), ("", "সমস্যা জানান")])}<h1>সমস্যা <em>জানান</em></h1><p>ভিডিও চলছে না, ebook খুলছে না বা কোথাও ভুল? জানালে ২৪ ঘণ্টার মধ্যে ঠিক করি (demo)।</p></section>
<section class="wrap sec tight narrow"><form class="box form" id="rform" novalidate>
  <div><label for="r-l">কোন ভিডিও</label><select class="inp" id="r-l"><option value="">— বাছুন —</option>{lesson_opts}<option value="other">অন্য কিছু / পুরো website</option></select></div>
  <fieldset class="rtype"><legend>সমস্যার ধরন</legend>{"".join(f'<label><input type="radio" name="rt" value="{v}"{" checked" if k == 0 else ""}> {v}</label>' for k, v in enumerate(["ভিডিও চলছে না", "Ebook খুলছে না", "গাইডলাইনে ভুল", "শব্দ বা ছবি সমস্যা", "অন্য কিছু"]))}</fieldset>
  <div><label for="r-msg">বিস্তারিত</label><textarea class="inp" id="r-msg" required placeholder="কোন জায়গায়, কোন device-এ সমস্যা হচ্ছে"></textarea></div>
  <div class="f2"><div><label for="r-name">নাম</label><input class="inp" id="r-name" autocomplete="name"></div><div><label for="r-phone">মোবাইল বা email</label><input class="inp" id="r-phone" autocomplete="tel"></div></div>
  <p class="err" id="r-err" hidden>ভিডিও বাছুন আর সমস্যাটা লিখুন।</p><button class="btn btn-acc" type="submit">{ic("flag", 17)} জানান</button>
  <p class="ok" id="r-ok" hidden role="status">ধন্যবাদ — রিপোর্ট নম্বর <b id="r-id"></b>। ঠিক হলে জানিয়ে দেব।</p></form></section>''', "CG.reportPage();")

# ---------------- help / contact ----------------
PAGES["help.html"] = ("সাহায্য ও যোগাযোগ", "ক্লাসঘরের সাথে যোগাযোগ — ফোন, WhatsApp, email বা বার্তা পাঠান। Plan, পেমেন্ট আর ভিডিও নিয়ে সাহায্য।", f'''
<section class="wrap pghead">{crumbs([("index.html", "হোম"), ("", "সাহায্য ও যোগাযোগ")])}<h1>সাহায্য ও <em>যোগাযোগ</em></h1><p>Plan, পেমেন্ট, login বা কোনো ভিডিও নিয়ে প্রশ্ন — আমরা আছি।</p></section>
<section class="wrap sec tight hgrid2">
  <div class="cinfo">{"".join(f'<div class="ci reveal"><i>{ic(i, 22)}</i><span><b>{t}</b><small>{d}</small></span></div>' for i, t, d in [("msg", "অর্ডার করতে কল করুন", "01XXX-XXXXXX · সকাল ১০টা – রাত ১০টা"), ("wa", "WhatsApp", "01XXX-XXXXXX — দ্রুত উত্তর"), ("file", "Email", "hello@classghor.demo"), ("help", "প্রশ্নোত্তর", "অনেক উত্তর FAQ page-এ আছে")])}</div>
  <form class="box form" id="hform" novalidate><h2>বার্তা পাঠান</h2>
    <div class="f2"><div><label for="h-name">নাম</label><input class="inp" id="h-name" required autocomplete="name"></div><div><label for="h-phone">মোবাইল</label><input class="inp" id="h-phone" required autocomplete="tel" inputmode="tel"></div></div>
    <div><label for="h-topic">বিষয়</label><select class="inp" id="h-topic"><option>Plan ও পেমেন্ট</option><option>Login / account</option><option>কোর্স নিয়ে প্রশ্ন</option><option>প্রতিষ্ঠানের জন্য (team)</option><option>অন্যান্য</option></select></div>
    <div><label for="h-msg">বার্তা</label><textarea class="inp" id="h-msg" required></textarea></div>
    <p class="err" id="h-err" hidden>নাম, মোবাইল আর বার্তা দিন।</p><button class="btn btn-acc" type="submit">পাঠান</button><p class="ok" id="h-ok" hidden role="status">ধন্যবাদ! ২৪ ঘণ্টার মধ্যে উত্তর দেব।</p></form>
</section>''', "CG.helpPage();")

# ---------------- about ----------------
PAGES["about.html"] = ("আমাদের কথা", "ক্লাসঘর — কাজে লাগে এমন skill, বাংলায়, ছোট রেকর্ড করা ভিডিওতে; সাথে ebook আর learning guideline।", f'''
<section class="wrap pghead">{crumbs([("index.html", "হোম"), ("", "আমাদের কথা")])}<h1>আমাদের <em>কথা</em></h1><p>কাজে লাগে এমন skill — বাংলায়, ছোট ভিডিওতে, নিজের সময়ে।</p></section>
<section class="wrap sec tight hgrid2 about">
  {ph("studio", "ক্লাস রেকর্ড করার ছোট স্টুডিও — ক্যামেরা, মাইক আর হোয়াইটবোর্ড", 1600, 900, color="#2E2A6B")}
  <div><h2>কেন ক্লাসঘর</h2><p>অনেকেই চাকরি বা পড়ার পাশে নতুন কিছু শিখতে চান, কিন্তু live ক্লাসের সময় মেলে না। তাই আমরা ক্লাস রেকর্ড করি — ছোট ছোট পর্বে, বাংলায় (demo)।</p>
  <p>শুধু ভিডিও দেখে শেখা মনে থাকে না। তাই প্রতিটা ভিডিওর সাথে ebook (পড়ার জন্য) আর learning guideline (করার জন্য) দিই।</p>
  <ul class="outs">{"".join(f"<li>{ic('check', 18, 2.6)}<span>{x}</span></li>" for x in ["প্রতিটা ভিডিও ১৫ মিনিটের কম", "প্রতিটা ভিডিওর ebook আর গাইডলাইন", "প্রতিটা কোর্সের প্রথম ভিডিও ফ্রি"])}</ul></div>
</section>''')

# ---------------- login ----------------
PAGES["login.html"] = ("Login / Register", "ক্লাসঘরে login বা নতুন account — আপনার progress, নোট আর certificate এক জায়গায়।", f'''
<section class="wrap sec narrow2"><div class="auth box">
  <div class="atabs" role="tablist" aria-label="Login বা Register"><button role="tab" id="a-in" aria-selected="true" aria-controls="ap" type="button">Login</button><button role="tab" id="a-up" aria-selected="false" aria-controls="ap" tabindex="-1" type="button">নতুন account</button></div>
  <form id="ap" role="tabpanel" aria-labelledby="a-in" novalidate>
    <h1 id="a-h">আবার স্বাগতম 👋</h1><p class="note" id="a-p">Demo — যেকোনো নাম আর মোবাইল দিলেই হবে, password লাগবে না।</p>
    <div id="a-namew"><label for="a-name">আপনার নাম</label><input class="inp" id="a-name" autocomplete="name" required></div>
    <div><label for="a-phone">মোবাইল বা email</label><input class="inp" id="a-phone" autocomplete="username" required></div>
    <p class="err" id="a-err" hidden>নাম আর মোবাইল/email দিন।</p>
    <button class="btn btn-acc" type="submit" id="a-btn">Login</button>
  </form>
  <div id="a-out" hidden><h1>আপনি login করা আছেন</h1><p><b data-uname></b></p><div class="hbtn"><a class="btn btn-acc" href="learning.html">আমার শেখা</a><button class="btn btn-line" type="button" id="a-logout">Logout</button></div></div>
</div></section>''', "CG.loginPage();")

NOTE = '<p class="note">Demo template — আসল website-এ প্রতিষ্ঠানের নিজের নীতি বসবে।</p>'
PAGES["privacy.html"] = ("গোপনীয়তা নীতি", "ক্লাসঘরের গোপনীয়তা নীতি — কোন তথ্য রাখি, কেন রাখি।", f'''<section class="wrap pghead">{crumbs([("index.html", "হোম"), ("", "গোপনীয়তা নীতি")])}<h1>গোপনীয়তা <em>নীতি</em></h1></section>
<section class="wrap sec tight narrow prose box"><h2>কোন তথ্য রাখি</h2><p>নাম, মোবাইল/email, কোন ভিডিও কতটা দেখেছেন, নোট আর quiz-এর উত্তর।</p><h2>কেন</h2><p>যেখানে থেমেছিলেন সেখান থেকে চালাতে, certificate দিতে আর পেমেন্ট যাচাই করতে।</p><h2>কারও সাথে ভাগ করি না</h2><p>আপনার তথ্য বিক্রি বা অন্য কাউকে দিই না। account মুছতে চাইলে যোগাযোগ করুন।</p>{NOTE}</section>''')
PAGES["terms.html"] = ("শর্তাবলি", "ক্লাসঘর ব্যবহারের শর্ত — subscription, ভিডিও আর ebook ব্যবহার।", f'''<section class="wrap pghead">{crumbs([("index.html", "হোম"), ("", "শর্তাবলি")])}<h1>ব্যবহারের <em>শর্তাবলি</em></h1></section>
<section class="wrap sec tight narrow prose box"><h2>Subscription</h2><p>Pro মাসিক ৩০ দিন, বার্ষিক ৩৬৫ দিন চলে। মেয়াদ শেষে নিজে থেকে কাটে না — আবার নিতে হয়।</p><h2>ভিডিও আর ebook</h2><p>নিজের শেখার জন্য দেখা, download আর print করা যাবে। আবার বিক্রি বা অন্য কোথাও upload করা যাবে না।</p><h2>টাকা ফেরত</h2><p>Pro নেওয়ার ৩ দিনের মধ্যে ২টার বেশি ভিডিও না দেখলে পুরো টাকা ফেরত।</p>{NOTE}</section>''')

# ---------------- i18n ----------------
DP = SRC / "i18n.en.json"; BP = SRC / "i18n.blocks.json"
DICT = {k: v for k, v in json.loads(DP.read_text(encoding="utf-8")).items() if v} if DP.exists() else {}
for k, v in AUTO.items(): DICT.setdefault(k, v)
BLOCKS = json.loads(BP.read_text(encoding="utf-8")) if BP.exists() else {}
RX = [
 [r"^✓ (\S+)% ছাড় — এখন দিতে হবে (.+)$", "✓ $1% off — you now pay $2"], [r"^✓ (\S+) ছাড় — এখন দিতে হবে (.+)$", "✓ $1 off — you now pay $2"],
  [r"^(.+) \| ক্লাসঘর \(Demo\)$", "$1 | Classghor (Demo)"],
  [r"^পর্ব (\S+)$", "Episode $1"], [r"^পর্ব (\S+)/(\S+)$", "Episode $1/$2"], [r"^পর্ব (\S+) · (.+)$", "Episode $1 · $2"],
  [r"^(\S+)টা ভিডিও$", "$1 videos"], [r"^(\S+)টা ebook$", "$1 ebooks"], [r"^(\S+) মিনিট$", "$1 min"],
  [r"^ভিডিও দেখুন: (.+)$", "Watch video: $1"], [r"^ভিডিও: (.+)$", "Video: $1"], [r"^Ebook খুলুন: (.+)$", "Open ebook: $1"], [r"^Ebook পড়ুন: (.+)$", "Read ebook: $1"], [r"^গাইডলাইন: (.+)$", "Guideline: $1"],
  [r"^/ (.+)$", "/ $1"], [r"^(\S+)টা ভিডিও পাওয়া গেছে$", "$1 videos found"],
  [r"^(\S+)/(\S+) শেষ$", "$1/$2 done"], [r"^(\S+)% শেষ$", "$1% done"], [r"^হাই, (.+)$", "Hi, $1"],
  [r"^(.+) · (.+)$", "$1 · $2"], [r"^(.+) — (.+)$", "$1 — $2"], [r"^(\S+) · (\S+)$", "$1 · $2"],
  [r"^(\S+)\. (.+)$", "$1. $2"], [r"^✓ (.+)$", "✓ $1"], [r"^(.+) \((.+)\)$", "$1 ($2)"],
]
I18N_KIT = (ROOT / "templates" / "i18n" / "i18n.js").read_text(encoding="utf-8")
I18N_JS = "window.I18N = " + json.dumps({"key": PFX + "-lang", "dict": DICT, "rx": RX, "blocks": BLOCKS}, ensure_ascii=False).replace("</", "<\\/") + ";\n" + I18N_KIT
(SRC / "auto_pairs.json").write_text(json.dumps(AUTO, ensure_ascii=False, indent=1), encoding="utf-8")

# ---------------- write ----------------
cfg = OUT / "themekit.config.js"
for fname, val in PAGES.items():
    out = page(fname, val[0], val[1], val[2], val[3] if len(val) > 3 else "")
    (OUT / fname).write_text(out, encoding="utf-8")
    if cfg.exists():
        subprocess.run([sys.executable, str(ROOT / "tools" / "add_themekit.py"), str(OUT / fname), str(cfg)], check=True, stdout=subprocess.DEVNULL)
print("built", len(PAGES), "pages")
