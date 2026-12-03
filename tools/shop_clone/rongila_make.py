"""রঙিলা (Rongila) — F-commerce পোশাকের দোকান। AUREN-এর build.py কপি করে layout, data আর page বদলায়।
python3 tools/shop_clone/rongila_make.py  → demos/rongila-fcommerce/src/build.py
"""
import pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools" / "shop_clone"))
from rongila_data import DATA
src = (ROOT / "demos" / "auren-leather" / "src" / "build.py").read_text(encoding="utf-8")
s = src

def cut(a, b, new):
    global s
    i = s.index(a); j = s.index(b, i)
    s = s[:i] + new + s[j:]
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:80], s.count(a)); s = s.replace(a, b)

# ---------- 1. top ----------
cut('"""AUREN', "# ---------------- data ----------------", r"""\"\"\"রঙিলা (Rongila) — F-commerce পোশাক ও গয়নার দোকান, e-commerce demo (multi-page). Reference: teal topbar, কমলা menu, বাঁয়ে slider + ডানে পণ্যের grid, Messenger-কেন্দ্রিক।
ব্যবহার (repo root থেকে):  python3 demos/rongila-fcommerce/src/build.py
প্রতিটা পণ্যের আলাদা page (product-<id>.html) আর কোড (RG-xxx); cart/wishlist/checkout localStorage-এ (demo)। Messenger/WhatsApp-এ কোডসহ অর্ডার।
\"\"\"
import pathlib, subprocess, sys, html, json
SRC = pathlib.Path(__file__).resolve().parent
OUT = SRC.parent
ROOT = OUT.parent.parent
CSS = (SRC / "style.css").read_text(encoding="utf-8")
BRAND = "রঙিলা"
BN = str.maketrans("0123456789", "০১২৩৪৫৬৭৮৯")
def bn(x): return str(x).translate(BN)
def tk(n): return "৳" + bn(f"{n:,}")

MARK = '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 20V5h6a4 4 0 0 1 0 8H7"/><path d="M12 13l5 7"/></svg>'
I = {
 "user": '<circle cx="12" cy="8" r="4"/><path d="M4 21c1.5-4 4.5-6 8-6s6.5 2 8 6"/>', "bag": '<path d="M6 8h12l-1 12H7z"/><path d="M9 8a3 3 0 0 1 6 0"/>',
 "cart": '<circle cx="9" cy="20" r="1.5"/><circle cx="18" cy="20" r="1.5"/><path d="M2 3h3l2.6 12.4a1.5 1.5 0 0 0 1.5 1.1h8.6a1.5 1.5 0 0 0 1.5-1.1L21 7H6"/>',
 "heart": '<path d="M20.8 4.6a5.5 5.5 0 0 0-7.8 0L12 5.7l-1-1.1a5.5 5.5 0 0 0-7.8 7.8L12 21l8.8-8.6a5.5 5.5 0 0 0 0-7.8z"/>',
 "search": '<circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4"/>',
 "plus": '<path d="M12 5v14M5 12h14"/>',
 "truck": '<path d="M2 6h12v10H2zM14 10h4l3 3v3h-7"/><circle cx="6" cy="18" r="2"/><circle cx="17" cy="18" r="2"/>',
 "shield": '<path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/><path d="M8.5 12l2.5 2.5 4.5-5"/>',
 "cash": '<rect x="2" y="6" width="20" height="12" rx="2"/><circle cx="12" cy="12" r="3"/><path d="M6 9v.01M18 15v.01"/>',
 "return": '<path d="M9 14L4 9l5-5"/><path d="M4 9h11a5 5 0 0 1 0 10h-3"/>',
 "camera": '<path d="M4 8h3l2-3h6l2 3h3v11H4z"/><circle cx="12" cy="13" r="3.5"/>',
 "gift": '<rect x="3" y="8" width="18" height="13" rx="2"/><path d="M12 8v13M3 12h18M12 8c-2-3-6-3-6-1s3 1 6 1c3 0 6 1 6-1s-4-2-6 1"/>',
 "phone": '<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/>',
 "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>',
 "pin": '<path d="M12 21s-7-5.6-7-11a7 7 0 0 1 14 0c0 5.4-7 11-7 11z"/><circle cx="12" cy="10" r="2.5"/>',
 "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 "wa": '<path d="M3.5 20.5l1.3-4.3A8.3 8.3 0 1 1 8 19.3z"/>',
 "check": '<path d="M5 12l5 5 9-10"/>',
 "box": '<path d="M3 7l9-4 9 4-9 4z"/><path d="M3 7v10l9 4 9-4V7M12 11v10"/>',
 "x": '<path d="M6 6l12 12M18 6L6 18"/>',
 "ruler": '<path d="M3 17L17 3l4 4L7 21z"/><path d="M7 13l2 2M10 10l2 2M13 7l2 2"/>',
 "live": '<circle cx="12" cy="12" r="2.5"/><path d="M7.8 7.8a6 6 0 0 0 0 8.4M16.2 7.8a6 6 0 0 1 0 8.4M5 5a10 10 0 0 0 0 14M19 5a10 10 0 0 1 0 14"/>',
 "tag": '<path d="M3 12V3h9l9 9-9 9z"/><circle cx="7.5" cy="7.5" r="1.5"/>',
}
MSGR = '<svg width="{s}" height="{s}" viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 2C6.4 2 2 6.1 2 11.4c0 2.8 1.2 5.2 3.2 6.9V22l3.1-1.7c1.1.3 2.3.5 3.7.5 5.6 0 10-4.1 10-9.4S17.6 2 12 2z"/><path fill="#fff" d="M5.9 14.1l3.4-3.6 1.9 2 3.3-2 -3.4 3.7-1.9-2z"/></svg>'
def msgr(s=20): return MSGR.replace("{s}", str(s))
def ic(n, s=22, w=2): return f'<svg width="{s}" height="{s}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{I[n]}</svg>'
def ph(src, alt, w=1000, h=1000, lazy=True, extra=""):
    return f'<div class="ph"{extra}><span class="pi">{ic("bag", 70, 1)}</span><img src="img/{src}.webp" alt="{alt}" width="{w}" height="{h}"{" loading=\"lazy\"" if lazy else ""} onerror="this.remove()"></div>'

""")
# ---------- 2. data ----------
cut("# ---------------- data ----------------", "# ---------------- layout ----------------", DATA.lstrip("\n") + "\n")

# ---------- 3. layout ----------
cut("# ---------------- layout ----------------", "PJS = ", r"""# ---------------- layout ----------------
NAV = [("index.html", "হোম"), ("shop.html#new", "নতুন পোশাক"), ("shop.html#cat-saree", "শাড়ি"), ("shop.html#cat-panjabi", "পাঞ্জাবি"), ("shop.html#cat-kurti", "কুর্তি"), ("shop.html#cat-jewel", "গয়না"), ("offers.html", "অফার"), ("contact.html", "যোগাযোগ")]
MSG_TXT = "আসসালামু আলাইকুম, রঙিলা থেকে অর্ডার করতে চাই।"

def header(cur):
    def a(h, l): return f'<a href="{h}"{" aria-current=\"page\"" if cur == h else ""}>{l}</a>'
    return f'''<div class="topbar"><div class="wrap tb"><span>রঙিলা — Facebook-এর পোশাকের দোকান (demo) · <b>অর্ডার করতে কল করুন: <a href="tel:+8801XXXXXXXXX" data-tel data-phone>01XXX-XXXXXX</a></b></span><a class="tmsg" href="#" data-msg="{MSG_TXT}">{msgr(16)} বার্তা পাঠান</a></div></div>
<header id="top"><div class="wrap nav">
  <a class="logo" href="index.html" aria-label="{BRAND} — হোম"><span class="mk" data-brand-logo>{MARK}</span><span class="lt"><b data-brand-name>{BRAND}</b><small>F-Commerce</small></span></a>
  <a class="mbadge" href="#" data-msg="{MSG_TXT}" aria-label="Messenger-এ কথা বলুন">{msgr(26)}</a>
  <form class="search" role="search" data-search><label class="sr-only" for="q-top">পণ্য খুঁজুন</label><input id="q-top" type="search" placeholder="সার্চ পণ্য বা কোড (যেমন RG-201)…" autocomplete="off"><button type="submit" aria-label="খুঁজুন">{ic("search", 20)}</button></form>
  <div class="icons">
    <button class="langbtn" type="button" data-i18n-toggle data-i18n-skip lang="en" aria-label="View in English">EN</button>
    <a class="ib lbl hide-xs" href="track.html">{ic("user", 22)}<small>ট্র্যাক</small></a>
    <a class="ib lbl hide-xs" href="wishlist.html">{ic("heart", 22)}<small>Wishlist</small><span class="n" data-wish-n></span></a>
    <button class="ib lbl" type="button" data-open-cart>{ic("cart", 22)}<small>Cart</small><span class="n" data-cart-n></span></button>
    <button class="ib burger" type="button" id="burger" aria-expanded="false" aria-controls="mnav" aria-label="মেনু খুলুন"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg></button>
  </div>
  <nav class="mnav" id="mnav" aria-label="মোবাইল মেনু"><form class="search" role="search" data-search><label class="sr-only" for="q-m">পণ্য খুঁজুন</label><input id="q-m" type="search" placeholder="পণ্য বা কোড খুঁজুন…" autocomplete="off"><button type="submit" aria-label="খুঁজুন">{ic("search", 18)}</button></form>{"".join(a(h, l) for h, l in NAV)}<a href="order.html">কীভাবে অর্ডার করবেন</a><a href="size.html">সাইজ চার্ট</a><a href="wishlist.html">পছন্দের তালিকা</a><a href="track.html">অর্ডার ট্র্যাক</a></nav>
</div>
<div class="menubar"><div class="wrap mb"><nav class="menu" aria-label="প্রধান মেনু">{"".join(a(h, l) for h, l in NAV)}</nav><a class="fbbtn" href="#" data-msg="{MSG_TXT}">{msgr(18)} বার্তা পাঠান</a></div></div></header>'''

SOCIAL = f'''<div class="social" aria-label="Social media">
  <a href="#" aria-label="Facebook" class="s-fb"><svg width="20" height="20" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M13.5 21v-7.5h2.5l.4-3h-2.9V8.6c0-.9.3-1.5 1.5-1.5h1.5V4.4c-.3 0-1.2-.1-2.3-.1-2.3 0-3.8 1.4-3.8 3.9v2.3H7.9v3h2.5V21z"/></svg></a>
  <a href="#" aria-label="Instagram" class="s-ig"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="currentColor"/></svg></a>
  <a href="#" aria-label="YouTube" class="s-yt"><svg width="20" height="20" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M22 8.2a3 3 0 0 0-2.1-2.1C18 5.6 12 5.6 12 5.6s-6 0-7.9.5A3 3 0 0 0 2 8.2 31 31 0 0 0 1.6 12 31 31 0 0 0 2 15.8a3 3 0 0 0 2.1 2.1c1.9.5 7.9.5 7.9.5s6 0 7.9-.5a3 3 0 0 0 2.1-2.1 31 31 0 0 0 .4-3.8 31 31 0 0 0-.4-3.8zM10 15V9l5.2 3z"/></svg></a>
  <a href="#" data-wa aria-label="WhatsApp" class="s-wa">{ic("wa", 20)}</a></div>'''

PAYS = '<div class="pay" aria-label="Payment মাধ্যম"><span class="pl"><img src="img/pay-bkash.webp" alt="bKash" width="158" height="72" loading="lazy"></span><span class="pl"><img src="img/pay-nagad.webp" alt="Nagad" width="164" height="72" loading="lazy"></span><span class="cod rk">Rocket</span><span class="cod">Cash on Delivery</span></div>'
FOOT = f'''<aside class="sidew" aria-label="Messenger ও social">
  <div class="sw-msg"><a class="sw-h" href="#" data-msg="{MSG_TXT}">{msgr(30)}<span>মেসেঞ্জারে আমাদের সাথে কথা বলুন</span></a><div class="sw-b"><span class="sw-av">{msgr(22)}</span><span><b data-brand-name>{BRAND}</b><small>সাধারণত ৫ মিনিটে উত্তর দিই</small></span></div><a class="sw-f" href="#">Official Facebook Page</a></div>
  <div class="sw-follow"><b>Follow Us</b>{SOCIAL}</div></aside>
<footer class="ft"><div class="wrap">
  <div class="finfo">
    <div class="fi"><i>{ic("truck", 22)}</i><div><b>ডেলিভারি তথ্য</b><a href="shipping.html">ঢাকায় ৳৭০ · বাইরে ৳১৩০</a></div></div>
    <div class="fi"><i>{ic("return", 22)}</i><div><b>রিটার্ন পলিসি</b><a href="shipping.html">৩ দিনে সাইজ বদল</a></div></div>
    <div class="fi"><i>{ic("cash", 22)}</i><div><b>পেমেন্ট</b><a href="order.html">COD, bKash, Nagad, Rocket</a></div></div>
    {PAYS}</div>
  <div class="fgrid">
    <div class="fbrand"><a class="logo" href="index.html"><span class="mk">{MARK}</span><span class="lt"><b data-brand-name>{BRAND}</b><small>F-Commerce</small></span></a><p>শাড়ি, পাঞ্জাবি, কুর্তি আর গয়না — Facebook-এ শুরু, এখন নিজের website-এ (demo)। ছবি যেমন, পণ্য তেমন।</p>{SOCIAL}</div>
    <div><h3>কেনাকাটা</h3><ul><li><a href="shop.html">সব পণ্য</a></li><li><a href="offers.html">অফার ও কম্বো</a></li><li><a href="order.html">কীভাবে অর্ডার করবেন</a></li><li><a href="size.html">সাইজ চার্ট</a></li></ul></div>
    <div><h3>সহায়তা</h3><ul><li><a href="track.html">অর্ডার ট্র্যাক করুন</a></li><li><a href="shipping.html">ডেলিভারি ও রিটার্ন</a></li><li><a href="faq.html">প্রশ্নোত্তর</a></li><li><a href="admin.html">Admin panel (demo)</a></li></ul></div>
    <div><h3>যোগাযোগ</h3><ul class="fct"><li><b>অর্ডার করতে কল করুন:</b> <a href="tel:+8801XXXXXXXXX" data-tel data-phone>01XXX-XXXXXX</a></li><li>shop.rongila.demo</li><li>📍 শপ ১২, ৩য় তলা (demo), নিউ মার্কেট, ঢাকা-১২০৫</li><li><a href="about.html">আমাদের গল্প</a> · <a href="contact.html">যোগাযোগ</a></li></ul></div>
  </div>
  <div class="fbar"><span>© <span id="yr">২০২৬</span> <span data-brand-name>{BRAND}</span>। সর্বস্বত্ব সংরক্ষিত। · <a href="privacy.html">গোপনীয়তা</a> · <a href="terms.html">শর্তাবলি</a></span><span>Designed &amp; developed by <a href="https://www.banglaai.io" target="_blank" rel="noopener" style="font-weight:600;text-decoration:underline">www.banglaai.io</a></span></div>
</div></footer>
<a class="fab" href="#" data-msg="{MSG_TXT}" aria-label="Messenger-এ অর্ডার করুন">{msgr(30)}</a>
<div class="drawer" id="drawer" aria-hidden="true" inert><div class="bg" data-close-cart></div>
  <aside class="pn" role="dialog" aria-modal="true" aria-labelledby="dr-t"><div class="dh"><h2 id="dr-t">আপনার Cart</h2><button class="ib" type="button" data-close-cart aria-label="Cart বন্ধ করুন">{ic("x", 20)}</button></div>
    <div class="ship-bar" id="shipbar"></div><div class="dl" id="dlist"></div>
    <div class="df"><div class="tot"><span>মোট</span><span id="dtot">৳০</span></div><a class="btn btn-clay" href="checkout.html">Checkout করুন</a><a class="btn btn-line btn-sm" href="cart.html">পুরো Cart দেখুন</a></div></aside></div>
<div class="toast" id="toast" role="status" aria-live="polite"></div>'''

""")
R('PJS = {p["id"]: {"n": p["n"], "p": p["p"],', 'PJS = {p["id"]: {"n": p["n"], "code": p["code"], "p": p["p"],')

# ---------- BASE_JS ----------
R('const CONFIG = { phone: "01XXXXXXXXX", phoneShow: "01XXX-XXXXXX", whatsapp: "8801XXXXXXXXX", waText: "আসসালামু আলাইকুম, আমি AUREN থেকে অর্ডার করতে চাই।" };',
  'const CONFIG = { phone: "01XXXXXXXXX", phoneShow: "01XXX-XXXXXX", whatsapp: "8801XXXXXXXXX", waText: "আসসালামু আলাইকুম, আমি রঙিলা থেকে অর্ডার করতে চাই।", msgr: "https://m.me/rongila.demo" };')
R('  const FREE = 5000;', '  const FREE = 3000;')
R('''  document.querySelectorAll("[data-wa]").forEach(a => { a.href = "https://wa.me/" + CONFIG.whatsapp + "?text=" + encodeURIComponent(CONFIG.waText); a.target = "_blank"; a.rel = "noopener"; });''',
  '''  document.querySelectorAll("[data-wa]").forEach(a => { a.href = "https://wa.me/" + CONFIG.whatsapp + "?text=" + encodeURIComponent(a.dataset.wa || CONFIG.waText); a.target = "_blank"; a.rel = "noopener"; });
  // Messenger-এ অর্ডার: data-msg-এর লেখা (পণ্যের নাম + কোড) আগে থেকে বসানো থাকে
  document.querySelectorAll("[data-msg]").forEach(a => { a.href = CONFIG.msgr + "?text=" + encodeURIComponent(a.dataset.msg || CONFIG.waText); a.target = "_blank"; a.rel = "noopener"; });''')
R('const header = document.getElementById("top"); window.addEventListener("scroll", () => header.classList.toggle("scrolled", scrollY > 10), { passive: true });',
  'const header = document.getElementById("top"); window.addEventListener("scroll", () => header.classList.toggle("scrolled", scrollY > 10), { passive: true });\n  const nfx = document.getElementById("nf"); if (!nfx) { const f = document.createElement("form"); f.id = "nf"; f.hidden = true; f.innerHTML = \'<input id="nf-mail">\'; document.body.appendChild(f); }')

# ---------- 4. card + helpers ----------
cut("def stars(r):", "def page(", r"""def stars(r): return "★" * round(r) + "☆" * (5 - round(r))
def card(p, lazy=True):
    b = f'<span class="badge{" sale" if p["badge"] and p["badge"].startswith("-") else ""}">{p["badge"]}</span>' if p["badge"] else ""
    if p["stock"] == 0: b = '<span class="badge" style="background:#6B6B6B">স্টক শেষ</span>'
    add = f'<button class="add" type="button" data-add="{p["id"]}" aria-label="Cart-এ যোগ করুন: {p["n"]}">{ic("cart", 20, 2.2)}</button>' if p["stock"] else '<span class="oos">শীঘ্রই আসছে</span>'
    msg = f'অর্ডার করতে চাই: {p["n"]} (কোড {p["code"]}) — দাম {tk(p["p"])}'
    return f'''<article class="pc reveal" data-id="{p["id"]}" data-cat="{p["cat"]}" data-price="{p["p"]}" data-pop="{ORDER_POP.index(p["id"])}" data-new="{ORDER_NEW.index(p["id"])}" data-name="{html.escape(p["n"].lower() + " " + p["code"].lower())}">
  {b}<button class="wish" type="button" data-wish="{p["id"]}" aria-pressed="false" aria-label="পছন্দের তালিকায় রাখুন">{ic("heart", 20)}</button>
  <div class="pimg"><a href="product-{p["id"]}.html" tabindex="-1" aria-hidden="true">{ph(p["img"], p["n"], lazy=lazy)}</a><a class="cmsg" href="#" data-msg="{msg}" aria-label="Messenger-এ অর্ডার: {p["n"]}">{msgr(20)}</a></div>
  <div class="pb"><h3><a href="product-{p["id"]}.html">{p["n"]}</a></h3><span class="sku">কোড: {p["code"]}</span>
  <div class="pr"><span class="price">{tk(p["p"])}{f"<s>{tk(p['o'])}</s>" if p["o"] else ""}</span>{add}</div></div></article>'''

def phero(crumb, h1, p=""):
    return f'<section class="phero"><div class="wrap"><ol class="crumb" aria-label="আপনি এখানে"><li><a href="index.html">হোম</a></li><li aria-current="page">{crumb}</li></ol><h1>{h1}</h1>{f"<p>{p}</p>" if p else ""}</div></section>'
def head(eb, h2, sub="", center=True, right=""):
    inner = f'<div>{f"<span class=eyebrow>{eb}</span>" if eb else ""}<h2 class="h2">{h2}</h2>{f"<p class=sub style=margin-left:0>{sub}</p>" if sub and not center else (f"<p class=sub>{sub}</p>" if sub else "")}</div>'
    return f'<div class="{"center" if center else "head-row"} reveal">{inner}{right}</div>'
def faq_html(items): return '<div class="faq">' + "".join(f'<details class="reveal"{" open" if i == 0 else ""}><summary>{q}</summary><p>{a}</p></details>' for i, (q, a) in enumerate(items)) + '</div>'
VALS = f'''<div class="vals">
  <div class="vl reveal"><i>{ic("cash", 24)}</i><b>Cash on Delivery</b><span>পণ্য হাতে পেয়ে টাকা দিন</span></div>
  <div class="vl reveal"><i>{ic("truck", 24)}</i><b>সারাদেশে ডেলিভারি</b><span>ঢাকায় ১–২ দিন, বাইরে ২–৩ দিন</span></div>
  <div class="vl reveal"><i>{ic("return", 24)}</i><b>৩ দিনে সাইজ বদল</b><span>না মিললে বিনা খরচে</span></div>
  <div class="vl reveal"><i>{ic("camera", 24)}</i><b>নিজেদের তোলা ছবি</b><span>ছবি যেমন, পণ্য তেমন</span></div></div>'''
QUOTES = '<div class="quotes">' + "".join(f'<div class="q reveal"><span class="stars" aria-label="{bn(s)} তারা">{"★" * s}{"☆" * (5 - s)}</span><p>“{t}”</p><b>{w}</b><small>যাচাই করা ক্রেতা (demo — কাল্পনিক রিভিউ)</small></div>' for t, w, s in REVIEWS) + '</div>'
def mini(p):
    return f'''<article class="pc pcm reveal" data-id="{p["id"]}"><div class="pimg"><a href="product-{p["id"]}.html" tabindex="-1" aria-hidden="true">{ph(p["img"], p["n"], lazy=False)}</a><a class="cmsg" href="#" data-msg="অর্ডার করতে চাই: {p["n"]} (কোড {p["code"]})" aria-label="Messenger-এ অর্ডার: {p["n"]}">{msgr(18)}</a></div>
  <div class="pb"><h3><a href="product-{p["id"]}.html">{p["n"]}</a></h3><div class="pr"><span class="price">{tk(p["p"])}{f"<s>{tk(p['o'])}</s>" if p["o"] else ""}</span></div></div></article>'''

""")
R('<meta name="theme-color" content="#2B2A28">', '<meta name="theme-color" content="#0F7C80">')
R('<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;0,600;1,500;1,600&family=Noto+Sans+Bengali:wght@400;500;600;700&family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap" rel="stylesheet">',
  '<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+Bengali:wght@400;500;600;700;800&family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap" rel="stylesheet">')

# ---------- 5. home ----------
cut("FEAT = ", "# ---- shop (All Products) ----", r"""HOMEGRID = [PI[i] for i in ["jamdani", "pcream", "halfsilk", "kblock", "psilk", "necklace"]]
NEWA = [PI[i] for i in ["psilk", "kchikan", "threepiece", "jhumka"]]
SLIDES = [("hero1", "রঙিলা: ঈদের আনন্দ, <em>আপনার দরজায়!</em>", "হাফসিল্ক, জামদানি আর টাঙ্গাইল — নতুন ঈদ কালেকশন।", "shop.html#cat-saree", "শাড়ি দেখুন", "রঙিন হাফসিল্ক শাড়ি পরে হাসছেন একজন নারী"),
          ("hero2", "বাবা-ছেলের <em>ম্যাচিং পাঞ্জাবি</em>", "ঈদের সকালের জন্য এমব্রয়ডারি পাঞ্জাবি — M থেকে XXL।", "shop.html#cat-panjabi", "পাঞ্জাবি দেখুন", "ঈদের সকালে ক্রিম রঙের পাঞ্জাবিতে বাবা আর ছেলে"),
          ("hero3", "প্রতিদিনের <em>আরামের কুর্তি</em>", "ব্লক প্রিন্ট আর চিকনকারি — ৳১,২৯০ থেকে।", "shop.html#cat-kurti", "কুর্তি দেখুন", "রঙিন কুর্তি পরে বাইরে হাসছেন তিনজন তরুণী")]
SLIDE_JS = r'''
(function(){ const s = document.querySelector(".slider"); if (!s) return; const sl = [...s.querySelectorAll(".slide")], dots = [...s.querySelectorAll(".dots button")]; let i = 0, t;
  const go = n => { i = (n + sl.length) % sl.length; sl.forEach((x, k) => { x.classList.toggle("on", k === i); x.setAttribute("aria-hidden", String(k !== i)); x.querySelectorAll("a").forEach(a => a.tabIndex = k === i ? 0 : -1); }); dots.forEach((d, k) => d.setAttribute("aria-current", String(k === i))); };
  const auto = () => { clearInterval(t); if (!matchMedia("(prefers-reduced-motion: reduce)").matches) t = setInterval(() => go(i + 1), 5500); };
  s.querySelector(".prev").addEventListener("click", () => { go(i - 1); auto(); }); s.querySelector(".next").addEventListener("click", () => { go(i + 1); auto(); });
  dots.forEach((d, k) => d.addEventListener("click", () => { go(k); auto(); })); s.addEventListener("mouseenter", () => clearInterval(t)); s.addEventListener("mouseleave", auto); go(0); auto();
})();
(function(){ const el = document.querySelectorAll("[data-cd]"); if (!el.length) return; const end = new Date("2027-03-08T23:59:00+06:00").getTime();
  const tick = () => { let d = Math.max(0, end - Date.now()); const v = [864e5, 36e5, 6e4, 1e3].map(u => { const x = Math.floor(d / u); d -= x * u; return x; });
    el.forEach(e => e.querySelectorAll("b").forEach((b, k) => b.textContent = MR.bn(String(v[k]).padStart(2, "0")))); }; tick(); setInterval(tick, 1000);
})();'''
CD = '<div class="cd" data-cd aria-label="অফার শেষ হতে বাকি"><span><b>০০</b>দিন</span><span><b>০০</b>ঘণ্টা</span><span><b>০০</b>মিনিট</span><span><b>০০</b>সেকেন্ড</span></div>'
STEPS = [("msg", "Messenger-এ", "পণ্যের ছবির কোণের Messenger বোতাম চাপুন — নাম আর কোড আগে থেকে লেখা থাকবে।"), ("wa", "WhatsApp-এ", "কোড আর সাইজ লিখে পাঠান, আমরা কল করে নিশ্চিত করব।"),
         ("cart", "Website-এ", "Cart-এ যোগ করে ২ ধাপে checkout — Cash on Delivery।"), ("live", "Facebook Live-এ", "শুক্রবার রাত ৯টায় Live — কমেন্টে কোড + সাইজ লিখুন (demo)।")]
def stepi(k): return msgr(26) if k == "msg" else ic(k, 26)
PAGES = {}
# ---- home ----
PAGES["index.html"] = ("শাড়ি, পাঞ্জাবি, কুর্তি ও গয়না — F-commerce Shop", "রঙিলা — Facebook-এর পোশাকের দোকান: জামদানি, হাফসিল্ক, টাঙ্গাইল শাড়ি, এমব্রয়ডারি পাঞ্জাবি, কুর্তি আর গয়না। Messenger বা website-এ অর্ডার, Cash on Delivery, সারাদেশে ডেলিভারি।", f'''
<section class="hx"><div class="wrap hgrid">
  <div class="slider reveal" aria-roledescription="carousel" aria-label="অফার">
    {"".join(f'<div class="slide{" on" if i == 0 else ""}" aria-roledescription="slide" aria-label="{bn(i + 1)} / {bn(len(SLIDES))}">{ph(img, alt, 1600, 900, lazy=i > 0)}<div class="stx">{"<h1>" if i == 0 else "<h2>"}{t}{"</h1>" if i == 0 else "</h2>"}<p>{sub}</p><a class="btn btn-clay" href="{h}">{btn}</a></div></div>' for i, (img, t, sub, h, btn, alt) in enumerate(SLIDES))}
    <button class="sa prev" type="button" aria-label="আগের slide">‹</button><button class="sa next" type="button" aria-label="পরের slide">›</button>
    <div class="dots">{"".join(f'<button type="button" aria-label="Slide {bn(i + 1)}"></button>' for i in range(len(SLIDES)))}</div>
  </div>
  <div class="hside"><div class="hs-h"><b>{ic("tag", 18)} আজকের সেরা দাম</b><a href="shop.html">সব →</a></div><div class="mgrid">{"".join(mini(p) for p in HOMEGRID)}</div></div>
</div></section>
<section class="sec tight"><div class="wrap">
  {head("", "নতুন আগমন", center=False, right='<a class="more" href="shop.html#new">সব দেখুন →</a>')}
  <div class="grid">{"".join(card(p) for p in NEWA)}</div>
</div></section>
<section class="sec tight"><div class="wrap">
  {head("", "জনপ্রিয় ক্যাটাগরি", center=False, right='<a class="more" href="shop.html">সব দেখুন →</a>')}
  <div class="cats4">{"".join(f'<a class="ctile reveal" href="shop.html#cat-{c}">{ph(img, "", 600, 600)}<span>{n}</span></a>' for c, n, img in CATS)}</div>
</div></section>
<section class="sec tight"><div class="wrap"><div class="obanner reveal"><div><span class="eyebrow">ঈদ অফার</span><h2>৳৩,০০০-এর বেশি কেনাকাটায় <em>ডেলিভারি ফ্রি</em></h2><p>কোড <b>EID200</b> দিলে আরও ৳২০০ ছাড় (৳২,৫০০+)। অফার শেষ হতে বাকি:</p>{CD}</div><a class="btn btn-clay" href="offers.html">সব অফার দেখুন →</a></div></div></section>
<section class="sec tight"><div class="wrap">
  {head("", "কীভাবে অর্ডার করবেন", center=False, right='<a class="more" href="order.html">বিস্তারিত →</a>')}
  <div class="steps4">{"".join(f'<div class="st reveal"><i class="si-{k}">{stepi(k)}</i><b>{t}</b><span>{d}</span></div>' for k, t, d in STEPS)}</div>
</div></section>
<section class="sec tight"><div class="wrap">
  {head("", "সব পণ্য", center=False, right='<a class="more" href="shop.html">আরও দেখুন →</a>')}
  <div class="grid">{"".join(card(PI[i]) for i in ORDER_POP[:8])}</div>
</div></section>
<section class="sec white"><div class="wrap">{head("কেন রঙিলা", "যে কারণে ক্রেতারা <em>বারবার ফেরেন</em>")}{VALS}</div></section>
<section class="sec"><div class="wrap">{head("ক্রেতাদের কথা", "তাঁরা <em>কী বলছেন</em>", "Demo — কাল্পনিক রিভিউ; আসল website-এ page-এর আসল রিভিউ বসবে।")}{QUOTES}</div></section>''', SLIDE_JS)

""")
# ---------- shop ----------
R('''  const h = location.hash.slice(1); if (h.startsWith("cat-")) cat = h.slice(4);''', '''  const h = location.hash.slice(1); if (h.startsWith("cat-")) cat = h.slice(4); if (h === "new") { sort = "new"; $("psort").value = "new"; }''')
R('''  window.addEventListener("hashchange", () => { const h = location.hash.slice(1); if (h.startsWith("cat-")) { cat = h.slice(4); run(); window.scrollTo({ top: 0 }); } });''',
  '''  window.addEventListener("hashchange", () => { const h = location.hash.slice(1); if (h.startsWith("cat-")) { cat = h.slice(4); run(); window.scrollTo({ top: 0 }); } if (h === "new") { cat = "all"; sort = "new"; $("psort").value = "new"; run(); window.scrollTo({ top: 0 }); } });''')
R("MAXP = 16000", "MAXP = 7000")
R('''PAGES["shop.html"] = ("সব পণ্য", "AUREN-এর সব পণ্য — নারী ও পুরুষদের ব্যাগ, accessories আর জুতা। ধরন, দাম আর জনপ্রিয়তা অনুযায়ী খুঁজুন।", f\'\'\'''',
  '''PAGES["shop.html"] = ("সব পণ্য", "রঙিলার সব পণ্য — শাড়ি, পাঞ্জাবি, কুর্তি আর গয়না। ধরন, দাম আর নতুন অনুযায়ী খুঁজুন, কোড দিয়েও খোঁজা যায়।", f\'\'\'''')
R('<h1>সব পণ্য</h1><p>হাতে বানানো full-grain চামড়ার ব্যাগ, accessories আর জুতা — নারী ও পুরুষ দুজনের জন্য।</p>', '<h1>সব পণ্য</h1><p>শাড়ি, পাঞ্জাবি, কুর্তি আর গয়না — পণ্যের কোড (যেমন RG-201) দিয়েও খুঁজতে পারেন।</p>')
R('<label class="range" for="pmax">সর্বোচ্চ দাম <input type="range" id="pmax" min="1000" max="{MAXP}" step="500" value="{MAXP}">', '<label class="range" for="pmax">সর্বোচ্চ দাম <input type="range" id="pmax" min="500" max="{MAXP}" step="250" value="{MAXP}">')
R('<input class="sel" id="q" type="search" placeholder="খুঁজুন…"', '<input class="sel" id="q" type="search" placeholder="নাম বা কোড…"')

# ---------- product page ----------
cut("\nVIEWS = ", "# ---- cart ----", r"""
VIEWS = [("1", "center"), ("1.6", "50% 30%"), ("1.8", "50% 60%"), ("2.2", "50% 85%")]
for p in PRODUCTS:
    rel = [x for x in PRODUCTS if x["cat"] == p["cat"] and x["id"] != p["id"]] + [x for x in PRODUCTS if x["cat"] != p["cat"]]
    rel = rel[:4]
    save = round((1 - p["p"] / p["o"]) * 100) if p["o"] else 0
    sw = ""
    if p["colors"]:
        sw += f'<div class="opt"><b>রঙ: <span id="csel">{p["colors"][0]}</span></b><div class="sw" role="group" aria-label="রঙ">' + "".join(f'<button type="button" data-col="{c}" aria-pressed="{str(i == 0).lower()}"><i style="--c:{COLORS[c]}"></i>{c}</button>' for i, c in enumerate(p["colors"])) + '</div></div>'
    if p["set"]:
        sw += f'<div class="opt"><b>সাইজ {"<a class=szl href=size.html>📏 সাইজ চার্ট</a>" if p["cat"] in ("panjabi", "kurti", "jewel") else ""}</b><div class="sw" role="group" aria-label="সাইজ">' + "".join(f'<button type="button" data-set="{s}" aria-pressed="{str(i == 0).lower()}">{s}</button>' for i, s in enumerate(p["set"])) + '</div></div>'
    st = p["stock"]
    stock = '<p class="stock" style="color:var(--bad)">স্টক শেষ — শীঘ্রই আসছে। কল করে আগাম বুক করতে পারেন।</p>' if st == 0 else (f'<p class="stock low">মাত্র {bn(st)}টা বাকি — তাড়াতাড়ি করুন</p>' if st < 10 else f'<p class="stock ok">✓ স্টকে আছে</p>')
    msg = f'অর্ডার করতে চাই: {p["n"]} (কোড {p["code"]})'
    buy = f'<div class="buy"><div class="qty" aria-label="পরিমাণ"><button type="button" id="pm" aria-label="কমান">−</button><span id="pq" aria-live="polite">১</span><button type="button" id="pp" aria-label="বাড়ান">+</button></div><button class="btn btn-green" type="button" id="padd"{" disabled" if st == 0 else ""}>Cart-এ যোগ করুন</button><button class="btn btn-clay" type="button" id="pbuy"{" disabled" if st == 0 else ""}>এখনই কিনুন</button><button class="ib" type="button" data-wish="{p["id"]}" aria-pressed="false" aria-label="পছন্দের তালিকায় রাখুন" style="border:1.5px solid var(--line);width:50px;height:50px">{ic("heart", 22)}</button></div>'
    alt = f'<div class="altbuy"><a class="btn btn-msg" href="#" data-msg="{msg}" id="pmsg">{msgr(20)} Messenger-এ অর্ডার</a><a class="btn btn-wa" href="#" data-wa="{msg}" id="pwa">{ic("wa", 20)} WhatsApp-এ অর্ডার</a></div>'
    PAGES[f'product-{p["id"]}.html'] = (p["n"], f'{p["n"]} — {p["d"]} দাম {tk(p["p"])}। রঙিলা, কোড {p["code"]}, Cash on Delivery।', f'''
<section><div class="wrap"><ol class="crumb left" style="padding-top:20px"><li><a href="index.html">হোম</a></li><li><a href="shop.html">সব পণ্য</a></li><li><a href="shop.html#cat-{p["cat"]}">{CN[p["cat"]]}</a></li><li aria-current="page">{p["n"]}</li></ol>
<div class="pp">
  <div class="gal">{ph(p["img"], p["n"], lazy=False).replace('class="ph"', 'class="ph main"', 1)}
    <div class="thumbs" role="group" aria-label="ছবি">{"".join(f'<button type="button" data-z="{z}" data-o="{o}" aria-pressed="{str(i == 0).lower()}" aria-label="ছবি {bn(i + 1)}"><div class="ph" style="--z:{z};--o:{o}"><img src="img/{p["img"]}.webp" alt="" width="200" height="200" loading="lazy"></div></button>' for i, (z, o) in enumerate(VIEWS))}</div></div>
  <div class="pinfo"><span class="eyebrow">{CN[p["cat"]]}</span><h1>{p["n"]}</h1>
    <p class="pcode">পণ্যের কোড: <b>{p["code"]}</b> <small>— Messenger/Live-এ এই কোড লিখুন</small></p>
    <span class="rate"><b>{stars(p["r"])} {bn(p["r"])}</b> · {bn(p["rc"])} রিভিউ (demo)</span>
    <p class="price" id="pprice" style="margin:14px 0 0">{tk(p["p"])}{f"<s>{tk(p['o'])}</s><span class='save'>{bn(save)}% ছাড়</span>" if p["o"] else ""}</p>
    <p class="desc">{p["d"]}</p>{sw}{buy}{stock}{alt}
    <div class="fe"><div><i>{ic("truck", 20)}</i>ঢাকায় ১–২ দিন, বাইরে ২–৩ দিন</div><div><i>{ic("cash", 20)}</i>Cash on Delivery</div><div><i>{ic("return", 20)}</i>৩ দিনে সাইজ বদল</div></div>
    <p style="margin:16px 0 0;font-weight:700">অর্ডার করতে কল করুন: <a href="tel:+8801XXXXXXXXX" data-tel data-phone>01XXX-XXXXXX</a></p>
    <div class="details"><details open><summary>বিস্তারিত</summary><ul>{"".join(f"<li>{x}</li>" for x in p["spec"])}</ul></details>
      <details><summary>ডেলিভারি ও পেমেন্ট</summary><p>ঢাকার ভেতরে ৳৭০, বাইরে ৳১৩০ — ৳৩,০০০-এর বেশি হলে ফ্রি। ঢাকার বাইরে শুধু ডেলিভারি চার্জ আগে bKash/Nagad-এ, বাকি টাকা পণ্য হাতে পেয়ে। <a href="shipping.html">বিস্তারিত</a></p></details>
      <details><summary>সাইজ বদল ও ফেরত</summary><p>হাতে পাওয়ার ৩ দিনের মধ্যে জানালে বিনা খরচে সাইজ বদল (পরা বা ধোয়া না থাকলে)। <a href="size.html">সাইজ চার্ট দেখুন</a></p></details></div>
  </div>
</div></div></section>
<section class="sec white"><div class="wrap">{head("রিভিউ", "ক্রেতারা <em>কী বলছেন</em>", "Demo — কাল্পনিক রিভিউ")}<div class="reviews">{"".join(f'<div class="rv reveal"><span class="stars" aria-label="{bn(s)} তারা">{"★" * s}{"☆" * (5 - s)}</span><p>“{t}”</p><small>{w} · যাচাই করা ক্রেতা</small></div>' for t, w, s in REVIEWS)}</div></div></section>
<section class="sec"><div class="wrap">{head("", "এর সাথে <em>মানাবে</em>", center=False)}<div class="grid">{"".join(card(x) for x in rel)}</div></div></section>''', PROD_JS + MSGSIZE_JS, p["id"])

""")
R("\nVIEWS = [", r"""
MSGSIZE_JS = r'''
(function(){ const id = document.body.dataset.pid, p = MR.P[id]; if (!p) return;
  const upd = () => { const s = (document.querySelector('[data-set][aria-pressed="true"]') || {}).dataset, c = (document.querySelector('[data-col][aria-pressed="true"]') || {}).dataset;
    const t = "অর্ডার করতে চাই: " + p.n + " (কোড " + p.code + ")" + (s && s.set ? " — সাইজ " + s.set : "") + (c && c.col ? " — রঙ " + c.col : "");
    const m = document.getElementById("pmsg"), w = document.getElementById("pwa");
    if (m) m.href = "https://m.me/rongila.demo?text=" + encodeURIComponent(t); if (w) w.href = "https://wa.me/8801XXXXXXXXX?text=" + encodeURIComponent(t); };
  document.addEventListener("click", e => { if (e.target.closest("[data-set],[data-col]")) setTimeout(upd, 0); }); setTimeout(upd, 0);
})();'''
VIEWS = [""")

# ---------- checkout ----------
R('const CP = { AUREN15: { t: "p", v: 15, min: 0, l: "Sign up অফার — ১৫% ছাড়" }, SAVE1000: { t: "f", v: 1000, min: 10000, l: "৳১০,০০০+ কেনাকাটায় ৳১,০০০ ছাড়" } };',
  'const CP = { RONG10: { t: "p", v: 10, min: 0, l: "প্রথম অর্ডারে ১০% ছাড়" }, EID200: { t: "f", v: 200, min: 2500, l: "ঈদ অফার — ৳২,৫০০+ কেনাকাটায় ৳২০০ ছাড়" } };')
R('const sh = !s ? 0 : s >= MR.FREE ? 0 : area() === "in" ? 80 : 150; return { s, d, sh, t: s - d + sh }; }',
  'const sh = !s ? 0 : s >= MR.FREE ? 0 : area() === "in" ? 70 : 130; const adv = pay() === "ADV" ? (sh || 130) : 0; return { s, d, sh, t: s - d + sh, adv }; }')
R('''    $("place").textContent = "অর্ডার নিশ্চিত করুন · " + MR.tk(c.t); $("place").disabled = !a.length; $("next1").disabled = !a.length; }''',
  '''    $("s-adv-r").hidden = !c.adv; $("s-adv").textContent = MR.tk(c.adv) + " এখন · " + MR.tk(c.t - c.adv) + " হাতে";
    $("place").textContent = "অর্ডার নিশ্চিত করুন · " + MR.tk(c.t); $("place").disabled = !a.length; $("next1").disabled = !a.length; }''')
R('''  document.querySelectorAll('[name="area"]').forEach(r => r.addEventListener("change", sum));''',
  '''  document.querySelectorAll('[name="area"]').forEach(r => r.addEventListener("change", () => { if (area() === "out" && pay() === "COD") document.querySelector('[name="pay"][value="ADV"]').checked = true; sum(); }));
  document.querySelectorAll('[name="pay"]').forEach(r => r.addEventListener("change", sum));''')
R('$("cpmsg").textContent = "এই code কাজ করছে না। চেষ্টা করুন: AUREN15";', '$("cpmsg").textContent = "এই code কাজ করছে না। চেষ্টা করুন: RONG10";')
R('const pm = { COD: "Cash on Delivery", bKash: "bKash", Nagad: "Nagad", Card: "Card" }[pay()];', 'const pm = { COD: "Cash on Delivery", ADV: "অগ্রিম ডেলিভারি চার্জ + COD", bKash: "bKash", Nagad: "Nagad" }[pay()];')
R('items, itemsArr: a.map(it => [MR.P[it.id].n, it.q, it.s || ""]), sub: c.s, disc: c.d, ship: c.sh, total: c.t, pay: pm, coupon: coupon || "—" });',
  'items, itemsArr: a.map(it => [MR.P[it.id].n, it.q, it.s || ""]), sub: c.s, disc: c.d, ship: c.sh, total: c.t, adv: c.adv, pay: pm, coupon: coupon || "—", source: "Website" });')
R('''$("ok-tot").textContent = MR.tk(c.t) + " · " + pm; $("ok-track").href = "track.html#" + id;''',
  '''$("ok-tot").textContent = MR.tk(c.t) + " · " + pm; $("ok-track").href = "track.html#" + id; $("ok-adv").hidden = !c.adv; $("ok-adv").textContent = "এখন " + MR.tk(c.adv) + " bKash/Nagad-এ পাঠান: 01XXX-XXXXXX (Send Money, reference: " + id + ") — demo"; $("ok-msg").href = "https://m.me/rongila.demo?text=" + encodeURIComponent("আমার অর্ডার নম্বর " + id);''')
R('''PAGES["checkout.html"] = ("Checkout", "AUREN checkout — ঠিকানা দিন, Cash on Delivery / bKash / Nagad বাছাই করুন।",''',
  '''PAGES["checkout.html"] = ("Checkout", "রঙিলা checkout — ঠিকানা দিন, Cash on Delivery, অগ্রিম ডেলিভারি চার্জ বা bKash / Nagad বাছাই করুন।",''')
R('''<label class="optc"><input type="radio" name="area" value="in" checked><span><b>ঢাকার ভেতরে</b><small>১–২ দিনে ডেলিভারি</small></span><span>৳৮০</span></label>
        <label class="optc"><input type="radio" name="area" value="out"><span><b>ঢাকার বাইরে</b><small>২–৪ দিনে ডেলিভারি</small></span><span>৳১৫০</span></label>''',
  '''<label class="optc"><input type="radio" name="area" value="in" checked><span><b>ঢাকার ভেতরে</b><small>১–২ দিনে ডেলিভারি</small></span><span>৳৭০</span></label>
        <label class="optc"><input type="radio" name="area" value="out"><span><b>ঢাকার বাইরে</b><small>২–৩ দিনে · ডেলিভারি চার্জ আগে</small></span><span>৳১৩০</span></label>''')
R('<input id="c-note" placeholder="যেমন: উপহারের বাক্সে দিন, ওয়ালেটে নাম খোদাই: RAFI">', '<input id="c-note" placeholder="যেমন: বিকেলে কল দেবেন, উপহার হিসেবে প্যাক করবেন">')
cut('''      <label class="optc"><input type="radio" name="pay" value="COD" checked>''', '''      <p class="demo-tag" style="margin:12px 0 0">''', '''      <label class="optc"><input type="radio" name="pay" value="COD" checked><span><b>Cash on Delivery</b><small>পুরো টাকা পণ্য হাতে পেয়ে (ঢাকার ভেতরে)</small></span></label>
      <label class="optc"><input type="radio" name="pay" value="ADV"><span><b>ডেলিভারি চার্জ আগে, বাকি Cash on Delivery</b><small>শুধু ডেলিভারি চার্জ bKash/Nagad-এ — ঢাকার বাইরের জন্য</small></span></label>
      <label class="optc"><input type="radio" name="pay" value="bKash"><span><b>bKash-এ পুরো টাকা</b><small>অর্ডারের পর পাঠানো নম্বরে Send Money (demo)</small></span></label>
      <label class="optc"><input type="radio" name="pay" value="Nagad"><span><b>Nagad-এ পুরো টাকা</b><small>অর্ডারের পর পাঠানো নম্বরে (demo)</small></span></label></div>
''')
R('''<div class="srow"><span>ডেলিভারি</span><b id="s-ship"></b></div><div class="srow big"><span>মোট</span><b id="s-tot"></b></div></aside>''',
  '''<div class="srow"><span>ডেলিভারি</span><b id="s-ship"></b></div><div class="srow big"><span>মোট</span><b id="s-tot"></b></div><div class="srow" id="s-adv-r" hidden><span>অগ্রিম</span><b id="s-adv"></b></div></aside>''')
R('''<p>১ ঘণ্টার মধ্যে কল করে নিশ্চিত করব। (demo — কোথাও পাঠানো হয়নি)</p>''', '''<p id="ok-adv" class="okadv" hidden></p><p>১ ঘণ্টার মধ্যে কল করে নিশ্চিত করব। (demo — কোথাও পাঠানো হয়নি)</p><a class="btn btn-msg" id="ok-msg" href="#" target="_blank" rel="noopener">{msgr(18)} Messenger-এ অর্ডার নম্বর পাঠান</a>''')

# ---------- track ----------
cut("# ---- track ----", "# ---- bespoke ----", r"""# ---- track ----
TRACK_JS = r'''
(function(){ const $ = id => document.getElementById(id);
  const ST = [["new", "অর্ডার পেয়েছি", "আমরা আপনার অর্ডার পেয়েছি"], ["confirmed", "ফোনে নিশ্চিত", "কল করে সাইজ আর ঠিকানা নিশ্চিত করা হয়েছে"], ["packed", "প্যাক হয়েছে", "প্যাক করে courier-এর জন্য তৈরি"], ["shipped", "Courier-এ দেওয়া হয়েছে", "পথে আছে"], ["done", "ডেলিভারি হয়েছে", "পণ্য পৌঁছে গেছে — ধন্যবাদ!"]];
  function show(id){ id = id.trim().toUpperCase(); if (!id) return; const all = MR.get("rongila-admin:orders", []);
    let o = all.find(x => String(x.id).toUpperCase() === id); if (!o && id === "RG-DEMO") o = { id: "RG-DEMO", status: "shipped", t: Date.now() - 864e5, items: "এমব্রয়ডারি পাঞ্জাবি — ক্রিম (L) ×১", total: 2569, courier: "Steadfast (demo)", cn: "SF-2612034" };
    $("tres").hidden = false;
    if (!o) { $("tres").innerHTML = '<p class="err">এই নম্বরে কোনো অর্ডার পাওয়া যায়নি। Demo-তে চেষ্টা করুন: RG-DEMO</p>'; return; }
    if (o.status === "cancel" || o.status === "rto") { $("tres").innerHTML = `<div class="box"><h2></h2><p class="err">${o.status === "rto" ? "পার্সেলটা ফেরত এসেছে।" : "অর্ডারটা বাতিল করা হয়েছে।"} প্রশ্ন থাকলে Messenger-এ জানান।</p></div>`; $("tres").querySelector("h2").textContent = o.id; return; }
    const k = Math.max(0, ST.findIndex(s => s[0] === o.status));
    $("tres").innerHTML = `<div class="box"><h2></h2><p style="margin:0;color:var(--muted)" id="t-items"></p><p class="cour" id="t-cour" hidden></p><ol class="tl">${ST.map((s, i) => `<li class="${i < k ? "done" : i === k ? (k === ST.length - 1 ? "done" : "now") : ""}"><em>${i <= k ? "✓" : MR.bn(i + 1)}</em><div><b>${s[1]}</b><small>${s[2]}</small></div></li>`).join("")}</ol><p class="demo-tag">Admin panel-এ status বা courier বদলালে এখানে সাথে সাথে বদলায় (demo)।</p></div>`;
    $("tres").querySelector("h2").textContent = o.id + (o.total ? " · " + MR.tk(o.total) : ""); $("t-items").textContent = o.items || "";
    if (o.courier || o.cn) { const c = $("t-cour"); c.hidden = false; c.textContent = "🚚 " + (o.courier || "Courier") + (o.cn ? " · Consignment: " + o.cn : ""); } }
  $("tf").addEventListener("submit", e => { e.preventDefault(); show($("tid").value); history.replaceState(null, "", "#" + $("tid").value.trim().toUpperCase()); });
  const h = decodeURIComponent(location.hash.slice(1)); if (h) { $("tid").value = h; show(h); }
  window.addEventListener("storage", () => { if ($("tid").value) show($("tid").value); });
})();'''
PAGES["track.html"] = ("অর্ডার ট্র্যাক", "রঙিলা অর্ডার ট্র্যাক করুন — অর্ডার নম্বর দিয়ে দেখুন আপনার পার্সেল কোথায়, কোন courier-এ।",
 phero("অর্ডার ট্র্যাক", "অর্ডার <em>কোথায় আছে?</em>", "Checkout-এর পরে পাওয়া অর্ডার নম্বর লিখুন। Demo দেখতে লিখুন: RG-DEMO") + '''
<section style="padding-bottom:80px"><div class="wrap track">
  <form class="tform" id="tf"><label class="sr-only" for="tid">অর্ডার নম্বর</label><input id="tid" placeholder="যেমন RG-12345" autocomplete="off"><button class="btn btn-green" type="submit">ট্র্যাক করুন</button></form>
  <div id="tres" hidden style="margin-top:24px" aria-live="polite"></div>
</div></section>''', TRACK_JS)

""")

# ---------- bespoke/about/journal → offers, order guide, size guide, about ----------
cut("# ---- bespoke ----", "# ---- contact ----", r"""# ---- offers ----
COMBOS = [("কাপল কম্বো", ["halfsilk", "pcream"], 5500, "হাফসিল্ক শাড়ি + এমব্রয়ডারি পাঞ্জাবি — ঈদে দুজনের ম্যাচিং।"),
          ("মা-মেয়ে কম্বো", ["kblock", "kchikan"], 3190, "ব্লক প্রিন্ট + চিকনকারি কুর্তি — দুটো আলাদা সাইজে নিন।"),
          ("সাজের কম্বো", ["necklace", "jhumka"], 2690, "ব্রাইডাল নেকলেস সেট + অক্সিডাইজড ঝুমকা।")]
OFFER_JS = r'''
(function(){ document.querySelectorAll("[data-combo]").forEach(b => b.addEventListener("click", () => { const ids = b.dataset.combo.split(","); let ok = 0; ids.forEach(id => { if (MR.P[id] && MR.P[id].stock > 0) { MR.add(id, 1); ok++; } });
  if (ok) MR.toast("✓ কম্বোর " + MR.bn(ok) + "টা পণ্য Cart-এ — checkout-এ কোড COMBO দিন"); }));
  document.querySelectorAll("[data-copy]").forEach(b => b.addEventListener("click", () => { try { navigator.clipboard.writeText(b.dataset.copy); } catch (e) {} MR.toast("কোড কপি হয়েছে: " + b.dataset.copy); }));
})();'''
PAGES["offers.html"] = ("অফার ও কম্বো", "রঙিলার ঈদ অফার — কম্বো ছাড়, coupon কোড আর ফ্রি ডেলিভারি। অফার শেষ হতে বাকি সময় দেখুন।",
 phero("অফার", "ঈদ অফার ও <em>কম্বো</em>", "সীমিত সময় — অফার শেষ হতে বাকি:") + f'''
<section style="padding-bottom:20px"><div class="wrap"><div class="cdw reveal">{CD}</div></div></section>
<section class="sec tight"><div class="wrap">{head("", "Coupon কোড", center=False)}
  <div class="coupons">{"".join(f'<div class="cpn reveal"><b>{c}</b><span>{d}</span><button class="btn btn-line btn-sm" type="button" data-copy="{c}">কোড কপি করুন</button></div>' for c, d in [("RONG10", "প্রথম অর্ডারে ১০% ছাড়"), ("EID200", "৳২,৫০০+ কেনাকাটায় ৳২০০ ছাড়"), ("ফ্রি ডেলিভারি", "৳৩,০০০-এর বেশি হলে কোড ছাড়াই")])}</div></div></section>
<section class="sec tight"><div class="wrap">{head("", "কম্বো অফার", center=False)}
  <div class="combos">{"".join(f'<div class="combo reveal"><div class="cimgs">{"".join(ph(PI[i]["img"], PI[i]["n"], 500, 500) for i in ids)}</div><div class="cb"><h3>{t}</h3><p>{d}</p><p class="price">{tk(pr)}<s>{tk(sum(PI[i]["p"] for i in ids))}</s></p><button class="btn btn-clay btn-sm" type="button" data-combo="{",".join(ids)}">কম্বো Cart-এ যোগ করুন</button></div></div>' for t, ids, pr, d in COMBOS)}</div>
  <p class="note">Demo — কম্বোর দাম checkout-এ কোড দিয়ে ঠিক হবে (আসল site-এ নিজে থেকে)।</p></div></section>
<section class="sec tight"><div class="wrap">{head("", "ছাড়ে থাকা পণ্য", center=False)}<div class="grid">{"".join(card(p) for p in PRODUCTS if p["o"])}</div></div></section>''', SLIDE_JS + OFFER_JS)

# ---- কীভাবে অর্ডার ----
PAGES["order.html"] = ("কীভাবে অর্ডার করবেন", "রঙিলায় ৪ উপায়ে অর্ডার — Messenger, WhatsApp, website আর Facebook Live। পণ্যের কোড দিয়ে সহজে।",
 phero("কীভাবে অর্ডার করবেন", "৪ উপায়ে <em>অর্ডার করুন</em>", "যেটা সুবিধা — Messenger, WhatsApp, website বা Live। সব জায়গায় পণ্যের কোড (যেমন RG-201) কাজে লাগে।") + f'''
<section class="sec tight"><div class="wrap"><div class="ways">
  <div class="way reveal"><i class="si-msg">{msgr(30)}</i><h2>Messenger-এ</h2><ol><li>পণ্যের ছবির কোণের Messenger বোতাম চাপুন</li><li>নাম আর কোড আগে থেকে লেখা থাকবে — সাইজ যোগ করুন</li><li>নাম, ফোন আর ঠিকানা দিন — আমরা কনফার্ম করব</li></ol><a class="btn btn-msg btn-sm" href="#" data-msg="অর্ডার করতে চাই">{msgr(18)} Messenger খুলুন</a></div>
  <div class="way reveal"><i class="si-wa">{ic("wa", 30)}</i><h2>WhatsApp-এ</h2><ol><li>কোড + সাইজ + পরিমাণ লিখুন (যেমন: RG-201, L, ১টা)</li><li>ঠিকানা পাঠান</li><li>কল করে নিশ্চিত করব</li></ol><a class="btn btn-wa btn-sm" href="#" data-wa="অর্ডার করতে চাই">{ic("wa", 18)} WhatsApp খুলুন</a></div>
  <div class="way reveal"><i class="si-cart">{ic("cart", 30)}</i><h2>Website-এ</h2><ol><li>সাইজ বেছে Cart-এ যোগ করুন</li><li>Checkout-এ নাম, ফোন, ঠিকানা</li><li>অর্ডার নম্বর দিয়ে <a href="track.html">ট্র্যাক</a> করুন</li></ol><a class="btn btn-clay btn-sm" href="shop.html">কেনাকাটা শুরু করুন</a></div>
  <div class="way reveal"><i class="si-live">{ic("live", 30)}</i><h2>Facebook Live-এ</h2><ol><li>প্রতি শুক্রবার রাত ৯টা (demo)</li><li>কমেন্টে লিখুন: কোড + সাইজ (যেমন RG-301 M)</li><li>Inbox-এ ঠিকানা দিন — Live-only ছাড় পাবেন</li></ol><a class="btn btn-line btn-sm" href="#">Page-এ যান</a></div>
</div></div></section>
<section class="sec white"><div class="wrap" style="max-width:860px">{head("পেমেন্ট", "কীভাবে <em>টাকা দেবেন</em>")}
  <div class="prose"><ul><li><b>ঢাকার ভেতরে:</b> পুরো টাকা Cash on Delivery — পণ্য হাতে পেয়ে।</li><li><b>ঢাকার বাইরে:</b> শুধু ডেলিভারি চার্জ (৳১৩০) bKash/Nagad/Rocket-এ আগে, বাকিটা পণ্য হাতে পেয়ে।</li><li>চাইলে পুরো টাকা আগে bKash/Nagad-এ দিতে পারেন।</li><li>পাঠানোর পর Transaction ID Messenger-এ জানান।</li></ul>{PAYS}</div></div></section>
<section class="sec"><div class="wrap">{faq_html(FAQ[:3])}</div></section>''')

# ---- সাইজ চার্ট ----
def tbl(cols, rows): return '<div class="tblw"><table class="szt"><thead><tr>' + "".join(f"<th>{c}</th>" for c in cols) + '</tr></thead><tbody>' + "".join("<tr>" + "".join(f"<td>{v}</td>" for v in r) + "</tr>" for r in rows) + '</tbody></table></div>'
PAGES["size.html"] = ("সাইজ চার্ট", "রঙিলার পাঞ্জাবি, কুর্তি আর চুড়ির সাইজ চার্ট — ইঞ্চিতে বুক, লম্বা আর হাতার মাপ।",
 phero("সাইজ চার্ট", "সঠিক <em>সাইজ বাছুন</em>", "সব মাপ ইঞ্চিতে, কাপড়ের মাপ (শরীরের নয়)। দুই সাইজের মাঝে হলে বড়টা নিন।") + f'''
<section class="sec tight"><div class="wrap szg">
  <div class="box reveal"><h2>পাঞ্জাবি</h2>{tbl(["সাইজ", "বুক", "লম্বা", "হাতা", "কাঁধ"], [["M", "৪০", "৪০", "২৪", "১৮"], ["L", "৪২", "৪২", "২৪.৫", "১৮.৫"], ["XL", "৪৪", "৪৩", "২৫", "১৯"], ["XXL", "৪৬", "৪৪", "২৫.৫", "১৯.৫"]])}</div>
  <div class="box reveal"><h2>কুর্তি ও থ্রি-পিস</h2>{tbl(["সাইজ", "বুক", "কোমর", "লম্বা", "হাতা"], [["S", "৩৬", "৩৪", "৪০", "১৬"], ["M", "৩৮", "৩৬", "৪০", "১৬.৫"], ["L", "৪০", "৩৮", "৪১", "১৭"], ["XL", "৪২", "৪০", "৪১", "১৭.৫"], ["XXL", "৪৪", "৪২", "৪২", "১৮"]])}</div>
  <div class="box reveal"><h2>চুড়ি</h2>{tbl(["সাইজ", "ভেতরের মাপ", "কার জন্য"], [["২.৪", "২ ৪/১৬ ইঞ্চি", "সরু হাত"], ["২.৬", "২ ৬/১৬ ইঞ্চি", "বেশিরভাগের"], ["২.৮", "২ ৮/১৬ ইঞ্চি", "চওড়া হাত"]])}</div>
  <div class="box reveal"><h2>{ic("ruler", 22)} কীভাবে মাপবেন</h2><ol class="prose" style="padding-left:20px"><li><b>বুক:</b> বগলের নিচ দিয়ে বুকের সবচেয়ে চওড়া জায়গা ঘুরিয়ে।</li><li><b>লম্বা:</b> কাঁধের উঁচু জায়গা থেকে যতটা নিচে চান।</li><li><b>হাতা:</b> কাঁধের সেলাই থেকে কব্জি।</li><li>নিজের সবচেয়ে ভালো ফিট পাঞ্জাবি/কুর্তি মেপে মিলিয়ে নেওয়া সবচেয়ে সহজ।</li></ol><p>সন্দেহ থাকলে Messenger-এ উচ্চতা আর ওজন জানান — সাইজ বলে দেব। <a class="btn btn-msg btn-sm" href="#" data-msg="আমার সাইজ জানতে চাই">{msgr(18)} জিজ্ঞেস করুন</a></p></div>
</div></section>''')

# ---- about ----
PAGES["about.html"] = ("আমাদের গল্প", "রঙিলার গল্প — একটা Facebook page থেকে শুরু, আজ সারাদেশে হাজারো ক্রেতা।",
 phero("আমাদের গল্প", "Facebook page থেকে <em>আজকের রঙিলা</em>", "২০১৯ সালে ঘর থেকে শুরু (demo) — আজ ৮ জনের টিম।") + f'''
<section style="padding-bottom:40px"><div class="wrap split">
  <div class="reveal">{ph("about", "ছোট পোশাকের দোকানে courier-এর জন্য পার্সেল প্যাক করছেন মালিক", 1400, 800, lazy=False)}</div>
  <div class="reveal"><span class="eyebrow">শুরুর কথা</span><h2 class="h2">একটা phone আর <em>কয়েকটা শাড়ি</em></h2>
    <p style="color:var(--muted)">২০১৯-এ নিজের কয়েকটা শাড়ির ছবি Facebook-এ দিয়ে শুরু। ক্রেতারা কমেন্টে কোড লিখতেন, আমরা inbox-এ ঠিকানা নিয়ে পাঠাতাম।</p>
    <p style="color:var(--muted)">এখন তাঁতি আর কারিগরদের কাছ থেকে সরাসরি কিনি — তাই দাম কম, মান ভালো। নিজের website-এ এখন অর্ডার আর tracking আরও সহজ।</p></div>
</div></section>
<section class="sec white"><div class="wrap">{head("সংখ্যায় রঙিলা", "আমাদের <em>পথচলা</em>", "(Demo সংখ্যা)")}
  <div class="vals"><div class="vl reveal"><b class="big">৮৫k+</b><span>Facebook follower</span></div><div class="vl reveal"><b class="big">২৪,০০০+</b><span>পার্সেল পৌঁছেছে</span></div><div class="vl reveal"><b class="big">৬৪</b><span>জেলায় ডেলিভারি</span></div><div class="vl reveal"><b class="big">৪.৮/৫</b><span>page rating</span></div></div></div></section>
<section class="sec"><div class="wrap">{head("আমাদের প্রতিশ্রুতি", "যা আমরা <em>কখনো বদলাই না</em>")}{VALS}</div></section>''')

""")

# ---------- contact ----------
R('MR.adminSave("auren-admin:msgs"', 'MR.adminSave("rongila-admin:msgs"')
R('''PAGES["contact.html"] = ("যোগাযোগ", "AUREN-এর সাথে যোগাযোগ — ফোন, WhatsApp, ইমেইল বা atelier showroom।",
 phero("যোগাযোগ", "কথা বলুন <em>আমাদের সাথে</em>", "অর্ডার, bespoke, সাইজ বদল বা মেরামত — আমরা সাধারণত ১ ঘণ্টার মধ্যে উত্তর দিই।")''',
  '''PAGES["contact.html"] = ("যোগাযোগ", "রঙিলার সাথে যোগাযোগ — Messenger, WhatsApp, ফোন বা নিউ মার্কেটের দোকান।",
 phero("যোগাযোগ", "কথা বলুন <em>আমাদের সাথে</em>", "অর্ডার, সাইজ বদল বা পার্সেলের খবর — Messenger-এ সবচেয়ে দ্রুত উত্তর পাবেন।")''')
R('<option>অর্ডার নিয়ে প্রশ্ন</option><option>Bespoke</option><option>জুতার সাইজ বদল</option><option>মেরামত</option><option>ফেরত বা বদল</option><option>অন্য কিছু</option>',
  '<option>অর্ডার নিয়ে প্রশ্ন</option><option>সাইজ বদল</option><option>পার্সেল কোথায়</option><option>পাইকারি (wholesale)</option><option>অন্য কিছু</option>')
R('''    <div class="c"><i>{ic("phone", 22)}</i><div><b>অর্ডার করতে কল করুন</b>''', '''    <div class="c"><i class="si-msg">{msgr(22)}</i><div><b>Messenger</b><a href="#" data-msg="আসসালামু আলাইকুম">m.me/rongila.demo</a></div></div>
    <div class="c"><i>{ic("phone", 22)}</i><div><b>অর্ডার করতে কল করুন</b>''')
R('<div class="c"><i>{ic("mail", 22)}</i><div><b>ইমেইল</b><a href="mailto:hello@auren.shop">hello@auren.shop</a></div></div>', '<div class="c"><i>{ic("mail", 22)}</i><div><b>ইমেইল</b><a href="mailto:hello@rongila.demo">hello@rongila.demo</a></div></div>')
R('<div class="c"><i>{ic("pin", 22)}</i><div><b>Showroom ও workshop</b><span>বাড়ি ১৪, রোড ৭ (demo), ধানমন্ডি, ঢাকা-১২০৫</span></div></div>', '<div class="c"><i>{ic("pin", 22)}</i><div><b>দোকান</b><span>শপ ১২, ৩য় তলা (demo), নিউ মার্কেট, ঢাকা-১২০৫</span></div></div>')
R('<span>প্রতিদিন সকাল ১০টা – রাত ৮টা</span>', '<span>Messenger: সকাল ৯টা – রাত ১১টা · দোকান: সকাল ১১টা – রাত ৮টা (মঙ্গলবার বন্ধ)</span>')

# ---------- faq / legal ----------
cut("# ---- faq / shipping / legal ----", "# ---------------- i18n ----------------", r"""# ---- faq / shipping / legal ----
PAGES["faq.html"] = ("প্রশ্নোত্তর", "রঙিলা নিয়ে সাধারণ প্রশ্ন — অর্ডার, ডেলিভারি চার্জ, অগ্রিম, সাইজ বদল, Live।",
 phero("প্রশ্নোত্তর", "সাধারণ <em>প্রশ্নোত্তর</em>", "উত্তর না পেলে Messenger-এ জিজ্ঞেস করুন।") + f'<section style="padding-bottom:80px"><div class="wrap">{faq_html(FAQ)}</div></section>')
NOTE = '<p class="note">Demo template — আসল website-এ দোকানের নিজের নীতি বসবে।</p>'
PAGES["shipping.html"] = ("ডেলিভারি ও রিটার্ন", "রঙিলার ডেলিভারি চার্জ, সময়, অগ্রিম আর সাইজ বদলের নিয়ম।",
 phero("ডেলিভারি ও রিটার্ন", "ডেলিভারি আর <em>সাইজ বদলের নিয়ম</em>") + f'''
<section style="padding-bottom:80px"><div class="wrap prose">{NOTE}
<h2>ডেলিভারি চার্জ ও সময়</h2><p>ঢাকার ভেতরে ৳৭০ (১–২ দিন), ঢাকার বাইরে ৳১৩০ (২–৩ দিন)। ৳৩,০০০-এর বেশি কেনাকাটায় সারাদেশে ডেলিভারি ফ্রি। Courier: Steadfast / Pathao (demo)।</p>
<h2>ঢাকার বাইরে অগ্রিম</h2><p>ঢাকার বাইরের অর্ডারে শুধু ডেলিভারি চার্জ আগে bKash/Nagad/Rocket-এ দিতে হয় — বাকি টাকা পণ্য হাতে পেয়ে।</p>
<h2>পার্সেল খুলে দেখুন</h2><p>Delivery man-এর সামনে পার্সেল খুলে দেখুন। ভুল পণ্য বা ভাঙা থাকলে সেখানেই ফেরত দিন — কোনো টাকা লাগবে না।</p>
<h2>সাইজ বদল</h2><p>হাতে পাওয়ার ৩ দিনের মধ্যে Messenger-এ জানালে সাইজ বদলে দিই — পরা বা ধোয়া না থাকলে, ট্যাগসহ। নতুন সাইজ পাঠানোর ডেলিভারি চার্জ আমাদের।</p>
<h2>যা ফেরত হয় না</h2><p>অফার/কম্বোতে কেনা গয়না আর কাঁচের চুড়ি (ভাঙা অবস্থায় পৌঁছালে বদলে দিই), পরা বা ধোয়া পোশাক।</p></div></section>''')
PAGES["privacy.html"] = ("গোপনীয়তা নীতি", "রঙিলার গোপনীয়তা নীতি — কোন তথ্য নিই, কেন, কীভাবে রাখি।",
 phero("গোপনীয়তা নীতি", "গোপনীয়তা <em>নীতি</em>") + f'''
<section style="padding-bottom:80px"><div class="wrap prose">{NOTE}
<h2>১. কোন তথ্য নিই</h2><p>অর্ডারের জন্য নাম, মোবাইল, ঠিকানা; Messenger-এ যা লেখেন; যোগাযোগ form-এর বার্তা।</p>
<h2>২. কেন নিই</h2><p>অর্ডার পৌঁছানো, ফোনে নিশ্চিত করা, আর আপনি চাইলে নতুন কালেকশনের খবর দিতে।</p>
<h2>৩. কার সাথে শেয়ার করি</h2><p>শুধু courier-এর সাথে ডেলিভারির জন্য দরকারি তথ্য। কখনো বিক্রি করি না।</p>
<h2>৪. Cart ও পছন্দের তালিকা</h2><p>আপনার browser-এই জমা থাকে, আমাদের server-এ যায় না।</p>
<h2>৫. আপনার অধিকার</h2><p>তথ্য দেখতে, ঠিক করতে বা মুছতে বলতে পারেন — <a href="contact.html">যোগাযোগ করুন</a>।</p></div></section>''')
PAGES["terms.html"] = ("শর্তাবলি", "রঙিলায় কেনাকাটার শর্তাবলি — দাম, অর্ডার নিশ্চিতকরণ, অগ্রিম, ডেলিভারি।",
 phero("শর্তাবলি", "কেনাকাটার <em>শর্তাবলি</em>") + f'''
<section style="padding-bottom:80px"><div class="wrap prose">{NOTE}
<h2>১. দাম</h2><p>সব দাম টাকায়। অফার, কম্বো আর coupon-এর মেয়াদ সীমিত।</p>
<h2>২. অর্ডার নিশ্চিতকরণ</h2><p>ফোনে নিশ্চিত হওয়ার পর পার্সেল পাঠানো হয়। বারবার অর্ডার নিয়ে পার্সেল ফেরত দিলে পরের অর্ডারে পুরো টাকা অগ্রিম চাওয়া হতে পারে।</p>
<h2>৩. রং</h2><p>মোবাইল/কম্পিউটারের ডিসপ্লে ভেদে রং সামান্য আলাদা লাগতে পারে। হাতের কাজের পণ্যে সামান্য অমিল স্বাভাবিক।</p>
<h2>৪. ডেলিভারি ও সাইজ বদল</h2><p>দেখুন <a href="shipping.html">ডেলিভারি ও রিটার্ন</a>।</p></div></section>''')

""")

# ---------- i18n rx + global renames ----------
R('''  [r"^Instagram post (\\S+) \\(demo\\)$", "Instagram post $1 (demo)"], [r"^(.+) — AUREN Journal।$", "$1 — AUREN Journal."],
  [r"^(.+) · পড়তে (\\S+) মিনিট \\(demo লেখা\\)$", "$1 · $2 min read (demo article)"], [r"^(\\S+) মিনিট$", "$1 min"],''',
  '''  [r"^কোড: (\\S+)$", "Code: $1"], [r"^পণ্যের কোড: (\\S+)$", "Product code: $1"], [r"^অর্ডার করতে চাই: (.+)$", "I want to order: $1"], [r"^Messenger-এ অর্ডার: (.+)$", "Order on Messenger: $1"],
  [r"^(\\S+) এখন · (\\S+) হাতে$", "$1 now · $2 on delivery"], [r"^✓ কম্বোর (\\S+)টা পণ্য Cart-এ — checkout-এ কোড COMBO দিন$", "✓ $1 combo items added — use code COMBO at checkout"],
  [r"^কোড কপি হয়েছে: (.+)$", "Code copied: $1"], [r"^🚚 (.+)$", "🚚 $1"], [r"^(\\S+) / (\\S+)$", "$1 / $2"], [r"^Slide (\\S+)$", "Slide $1"],''')
R('''  [r"^(.+?) — (.+) দাম (\\S+)। AUREN, Cash on Delivery।$", "$1 — $2 Price $3. AUREN, Cash on Delivery."],''',
  '''  [r"^(.+?) — (.+) দাম (\\S+)। রঙিলা, কোড (\\S+), Cash on Delivery।$", "$1 — $2 Price $3. Rongila, code $4, Cash on Delivery."],''')
R('''  [r"^(AU-\\S+) · (\\S+)$", "$1 · $2"],''', '''  [r"^(RG-\\S+) · (\\S+)$", "$1 · $2"],''')
R('''  [r"^(.+) \\| AUREN \\(Demo\\)$", "$1 | AUREN (Demo)"],''', '''  [r"^(.+) \\| রঙিলা \\(Demo\\)$", "$1 | Rongila (Demo)"],''')
R('''  [r"^(\\S+) · (Cash on Delivery|bKash|Nagad)$", "$1 · $2"],''', '''  [r"^(\\S+) · (Cash on Delivery|bKash|Nagad|অগ্রিম ডেলিভারি চার্জ \\+ COD)$", "$1 · $2"],''')
s = s.replace("auren-", "rongila-").replace('"auren-lang"', '"rongila-lang"').replace('"AU-"', '"RG-"').replace("AUREN", "রঙিলা").replace("auren", "rongila")
s = s.replace(chr(92) + chr(34) + chr(92) + chr(34) + chr(92) + chr(34), chr(34) * 3)
out = ROOT / "demos" / "rongila-fcommerce" / "src" / "build.py"; out.write_text(s, encoding="utf-8")
print("wrote", out, len(s.splitlines()), "lines")
