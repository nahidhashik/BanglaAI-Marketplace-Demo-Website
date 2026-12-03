"""নকশিঘর (Nokshighor) — F-commerce পোশাক ও গয়নার দোকান, e-commerce demo (multi-page). Reference: teal topbar, কমলা menu, বাঁয়ে slider + ডানে পণ্যের grid, Messenger-কেন্দ্রিক।
ব্যবহার (repo root থেকে):  python3 demos/nokshighor-fcommerce/src/build.py
প্রতিটা পণ্যের আলাদা page (product-<id>.html) আর কোড (NG-xxx); cart/wishlist/checkout localStorage-এ (demo)। Messenger/WhatsApp-এ কোডসহ অর্ডার।
"""
import pathlib, subprocess, sys, html, json
SRC = pathlib.Path(__file__).resolve().parent
OUT = SRC.parent
ROOT = OUT.parent.parent
CSS = (SRC / "style.css").read_text(encoding="utf-8")
BRAND = "নকশিঘর"
BN = str.maketrans("0123456789", "০১২৩৪৫৬৭৮৯")
def bn(x): return str(x).translate(BN)
def tk(n): return "৳" + bn(f"{n:,}")

MARK = '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 4c2 3 2 7 0 10-2-3-2-7 0-10z"/><path d="M4 10c3.6.2 6.6 1.8 8 5-1.6 2.6-5 2.8-8 1.6"/><path d="M20 10c-3.6.2-6.6 1.8-8 5 1.6 2.6 5 2.8 8 1.6"/><path d="M7 20h10"/></svg>'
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

# ---------------- data ----------------
CATS = [("saree", "শাড়ি", "boishakhi"), ("panjabi", "পাঞ্জাবি", "panjabi-teal"), ("jewel", "গয়না", "choker"), ("life", "জীবনধারা", "kantha")]
CN = {c: n for c, n, _ in CATS}
COLORS = {"লাল-সাদা": "#C62828", "অফ-হোয়াইট": "#F3EEE2", "মেরুন": "#7A1F2B", "হলুদ": "#E0A21B", "আকাশি": "#7EC8E3", "টিল": "#1F6E6E", "সাদা": "#F7F5EF", "কালো": "#1B1917"}
SIZE_M = ["M", "L", "XL", "XXL"]
PRODUCTS = [
 dict(id="boishakhi", code="NG-101", img="boishakhi", cat="saree", n="লাল-সাদা বৈশাখী তাঁতের শাড়ি", p=2450, o=2990, r=4.9, rc=184, stock=16, badge="বৈশাখ কালেকশন", colors=None, set=None,
      d="সাদা জমিনে চওড়া লাল পাড় — পহেলা বৈশাখের সকালের জন্য খাঁটি তাঁতের শাড়ি। হালকা, আরামদায়ক, সারাদিন পরা যায়।",
      spec=["দৈর্ঘ্য: ১২ হাত, ব্লাউজ পিসসহ", "উপাদান: সুতি তাঁত", "তাঁতির হাতে বোনা — পাবনা", "প্রথম ধোলাই আলাদা, ঠান্ডা পানিতে"]),
 dict(id="jamdani", code="NG-102", img="jamdani", cat="saree", n="অফ-হোয়াইট ঢাকাই জামদানি", p=7200, o=8800, r=4.9, rc=92, stock=5, badge="বেস্ট সেলার", colors=None, set=None,
      d="অফ-হোয়াইট জমিনে সোনালি আর লাল সুতার জামদানি মোটিফ — বিয়ে, বৈশাখ আর দাওয়াতে রাজকীয়।",
      spec=["দৈর্ঘ্য: ১২ হাত (৫.৫ মিটার), ব্লাউজ পিস আলাদা", "উপাদান: হাফ-কটন জামদানি", "তাঁতির হাতে বোনা — রূপগঞ্জ, নারায়ণগঞ্জ", "শুকনো ধোলাই (dry wash) করুন"]),
 dict(id="katan", code="NG-103", img="katan", cat="saree", n="মেরুন কাতান শাড়ি", p=5400, o=6500, r=4.8, rc=67, stock=7, badge="-১৭%", colors=None, set=None,
      d="গাঢ় মেরুনে সোনালি জরির কাতান — ভারী আঁচল, বিয়ে আর উৎসবের জন্য।",
      spec=["দৈর্ঘ্য: ১২ হাত, ব্লাউজ পিসসহ", "উপাদান: কাতান সিল্ক", "জরির পাড় আর আঁচল", "শুকনো ধোলাই (dry wash)"]),
 dict(id="silk", code="NG-104", img="silk", cat="saree", n="হলুদ রাজশাহী সিল্ক শাড়ি", p=4900, o=5800, r=4.8, rc=58, stock=9, badge="নতুন", colors=["হলুদ"], set=None,
      d="উজ্জ্বল হলুদ রাজশাহী সিল্কে সরু লাল পাড় — গায়ে হলুদ আর বসন্তের অনুষ্ঠানে।",
      spec=["দৈর্ঘ্য: ১২ হাত, ব্লাউজ পিসসহ", "উপাদান: রাজশাহী সিল্ক", "হালকা চকচকে, নরম", "শুকনো ধোলাই (dry wash)"]),
 dict(id="psky", code="NG-201", img="panjabi-sky", cat="panjabi", n="আকাশি সুতি পাঞ্জাবি", p=1490, o=1890, r=4.7, rc=142, stock=26, badge="প্রতিদিনের জন্য", colors=["আকাশি", "সাদা"], set=SIZE_M,
      d="হালকা আকাশি রঙের নরম সুতি পাঞ্জাবি — গরমে আরাম, জুমা আর ঘরোয়া অনুষ্ঠানে।",
      spec=["সাইজ: M, L, XL, XXL — সাইজ চার্ট দেখুন", "উপাদান: ১০০% সুতি", "পাশে পকেট", "মেশিনে ধোয়া যায়"]),
 dict(id="pteal", code="NG-202", img="panjabi-teal", cat="panjabi", n="টিল এমব্রয়ডারি পাঞ্জাবি", p=2790, o=3400, r=4.9, rc=118, stock=15, badge="বেস্ট সেলার", colors=["টিল"], set=SIZE_M,
      d="গাঢ় টিলে বুক জুড়ে সাদা সুতার এমব্রয়ডারি — বৈশাখ, ঈদ আর দাওয়াতে আলাদা।",
      spec=["সাইজ: M, L, XL, XXL — সাইজ চার্ট দেখুন", "উপাদান: সুতি-লিনেন মিক্স", "হাতের এমব্রয়ডারি", "পায়জামা আলাদা"]),
 dict(id="pwhite", code="NG-203", img="panjabi-white", cat="panjabi", n="সাদা বৈশাখী পাঞ্জাবি — লাল সুতার কাজ", p=1990, o=2450, r=4.8, rc=96, stock=20, badge="বৈশাখ কালেকশন", colors=None, set=SIZE_M,
      d="সাদা পাঞ্জাবির গলা আর হাতায় লাল সুতার নকশা — লাল-সাদা শাড়ির সাথে দুজনের ম্যাচিং।",
      spec=["সাইজ: M, L, XL, XXL", "উপাদান: ১০০% সুতি", "লাল সুতার হাতের কাজ", "মেশিনে ধোয়া যায় (উল্টো করে)"]),
 dict(id="choker", code="NG-301", img="choker", cat="jewel", n="অক্সিডাইজড চোকার সেট", p=890, o=1200, r=4.8, rc=133, stock=30, badge="-২৬%", colors=None, set=None,
      d="অক্সিডাইজড রুপালি চোকার আর ম্যাচিং ঝুমকা — শাড়ি আর সালোয়ারে দুটোতেই মানায়।",
      spec=["চোকার + ১ জোড়া ঝুমকা", "অক্সিডাইজড মেটাল, nickel-free", "পেছনে লম্বা করা যায় এমন সুতা", "পানি থেকে দূরে রাখুন"]),
 dict(id="terracotta", code="NG-302", img="terracotta", cat="jewel", n="টেরাকোটা গয়না সেট", p=650, o=850, r=4.7, rc=88, stock=18, badge="হাতে বানানো", colors=None, set=None,
      d="পোড়ামাটির হাতে রং করা মালা আর কানের দুল — বৈশাখী সাজে দেশি ছোঁয়া।",
      spec=["মালা + ১ জোড়া কানের দুল", "পোড়ামাটি, হাতে রং করা", "কারিগর — বগুড়া (demo)", "হাত থেকে পড়লে ভাঙতে পারে"]),
 dict(id="churi", code="NG-303", img="churi", cat="jewel", n="লাল-সাদা চুড়ি সেট (১২টা)", p=380, o=None, r=4.6, rc=104, stock=0, badge=None, colors=None, set=["২.৪", "২.৬", "২.৮"],
      d="শাঁখা-পলা ঢঙের লাল আর সাদা চুড়ি — ১২টার সেট, বৈশাখের শাড়ির সাথে।",
      spec=["১২টা চুড়ি (দুই হাতে ৬টা করে)", "সাইজ: ২.৪, ২.৬, ২.৮", "রেজিন চুড়ি — সহজে ভাঙে না", "সাইজ না মিললে বদলে দিই"]),
 dict(id="kantha", code="NG-401", img="kantha", cat="life", n="নকশিকাঁথা কুশন কভার (২টা)", p=1150, o=1450, r=4.9, rc=61, stock=14, badge="হাতে সেলাই", colors=None, set=None,
      d="গ্রামের নারী কারিগরদের হাতে সেলাই করা নকশিকাঁথার কুশন কভার — বসার ঘরে দেশি রং।",
      spec=["২টা কভার, ১৬×১৬ ইঞ্চি", "উপাদান: সুতি, হাতের কাঁথা ফোঁড়", "কুশন (ভেতরের বালিশ) আলাদা", "হালকা হাতে ধোয়া"]),
 dict(id="pakha", code="NG-402", img="pakha", cat="life", n="রঙিন হাতপাখা সেট (৩টা)", p=450, o=None, r=4.7, rc=77, stock=25, badge=None, colors=None, set=None,
      d="তালপাতা আর রঙিন সুতার হাতপাখা — গরমে কাজে লাগে, দেয়ালে সাজালেও সুন্দর।",
      spec=["৩টা পাখা, ভিন্ন রং", "তালপাতা + সুতার কাজ", "কারিগর — কুষ্টিয়া (demo)", "পানি থেকে দূরে রাখুন"]),
]
PI = {p["id"]: p for p in PRODUCTS}
ORDER_POP = ["boishakhi", "pteal", "jamdani", "pwhite", "choker", "katan", "psky", "silk", "kantha", "terracotta", "pakha", "churi"]
ORDER_NEW = ["silk", "pwhite", "kantha", "boishakhi", "terracotta", "pteal", "katan", "jamdani", "choker", "psky", "pakha", "churi"]

REVIEWS = [("লাল-সাদা শাড়িটা পহেলা বৈশাখের আগের দিন হাতে পেয়েছি। পাড়ের লাল রং ছবির মতোই, তাঁতের কাপড় একদম নরম।", "নুসরাত, রাজশাহী", 5),
           ("আমার আর স্ত্রীর জন্য কাপল কম্বো নিয়েছিলাম — পাঞ্জাবির সাইজ ঠিকঠাক, Messenger-এ খুব দ্রুত উত্তর দিয়েছে।", "শাহেদ, চট্টগ্রাম", 5),
           ("নকশিকাঁথার কুশন কভার দেখে মা খুব খুশি। সেলাই হাতের, ছবির চেয়ে বাস্তবে আরও সুন্দর।", "ইমরান, উত্তরা", 4)]

FAQ = [("কীভাবে অর্ডার করব?", "Website-এ কার্টে যোগ করে checkout করুন, অথবা Messenger / WhatsApp-এ পণ্যের কোড (যেমন NG-202) আর সাইজ লিখে পাঠান। Facebook Live-এ কমেন্টে কোড লিখলেও হবে।"),
       ("ডেলিভারি চার্জ কত?", "ঢাকার ভেতরে ৳৭০, ঢাকার বাইরে ৳১৩০। ৳৩,০০০-এর বেশি কেনাকাটায় ডেলিভারি ফ্রি।"),
       ("ঢাকার বাইরে অগ্রিম দিতে হয়?", "ঢাকার বাইরে শুধু ডেলিভারি চার্জ (৳১৩০) bKash/Nagad-এ আগে পাঠালে হবে, বাকি টাকা পণ্য হাতে পেয়ে।"),
       ("বৈশাখের আগে পাব তো?", "১০ এপ্রিলের মধ্যে অর্ডার করলে ঢাকায় ১৩ এপ্রিলের মধ্যে পৌঁছে দিই (demo)। ঢাকার বাইরে আরও ১–২ দিন আগে অর্ডার করুন।"),
       ("সাইজ না মিললে?", "পণ্য হাতে পাওয়ার ৩ দিনের মধ্যে জানালে বিনা খরচে সাইজ বদলে দিই (পরা বা ধোয়া না থাকলে)। আগে সাইজ চার্ট দেখে নিন।"),
       ("ছবির সাথে পণ্য মিলবে তো?", "সব ছবি আমাদের নিজেদের তোলা। হাতে বোনা আর হাতে বানানো পণ্যে সামান্য অমিল স্বাভাবিক।"),
       ("Live কখন হয়?", "প্রতি শুক্রবার রাত ৯টায় Facebook Live (demo) — নতুন কালেকশন আর Live-only ছাড়।")]

# ---------------- layout ----------------
NAV = [("index.html", "হোম"), ("shop.html#new", "নতুন আগমন"), ("shop.html#cat-saree", "শাড়ি"), ("shop.html#cat-panjabi", "পাঞ্জাবি"), ("shop.html#cat-jewel", "গয়না"), ("shop.html#cat-life", "জীবনধারা"), ("offers.html", "বিশেষ সংগ্রহ"), ("contact.html", "যোগাযোগ")]
MSG_TXT = "আসসালামু আলাইকুম, নকশিঘর থেকে অর্ডার করতে চাই।"

def header(cur):
    def a(h, l): return f'<a href="{h}"{" aria-current=\"page\"" if cur == h else ""}>{l}</a>'
    return f'''<header id="top"><div class="wrap nav">
  <div class="nl"><a class="logo" href="index.html" aria-label="{BRAND} — হোম"><span class="mk" data-brand-logo>{MARK}</span><span class="lt"><b data-brand-name>{BRAND}</b><small>F-Commerce</small></span></a>
  <a class="mbadge" href="#" data-msg="{MSG_TXT}" aria-label="Messenger-এ কথা বলুন">{msgr(26)}</a></div>
  <a class="script" href="index.html" aria-label="{BRAND} — হোম" tabindex="-1"><span>Nokshighor</span><small>F-Commerce</small></a>
  <div class="nr">
  <form class="search" role="search" data-search><label class="sr-only" for="q-top">পণ্য খুঁজুন</label><input id="q-top" type="search" placeholder="সার্চ পণ্য বা কোড (যেমন NG-201)…" autocomplete="off"><button type="submit" aria-label="খুঁজুন">{ic("search", 20)}</button></form>
  <div class="icons">
    <button class="langbtn" type="button" data-i18n-toggle data-i18n-skip lang="en" aria-label="View in English">EN</button>
    <a class="ib lbl hide-xs" href="track.html" aria-label="অর্ডার ট্র্যাক">{ic("user", 22)}<small>Account</small></a>
    <a class="ib lbl hide-xs" href="wishlist.html" aria-label="পছন্দের তালিকা">{ic("heart", 22)}<small>Wishlist</small><span class="n" data-wish-n></span></a>
    <button class="ib lbl" type="button" data-open-cart aria-label="Cart খুলুন">{ic("cart", 22)}<small>Bag</small><span class="n" data-cart-n></span></button>
    <button class="ib burger" type="button" id="burger" aria-expanded="false" aria-controls="mnav" aria-label="মেনু খুলুন"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg></button>
  </div></div>
  <nav class="mnav" id="mnav" aria-label="মোবাইল মেনু"><form class="search" role="search" data-search><label class="sr-only" for="q-m">পণ্য খুঁজুন</label><input id="q-m" type="search" placeholder="পণ্য বা কোড খুঁজুন…" autocomplete="off"><button type="submit" aria-label="খুঁজুন">{ic("search", 18)}</button></form>{"".join(a(h, l) for h, l in NAV)}<a href="order.html">কীভাবে অর্ডার করবেন</a><a href="size.html">সাইজ চার্ট</a><a href="wishlist.html">পছন্দের তালিকা</a><a href="track.html">অর্ডার ট্র্যাক</a></nav>
</div>
<div class="menubar"><div class="wrap mb"><nav class="menu" aria-label="প্রধান মেনু">{"".join(a(h, l) for h, l in NAV)}</nav><span class="mcall">অর্ডার করতে কল করুন: <a href="tel:+8801XXXXXXXXX" data-tel data-phone>01XXX-XXXXXX</a></span></div></div></header>'''

SOCIAL = f'''<div class="social" aria-label="Social media">
  <a href="#" aria-label="Facebook" class="s-fb"><svg width="20" height="20" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M13.5 21v-7.5h2.5l.4-3h-2.9V8.6c0-.9.3-1.5 1.5-1.5h1.5V4.4c-.3 0-1.2-.1-2.3-.1-2.3 0-3.8 1.4-3.8 3.9v2.3H7.9v3h2.5V21z"/></svg></a>
  <a href="#" aria-label="Instagram" class="s-ig"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="currentColor"/></svg></a>
  <a href="#" aria-label="YouTube" class="s-yt"><svg width="20" height="20" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M22 8.2a3 3 0 0 0-2.1-2.1C18 5.6 12 5.6 12 5.6s-6 0-7.9.5A3 3 0 0 0 2 8.2 31 31 0 0 0 1.6 12 31 31 0 0 0 2 15.8a3 3 0 0 0 2.1 2.1c1.9.5 7.9.5 7.9.5s6 0 7.9-.5a3 3 0 0 0 2.1-2.1 31 31 0 0 0 .4-3.8 31 31 0 0 0-.4-3.8zM10 15V9l5.2 3z"/></svg></a>
  <a href="#" data-wa aria-label="WhatsApp" class="s-wa">{ic("wa", 20)}</a></div>'''

PAYS = '<div class="pay" aria-label="Payment মাধ্যম"><span class="pl"><img src="img/pay-bkash.webp" alt="bKash" width="158" height="72" loading="lazy"></span><span class="pl"><img src="img/pay-nagad.webp" alt="Nagad" width="164" height="72" loading="lazy"></span><span class="cod rk">Rocket</span><span class="cod">Cash on Delivery</span></div>'
FOOT = f'''<footer class="ft"><div class="wrap">
  <div class="finfo">
    <div class="fi"><i>{ic("truck", 22)}</i><div><b>ডেলিভারি তথ্য</b><a href="shipping.html">ঢাকায় ৳৭০ · বাইরে ৳১৩০</a></div></div>
    <div class="fi"><i>{ic("return", 22)}</i><div><b>রিটার্ন পলিসি</b><a href="shipping.html">৩ দিনে সাইজ বদল</a></div></div>
    <div class="fi"><i>{ic("cash", 22)}</i><div><b>পেমেন্ট</b><a href="order.html">COD, bKash, Nagad, Rocket</a></div></div>
    {PAYS}</div>
  <div class="fgrid">
    <div class="fbrand"><a class="logo" href="index.html"><span class="mk">{MARK}</span><span class="lt"><b data-brand-name>{BRAND}</b><small>F-Commerce</small></span></a><p>তাঁতের শাড়ি, পাঞ্জাবি, দেশি গয়না আর নকশিকাঁথা — Facebook-এ শুরু, এখন নিজের website-এ (demo)। ঐতিহ্যের রং, আধুনিক রুচি।</p>{SOCIAL}</div>
    <div><h3>কেনাকাটা</h3><ul><li><a href="shop.html">সব পণ্য</a></li><li><a href="offers.html">অফার ও কম্বো</a></li><li><a href="order.html">কীভাবে অর্ডার করবেন</a></li><li><a href="size.html">সাইজ চার্ট</a></li></ul></div>
    <div><h3>সহায়তা</h3><ul><li><a href="track.html">অর্ডার ট্র্যাক করুন</a></li><li><a href="shipping.html">ডেলিভারি ও রিটার্ন</a></li><li><a href="faq.html">প্রশ্নোত্তর</a></li><li><a href="admin.html">Admin panel (demo)</a></li></ul></div>
    <div><h3>যোগাযোগ</h3><ul class="fct"><li><b>অর্ডার করতে কল করুন:</b> <a href="tel:+8801XXXXXXXXX" data-tel data-phone>01XXX-XXXXXX</a></li><li>shop.nokshighor.demo</li><li>📍 বাড়ি ৭, রোড ৪ (demo), ধানমন্ডি, ঢাকা-১২০৫</li><li><a href="about.html">আমাদের গল্প</a> · <a href="contact.html">যোগাযোগ</a></li></ul></div>
  </div>
  <div class="fbar"><span>© <span id="yr">২০২৬</span> <span data-brand-name>{BRAND}</span>। সর্বস্বত্ব সংরক্ষিত। · <a href="privacy.html">গোপনীয়তা</a> · <a href="terms.html">শর্তাবলি</a></span><span>Designed &amp; developed by <a href="https://www.banglaai.io" target="_blank" rel="noopener" style="font-weight:600;text-decoration:underline">www.banglaai.io</a></span></div>
</div></footer>
<a class="fab" href="#" data-msg="{MSG_TXT}" aria-label="Messenger-এ অর্ডার করুন">{msgr(30)}</a>
<div class="drawer" id="drawer" aria-hidden="true" inert><div class="bg" data-close-cart></div>
  <aside class="pn" role="dialog" aria-modal="true" aria-labelledby="dr-t"><div class="dh"><h2 id="dr-t">আপনার Cart</h2><button class="ib" type="button" data-close-cart aria-label="Cart বন্ধ করুন">{ic("x", 20)}</button></div>
    <div class="ship-bar" id="shipbar"></div><div class="dl" id="dlist"></div>
    <div class="df"><div class="tot"><span>মোট</span><span id="dtot">৳০</span></div><a class="btn btn-clay" href="checkout.html">Checkout করুন</a><a class="btn btn-line btn-sm" href="cart.html">পুরো Cart দেখুন</a></div></aside></div>
<div class="toast" id="toast" role="status" aria-live="polite"></div>'''

PJS = {p["id"]: {"n": p["n"], "code": p["code"], "p": p["p"], "o": p["o"], "img": p["img"], "cat": p["cat"], "stock": p["stock"], "colors": p["colors"], "set": p["set"], "sa": p.get("sa", 0)} for p in PRODUCTS}
BASE_JS = "const P=" + json.dumps(PJS, ensure_ascii=False) + ";" + r'''
const LIVE = (function(){ try { return JSON.parse(localStorage.getItem("nokshighor-admin:live")) || null; } catch (e) { return null; } })();
if (LIVE) { (LIVE.added || []).forEach(a => { if (!P[a.id]) P[a.id] = { n: a.n, p: a.p, o: null, img: "new", cat: a.cat, stock: a.stock, colors: null, set: null, sa: 0, x: 1, hidden: !!a.hidden }; });
  Object.keys(LIVE.items || {}).forEach(id => { const p = P[id], o = LIVE.items[id]; if (!p) return; p.stock = o.left; if (o.price) p.p = o.price; p.hidden = !!o.hidden; p.vleft = o.vleft || null; }); }
(function(){
  const CONFIG = { phone: "01XXXXXXXXX", phoneShow: "01XXX-XXXXXX", whatsapp: "8801XXXXXXXXX", waText: "আসসালামু আলাইকুম, আমি নকশিঘর থেকে অর্ডার করতে চাই।", msgr: "https://m.me/nokshighor.demo" };
  const bn = n => String(n).replace(/\d/g, d => "০১২৩৪৫৬৭৮৯"[d]), tk = n => "৳" + bn(Math.round(n).toLocaleString("en-IN"));
  const get = (k, d) => { try { return JSON.parse(localStorage.getItem(k)) || d; } catch (e) { return d; } }, put = (k, v) => { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} };
  const adminSave = (key, rec) => { const a = get(key, []); a.unshift(Object.assign({ t: Date.now(), status: "new", mine: true }, rec)); put(key, a.slice(0, 200)); };
  const FREE = 3000;
  let tt; const toast = (m, html) => { const t = document.getElementById("toast"); if (html) t.innerHTML = html; else t.textContent = m; t.classList.add("show"); clearTimeout(tt); tt = setTimeout(() => t.classList.remove("show"), 3600); };
  const cart = () => get("nokshighor-cart", []), wish = () => get("nokshighor-wish", []);
  const vlabel = it => [it.c, it.s].filter(Boolean).join(" · ");
  const price = it => P[it.id].p + (it.s && P[it.id].set && P[it.id].set.indexOf(it.s) > 0 ? (P[it.id].sa || 0) * P[it.id].set.indexOf(it.s) : 0);
  const subtotal = () => cart().reduce((a, it) => a + price(it) * it.q, 0);
  function badges(){ const n = cart().reduce((a, b) => a + b.q, 0), w = wish().length;
    document.querySelectorAll("[data-cart-n]").forEach(e => { e.textContent = n ? bn(n) : ""; e.dataset.z = n ? "0" : "1"; });
    document.querySelectorAll("[data-wish-n]").forEach(e => { e.textContent = w ? bn(w) : ""; e.dataset.z = w ? "0" : "1"; });
    document.querySelectorAll("[data-wish]").forEach(b => { const on = wish().includes(b.dataset.wish); b.setAttribute("aria-pressed", String(on)); b.setAttribute("aria-label", (on ? "পছন্দের তালিকা থেকে সরান: " : "পছন্দের তালিকায় রাখুন: ") + P[b.dataset.wish].n); }); }
  function add(id, q, c, s){ const a = cart(); c = c || (P[id].colors || [])[0] || ""; s = s || (P[id].set || []).find(v => vOK(id, v)) || (P[id].set || [])[0] || "";
    if (P[id].hidden || P[id].stock <= 0 || !vOK(id, s)) { toast("দুঃখিত, এটা এখন স্টকে নেই"); return; }
    const f = a.find(x => x.id === id && x.c === c && x.s === s); if (f) f.q = Math.min(10, f.q + q); else a.push({ id, q, c, s }); put("nokshighor-cart", a); badges(); drawer();
    toast("", `<span>✓ Cart-এ যোগ হয়েছে: ${P[id].n.replace(/</g, "&lt;")}</span><a href="#" data-open-cart>Cart দেখুন</a>`); }
  function setQ(i, q){ const a = cart(); if (q < 1) a.splice(i, 1); else a[i].q = Math.min(10, q); put("nokshighor-cart", a); badges(); drawer(); document.dispatchEvent(new Event("cart")); }
  function item(it, i, big){ return `<div class="ci"><div class="ph"><img src="img/${P[it.id].img}.webp" alt="" width="72" height="72"></div><div><b><a href="${P[it.id].x ? "shop.html" : "product-" + it.id + ".html"}" style="color:inherit;text-decoration:none"></a></b>${vlabel(it) ? `<small></small><br>` : ""}<div class="qty"><button type="button" data-q="${i}" data-d="-1" aria-label="কমান">−</button><span>${bn(it.q)}</span><button type="button" data-q="${i}" data-d="1" aria-label="বাড়ান">+</button></div><button class="rm" type="button" data-rm="${i}">সরিয়ে দিন</button></div><div class="lp">${tk(price(it) * it.q)}</div></div>`; }
  function fillNames(root){ const a = cart(); root.querySelectorAll(".ci").forEach((el, i) => { el.querySelector("b a").textContent = P[a[i].id].n; const sm = el.querySelector("small"); if (sm) sm.textContent = vlabel(a[i]); }); }
  function drawer(){ const a = cart(), l = document.getElementById("dlist"); if (!l) return;
    l.innerHTML = a.length ? a.map((it, i) => item(it, i)).join("") : `<div class="empty"><p>Cart এখনো খালি।</p><a class="btn btn-green btn-sm" href="shop.html">কেনাকাটা শুরু করুন</a></div>`; fillNames(l);
    const s = subtotal(), left = FREE - s; document.getElementById("dtot").textContent = tk(s);
    const sb = document.getElementById("shipbar"); sb.innerHTML = (left > 0 ? `আরও ${tk(left)} কিনলে ডেলিভারি ফ্রি` : "🎉 আপনি ফ্রি ডেলিভারি পাচ্ছেন") + `<i style="--w:${Math.min(100, Math.round(s / FREE * 100))}%"></i>`; sb.hidden = !a.length; }
  const dr = document.getElementById("drawer");
  const openCart = () => { drawer(); dr.classList.add("open"); dr.inert = false; dr.setAttribute("aria-hidden", "false"); setTimeout(() => dr.querySelector(".dh .ib").focus(), 50); };
  const closeCart = () => { dr.classList.remove("open"); dr.setAttribute("aria-hidden", "true"); dr.inert = true; };
  document.addEventListener("click", e => { const t = e.target;
    const ad = t.closest("[data-add]"); if (ad) { e.preventDefault(); add(ad.dataset.add, 1); return; }
    const w = t.closest("[data-wish]"); if (w) { e.preventDefault(); const a = wish(), id = w.dataset.wish, i = a.indexOf(id); if (i < 0) a.push(id); else a.splice(i, 1); put("nokshighor-wish", a); badges(); toast(i < 0 ? "♥ পছন্দের তালিকায় রাখা হলো" : "পছন্দের তালিকা থেকে সরানো হলো"); document.dispatchEvent(new Event("wish")); return; }
    if (t.closest("[data-open-cart]")) { e.preventDefault(); openCart(); return; }
    if (t.closest("[data-close-cart]")) { closeCart(); return; }
    const q = t.closest("[data-q]"); if (q) { const i = +q.dataset.q; setQ(i, cart()[i].q + +q.dataset.d); return; }
    const rm = t.closest("[data-rm]"); if (rm) { setQ(+rm.dataset.rm, 0); return; } });
  document.addEventListener("keydown", e => { if (e.key === "Escape" && dr.classList.contains("open")) closeCart(); });
  document.querySelectorAll("[data-search]").forEach(f => f.addEventListener("submit", e => { e.preventDefault(); const v = f.querySelector("input").value.trim(); try { sessionStorage.setItem("nokshighor-q", v); } catch (x) {} const u = "shop.html" + (v ? "#q=" + encodeURIComponent(v) : ""); if (/shop\.html$/.test(location.pathname) && v) { location.hash = "q=" + encodeURIComponent(v); } else location.href = u; }));

  // ---- stock v4: admin-এর স্টক website-এ ----
  const vOK = (id, s) => { const p = P[id]; return !(p.vleft && s && p.vleft[s] != null && p.vleft[s] <= 0); };
  function liveSold(a){ try { const L = JSON.parse(localStorage.getItem("nokshighor-admin:live")); if (!L) return;
    a.forEach(it => { const o = L.items && L.items[it.id], n = (L.added || []).find(x => x.id === it.id);
      if (o) { o.left = Math.max(0, o.left - it.q); if (o.vleft && it.s && o.vleft[it.s] != null) o.vleft[it.s] = Math.max(0, o.vleft[it.s] - it.q); }
      if (n) n.stock = Math.max(0, n.stock - it.q); });
    localStorage.setItem("nokshighor-admin:live", JSON.stringify(L)); } catch (e) {} }
  function stockMsg(id, s){ const p = P[id], el = document.querySelector(".pinfo .stock, p.stock"); if (!el) return;
    let n = p.stock; if (p.vleft && s && p.vleft[s] != null) n = p.vleft[s];
    if (p.hidden) { el.className = "stock"; el.style.color = "var(--bad)"; el.textContent = "এই পণ্যটা এখন বিক্রি বন্ধ আছে।"; }
    else if (n <= 0) { el.className = "stock"; el.style.color = "var(--bad)"; el.textContent = p.vleft && s && p.stock > 0 ? "এই মাপ/সাইজ এখন শেষ — অন্যটা বেছে নিন।" : "স্টক শেষ — শীঘ্রই আসছে। কল করে আগাম বুক করতে পারেন।"; }
    else if (n < 10) { el.className = "stock low"; el.style.color = ""; el.textContent = "মাত্র " + bn(n) + "টা বাকি — তাড়াতাড়ি করুন"; }
    else { el.className = "stock ok"; el.style.color = ""; el.textContent = "✓ স্টকে আছে"; }
    const off = p.hidden || n <= 0; ["padd", "pbuy"].forEach(k => { const b = document.getElementById(k); if (b) b.disabled = off; }); }
  function liveCards(){
    if (!LIVE) return;
    const tplAdd = document.querySelector(".pc button[data-add]"), full = tplAdd && tplAdd.classList.contains("add-full") ? " add-full" : "";
    const g = document.getElementById("pgrid"), proto = g && g.querySelector(".pc");
    if (g && proto) (LIVE.added || []).filter(a => !a.hidden && !g.querySelector(`.pc[data-id="${a.id}"]`)).forEach(a => {
      const c = proto.cloneNode(true); c.dataset.id = a.id; c.dataset.cat = a.cat; c.dataset.price = a.p; c.dataset.pop = "-1"; c.dataset.new = "-1"; c.dataset.name = a.n.toLowerCase(); c.hidden = false;
      c.querySelectorAll(".badge,.wish").forEach(x => x.remove()); const bd = document.createElement("span"); bd.className = "badge"; bd.textContent = "নতুন"; c.prepend(bd);
      c.querySelectorAll("a").forEach(x => { x.removeAttribute("href"); x.removeAttribute("tabindex"); });
      const im = c.querySelector(".ph img"); if (im) { im.src = "img/new.webp"; im.alt = a.n; im.removeAttribute("loading"); }
      const h = c.querySelector("h3 a") || c.querySelector("h3"); h.textContent = a.n; const r = c.querySelector(".rate"); if (r) r.textContent = "নতুন এসেছে";
      const cl = c.querySelector(".cat-l"); if (cl) { const ch = document.querySelector(`#chips [data-c="${a.cat}"]`); cl.textContent = ch ? ch.textContent.replace(/\s*\(.*\)$/, "") : ""; }
      const ob = c.querySelector("[data-add], .oos"); if (ob && tplAdd) { const nb = tplAdd.cloneNode(true); ob.replaceWith(nb); }
      c.querySelectorAll("[data-add]").forEach(x => { x.dataset.add = a.id; x.setAttribute("aria-label", "কার্টে যোগ করুন: " + a.n); });
      g.prepend(c); });
    document.querySelectorAll(".pc[data-id]").forEach(c => { const p = P[c.dataset.id]; if (!p) return;
      if (p.hidden) { c.remove(); return; }
      c.dataset.price = p.p; const pr = c.querySelector(".price"); if (pr) { const s = pr.querySelector("s"); pr.textContent = tk(p.p); if (s && !p.x && p.o && p.o > p.p) pr.appendChild(s); }
      const cur = c.querySelector("[data-add], .oos"), gray = [...c.querySelectorAll(".badge")].find(b => b.textContent.trim() === "স্টক শেষ");
      if (p.stock <= 0) { if (cur && cur.matches("[data-add]")) { const o = document.createElement("span"); o.className = "oos" + full; o.textContent = "শীঘ্রই আসছে"; cur.replaceWith(o); }
        if (!gray) { c.querySelectorAll(".badge").forEach(b => b.remove()); const b = document.createElement("span"); b.className = "badge"; b.style.background = "#6B6B6B"; b.textContent = "স্টক শেষ"; c.prepend(b); } }
      else { if (cur && cur.matches(".oos") && tplAdd) { const nb = tplAdd.cloneNode(true); nb.dataset.add = c.dataset.id; nb.setAttribute("aria-label", "কার্টে যোগ করুন: " + p.n); cur.replaceWith(nb); } if (gray) gray.remove(); } });
  }
  function liveProduct(){
    const id = document.body.dataset.pid, p = id && P[id]; if (!LIVE || !p) return;
    const pp = document.getElementById("pprice"); if (pp && pp.firstChild) pp.firstChild.textContent = tk(p.p);
    let sel = null;
    document.querySelectorAll("[data-set]").forEach(b => { const ok = vOK(id, b.dataset.set); b.disabled = !ok; b.classList.toggle("vout", !ok); b.title = ok ? "" : "শেষ";
      if (!ok && !b.querySelector(".vx")) { const x = document.createElement("small"); x.className = "vx"; x.textContent = " (শেষ)"; b.appendChild(x); } });
    const on = document.querySelector('[data-set][aria-pressed="true"]');
    if (on && on.disabled) { const f = [...document.querySelectorAll("[data-set]")].find(b => !b.disabled); if (f) f.click(); }
    sel = (document.querySelector('[data-set][aria-pressed="true"]') || {}).dataset; stockMsg(id, sel ? sel.set : "");
    document.addEventListener("click", e => { const b = e.target.closest("[data-set]"); if (b) setTimeout(() => stockMsg(id, b.dataset.set), 0); });
  }
  window.MR = { P, bn, tk, get, put, adminSave, toast, cart, wish, add, setQ, price, subtotal, item, fillNames, vlabel, badges, FREE, liveSold, vOK };
  liveCards(); setTimeout(liveProduct, 0);
  document.querySelectorAll("[data-phone]").forEach(e => e.textContent = bn(CONFIG.phoneShow));
  document.querySelectorAll("[data-tel]").forEach(a => a.href = "tel:+88" + CONFIG.phone);
  document.querySelectorAll("[data-wa]").forEach(a => { a.href = "https://wa.me/" + CONFIG.whatsapp + "?text=" + encodeURIComponent(a.dataset.wa || CONFIG.waText); a.target = "_blank"; a.rel = "noopener"; });
  // Messenger-এ অর্ডার: data-msg-এর লেখা (পণ্যের নাম + কোড) আগে থেকে বসানো থাকে
  document.querySelectorAll("[data-msg]").forEach(a => { a.href = CONFIG.msgr + "?text=" + encodeURIComponent(a.dataset.msg || CONFIG.waText); a.target = "_blank"; a.rel = "noopener"; });
  const mn = document.getElementById("mnav"), bg = document.getElementById("burger");
  bg.addEventListener("click", () => { const o = mn.classList.toggle("open"); bg.setAttribute("aria-expanded", String(o)); bg.setAttribute("aria-label", o ? "মেনু বন্ধ করুন" : "মেনু খুলুন"); });
  const yr = document.getElementById("yr"); if (yr) yr.textContent = bn(new Date().getFullYear());
  const header = document.getElementById("top"); window.addEventListener("scroll", () => header.classList.toggle("scrolled", scrollY > 10), { passive: true });
  const nfx = document.getElementById("nf"); if (!nfx) { const f = document.createElement("form"); f.id = "nf"; f.hidden = true; f.innerHTML = '<input id="nf-mail">'; document.body.appendChild(f); }
  const ds = document.querySelectorAll(".faq details"); ds.forEach(d => d.addEventListener("toggle", () => { if (d.open) ds.forEach(o => o !== d && (o.open = false)); }));
  if ("IntersectionObserver" in window) { const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); } }), { threshold: 0.08 }); document.querySelectorAll(".reveal").forEach(el => io.observe(el)); }
  else document.querySelectorAll(".reveal").forEach(el => el.classList.add("in"));
  const nf = document.getElementById("nf"); nf.addEventListener("submit", e => { e.preventDefault(); const m = document.getElementById("nf-mail"), v = m.value.trim();
    if (!/^\S+@\S+\.\S+$/.test(v)) { toast("সঠিক ইমেইল ঠিকানা দিন"); m.focus(); return; } adminSave("nokshighor-admin:subs", { id: "NL-" + String(Date.now()).slice(-5), email: v }); m.value = ""; toast("ধন্যবাদ! Subscribe হয়েছে (demo — কোথাও পাঠানো হয়নি)"); });
  document.querySelectorAll("dialog.mod").forEach(d => d.addEventListener("click", e => { if (e.target === d || e.target.closest("[data-close]")) d.close(); }));
  badges(); drawer();
})();
'''

def stars(r): return "★" * round(r) + "☆" * (5 - round(r))
SKW = {"boishakhi": "boishakhi baishakhi boishakh pohela boishakh lal sada red white taat tant tater handloom cotton suti", "jamdani": "jamdani jamdhani dhakai off white offwhite sada", "katan": "katan kaatan maroon meroon benarasi benaroshi zari", "silk": "holud halud yellow rajshahi silk", "psky": "akashi akasi sky blue suti cotton kurta", "pteal": "teal green embroidery embroidered kurta", "pwhite": "sada white boishakhi baishakhi lal suta red kurta", "choker": "choker oxidised oxidized jhumka jumka earring necklace mala", "terracotta": "terracotta terakota pora mati clay mala necklace earring dul", "churi": "churi chudi bangle bangles lal sada red white shakha pola", "kantha": "nakshi nokshi kantha katha cushion kushon cover", "pakha": "hatpakha hat pakha pakha hand fan talpata palm"}
SCAT = {"saree": "sari saree shari sharee", "panjabi": "panjabi punjabi panjabee", "jewel": "gohona gayna gahona jewellery jewelry jewel", "life": "jibondhara jibon dhara lifestyle life home decor"}
_ENP = SRC / "i18n.en.json"
_EN = json.loads(_ENP.read_text(encoding="utf-8")) if _ENP.exists() else {}
def sidx(p):
    parts = [p["n"], p["code"], _EN.get(p["n"], ""), SKW.get(p["id"], ""), CN.get(p["cat"], ""), _EN.get(CN.get(p["cat"], ""), ""), SCAT.get(p["cat"], "")]
    return html.escape(" ".join(x for x in parts if x).lower())
def card(p, lazy=True):
    b = f'<span class="badge{" sale" if p["badge"] and p["badge"].startswith("-") else ""}">{p["badge"]}</span>' if p["badge"] else ""
    if p["stock"] == 0: b = '<span class="badge" style="background:#6B6B6B">স্টক শেষ</span>'
    add = f'<button class="add add-full" type="button" data-add="{p["id"]}" aria-label="কার্টে যোগ করুন: {p["n"]}">{ic("cart", 18, 2.2)} কার্টে যোগ করুন</button>' if p["stock"] else '<span class="oos add-full">শীঘ্রই আসছে</span>'
    msg = f'অর্ডার করতে চাই: {p["n"]} (কোড {p["code"]}) — দাম {tk(p["p"])}'
    return f'''<article class="pc reveal" data-id="{p["id"]}" data-cat="{p["cat"]}" data-price="{p["p"]}" data-pop="{ORDER_POP.index(p["id"])}" data-new="{ORDER_NEW.index(p["id"])}" data-name="{html.escape(p["n"].lower() + " " + p["code"].lower())}" data-s="{sidx(p)}">
  {b}<button class="wish" type="button" data-wish="{p["id"]}" aria-pressed="false" aria-label="পছন্দের তালিকায় রাখুন">{ic("heart", 20)}</button>
  <div class="pimg"><a href="product-{p["id"]}.html" tabindex="-1" aria-hidden="true">{ph(p["img"], p["n"], lazy=lazy)}</a></div>
  <div class="pb"><h3><a href="product-{p["id"]}.html">{p["n"]}</a></h3><span class="sku">কোড: {p["code"]}</span>
  <div class="pr"><span class="price">{tk(p["p"])}{f"<s>{tk(p['o'])}</s>" if p["o"] else ""}</span><a class="cmsg2" href="#" data-msg="{msg}" aria-label="বার্তা পাঠান — Messenger-এ অর্ডার: {p["n"]}">{msgr(18)}<span>বার্তা পাঠান</span></a></div>
  {add}</div></article>'''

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
  <div class="vl reveal"><i>{ic("gift", 24)}</i><b>কারিগরের হাতে বানানো</b><span>তাঁতি আর কারিগরের কাছ থেকে সরাসরি</span></div></div>'''
QUOTES = '<div class="quotes">' + "".join(f'<div class="q reveal"><span class="stars" aria-label="{bn(s)} তারা">{"★" * s}{"☆" * (5 - s)}</span><p>“{t}”</p><b>{w}</b><small>যাচাই করা ক্রেতা (demo — কাল্পনিক রিভিউ)</small></div>' for t, w, s in REVIEWS) + '</div>'
def mini(p):
    return f'''<article class="pc pcm reveal" data-id="{p["id"]}"><div class="pimg"><a href="product-{p["id"]}.html" tabindex="-1" aria-hidden="true">{ph(p["img"], p["n"], lazy=False)}</a><a class="cmsg" href="#" data-msg="অর্ডার করতে চাই: {p["n"]} (কোড {p["code"]})" aria-label="Messenger-এ অর্ডার: {p["n"]}">{msgr(18)}</a></div>
  <div class="pb"><h3><a href="product-{p["id"]}.html">{p["n"]}</a></h3><div class="pr"><span class="price">{tk(p["p"])}{f"<s>{tk(p['o'])}</s>" if p["o"] else ""}</span></div></div></article>'''

def page(fname, title, desc, body, js=""):
    return f'''<!doctype html>
<html lang="bn">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} | {BRAND} (Demo)</title>
<meta name="description" content="{html.escape(desc)}">
<meta name="theme-color" content="#1F6E6E">
<link rel="icon" href="data:,">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@1,600;1,700&family=Noto+Sans+Bengali:wght@400;500;600;700;800&family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<style>
{CSS}
</style>
</head>
<body>

{header(fname)}

<main>
{body}
</main>

{FOOT}

<script>{BASE_JS}{js}</script>
<script>{I18N_JS}</script>
</body>
</html>
'''

PAGES = {}
ROW5 = [PI[i] for i in ["boishakhi", "pteal", "jamdani", "pwhite", "katan"]]
NEWA = [PI[i] for i in ["silk", "kantha", "terracotta", "psky"]]
SIDES = [("side1", "পহেলা বৈশাখ<br>প্রস্তুতি", "offers.html", "লাল-সাদা শাড়ি পরা নারী, পেছনে বৈশাখী রং"),
         ("side2", "জামদানি<br>উৎসব", "shop.html#cat-saree", "জামদানি শাড়ি পরে হাসছেন একজন নারী")]
BANS = [("ban1", "জামদানি<br>কালেকশন", "shop.html#cat-saree", "b-teal"), ("ban2", "বৈশাখী<br>শাড়ি", "product-boishakhi.html", "b-green"),
        ("ban3", "পাঞ্জাবি<br>কালেকশন", "shop.html#cat-panjabi", "b-teal2"), ("ban4", "গয়না ও<br>উপহার", "shop.html#cat-jewel", "b-brown")]
SLIDE_JS = r'''
(function(){ const s = document.querySelector(".slider"); if (!s) return; const sl = [...s.querySelectorAll(".slide")], dots = [...s.querySelectorAll(".dots button")]; let i = 0, t;
  const go = n => { i = (n + sl.length) % sl.length; sl.forEach((x, k) => { x.classList.toggle("on", k === i); x.setAttribute("aria-hidden", String(k !== i)); x.querySelectorAll("a").forEach(a => a.tabIndex = k === i ? 0 : -1); }); dots.forEach((d, k) => d.setAttribute("aria-current", String(k === i))); };
  const auto = () => { clearInterval(t); if (!matchMedia("(prefers-reduced-motion: reduce)").matches) t = setInterval(() => go(i + 1), 5500); };
  s.querySelector(".prev").addEventListener("click", () => { go(i - 1); auto(); }); s.querySelector(".next").addEventListener("click", () => { go(i + 1); auto(); });
  dots.forEach((d, k) => d.addEventListener("click", () => { go(k); auto(); })); s.addEventListener("mouseenter", () => clearInterval(t)); s.addEventListener("mouseleave", auto); go(0); auto();
})();
(function(){ const el = document.querySelectorAll("[data-cd]"); if (!el.length) return; const end = new Date("2027-04-14T00:00:00+06:00").getTime();
  const tick = () => { let d = Math.max(0, end - Date.now()); const v = [864e5, 36e5, 6e4, 1e3].map(u => { const x = Math.floor(d / u); d -= x * u; return x; });
    el.forEach(e => e.querySelectorAll("b").forEach((b, k) => b.textContent = MR.bn(String(v[k]).padStart(2, "0")))); }; tick(); setInterval(tick, 1000);
})();'''
CD = '<div class="cd" data-cd aria-label="অফার শেষ হতে বাকি"><span><b>০০</b>দিন</span><span><b>০০</b>ঘণ্টা</span><span><b>০০</b>মিনিট</span><span><b>০০</b>সেকেন্ড</span></div>'
STEPS = [("msg", "Messenger-এ", "পণ্যের ছবির কোণের Messenger বোতাম চাপুন — নাম আর কোড আগে থেকে লেখা থাকবে।"), ("wa", "WhatsApp-এ", "কোড আর সাইজ লিখে পাঠান, আমরা কল করে নিশ্চিত করব।"),
         ("cart", "Website-এ", "Cart-এ যোগ করে ২ ধাপে checkout — Cash on Delivery।"), ("live", "Facebook Live-এ", "শুক্রবার রাত ৯টায় Live — কমেন্টে কোড + সাইজ লিখুন (demo)।")]
def stepi(k): return msgr(26) if k == "msg" else ic(k, 26)
PAGES = {}
# ---- home ----
PAGES["index.html"] = ("তাঁতের শাড়ি, পাঞ্জাবি, গয়না ও নকশিকাঁথা — F-commerce Shop", "নকশিঘর — Facebook-এর দেশি পোশাকের দোকান: বৈশাখী তাঁতের শাড়ি, জামদানি, কাতান, পাঞ্জাবি, দেশি গয়না আর নকশিকাঁথা। Messenger বা website-এ অর্ডার, Cash on Delivery, সারাদেশে ডেলিভারি।", f'''
<section class="hx2"><div class="wrap">
  <div class="hgrid2">
    <div class="hero2 reveal">{ph("hero", "পুরান ঢাকার পুরোনো বাড়ির উঠানে টিল পাঞ্জাবি আর অফ-হোয়াইট জামদানিতে এক দম্পতি", 1600, 900, lazy=False)}
      <div class="htx"><h1>ঐতিহ্যের রঙে, <em>আধুনিক আপনি</em></h1><p>পহেলা বৈশাখ কালেকশন — তাঁতের শাড়ি, পাঞ্জাবি আর দেশি গয়না।</p><a class="btn btn-gold" href="shop.html">এখনই কিনুন</a></div></div>
    <div class="hstack">{"".join(f'<a class="stile reveal" href="{h}">{ph(img, alt, 900, 500)}<span>{t}</span></a>' for img, t, h, alt in SIDES)}</div>
  </div>
  <div class="bans">{"".join(f'<a class="ban {c} reveal" href="{h}"><span>{t}</span>{ph(img, "", 600, 600)}</a>' for img, t, h, c in BANS)}</div>
</div></section>
<section class="sec tight"><div class="wrap prow">
  <div><div class="head-row reveal"><div><h2 class="h2">বৈশাখের <em>সেরা বাছাই</em></h2></div><a class="more" href="shop.html">সব দেখুন →</a></div>
  <div class="grid5">{"".join(card(p) for p in ROW5)}</div></div>
  <aside class="follow reveal" aria-labelledby="fl-h"><h2 id="fl-h">Follow Us</h2>
    <div class="ig">{"".join(f'<a href="#" aria-label="Instagram post {bn(k)}">{ph(f"insta{k}", "", 500, 500)}</a>' for k in range(1, 5))}</div>
    {SOCIAL}<a class="btn btn-ig" href="#">Instagram-এ অনুসরণ করুন</a></aside>
</div></section>
<section class="sec tight"><div class="wrap">
  {head("", "নতুন আগমন", center=False, right='<a class="more" href="shop.html#new">সব দেখুন →</a>')}
  <div class="grid">{"".join(card(p) for p in NEWA)}</div>
</div></section>
<section class="sec tight"><div class="wrap"><div class="obanner reveal"><div><span class="eyebrow">শুভ নববর্ষ</span><h2>পহেলা বৈশাখ পর্যন্ত <em>বৈশাখী অফার</em></h2><p>কোড <b>BOISHAKH200</b> দিলে ৳২০০ ছাড় (৳২,৫০০+), ৳৩,০০০-এর বেশি হলে ডেলিভারি ফ্রি। বৈশাখ আসতে বাকি:</p>{CD}</div><a class="btn btn-clay" href="offers.html">বিশেষ সংগ্রহ দেখুন →</a></div></div></section>
<section class="sec tight"><div class="wrap">
  {head("", "জনপ্রিয় ক্যাটাগরি", center=False, right='<a class="more" href="shop.html">সব দেখুন →</a>')}
  <div class="cats4">{"".join(f'<a class="ctile reveal" href="shop.html#cat-{c}">{ph(img, "", 600, 600)}<span>{n}</span></a>' for c, n, img in CATS)}</div>
</div></section>
<section class="sec tight"><div class="wrap">
  {head("", "কীভাবে অর্ডার করবেন", center=False, right='<a class="more" href="order.html">বিস্তারিত →</a>')}
  <div class="steps4">{"".join(f'<div class="st reveal"><i class="si-{k}">{stepi(k)}</i><b>{t}</b><span>{d}</span></div>' for k, t, d in STEPS)}</div>
</div></section>
<section class="sec tight"><div class="wrap">
  {head("", "সব পণ্য", center=False, right='<a class="more" href="shop.html">আরও দেখুন →</a>')}
  <div class="grid">{"".join(card(PI[i]) for i in ORDER_POP[:8])}</div>
</div></section>
<section class="sec white"><div class="wrap">{head("কেন নকশিঘর", "যে কারণে ক্রেতারা <em>বারবার ফেরেন</em>")}{VALS}</div></section>
<section class="sec"><div class="wrap">{head("ক্রেতাদের কথা", "তাঁরা <em>কী বলছেন</em>", "Demo — কাল্পনিক রিভিউ; আসল website-এ page-এর আসল রিভিউ বসবে।")}{QUOTES}</div></section>''', SLIDE_JS)

# ---- shop (All Products) ----
SHOP_JS = r'''

const FOLD = s => { s = String(s || "").toLowerCase().replace(/[০-৯]/g, d => "০১২৩৪৫৬৭৮৯".indexOf(d)).replace(/ী/g, "ি").replace(/ূ/g, "ু").replace(/ৎ/g, "ত").replace(/য়/g, "য");
  [["sh", "s"], ["ph", "f"], ["bh", "b"], ["dh", "d"], ["th", "t"], ["kh", "k"], ["gh", "g"], ["ch", "c"], ["jh", "j"], ["ck", "k"], ["ee", "i"], ["oo", "u"], ["aa", "a"], ["ou", "o"], ["z", "j"], ["w", "o"], ["y", "i"], ["v", "b"], ["q", "k"]].forEach(([a, b]) => { s = s.split(a).join(b); });
  return s.replace(/([a-z])\1+/g, "$1").replace(/[^a-z0-9ঀ-৿]+/g, ""); };
const QTOK = q => String(q || "").split(/[\s,]+/).map(FOLD).filter(Boolean);
(function(){ const $ = id => document.getElementById(id), g = $("pgrid"), cards = [...g.querySelectorAll(".pc")];
  const IX = new Map(cards.map(c => [c, FOLD((c.dataset.s || c.dataset.name || "") + " " + c.textContent)]));
  let cat = "all", max = +$("pmax").max, sort = "pop", q = "";
  try { q = sessionStorage.getItem("nokshighor-q") || ""; sessionStorage.removeItem("nokshighor-q"); } catch (e) {}
  const h = location.hash.slice(1); if (h.startsWith("q=")) { try { q = decodeURIComponent(h.slice(2)); } catch (e) { q = h.slice(2); } } if (h.startsWith("cat-")) cat = h.slice(4); if (h === "new") { sort = "new"; $("psort").value = "new"; }
  $("q").value = q;
  function run(){ let n = 0; const qt = QTOK(q);
    cards.forEach(c => { const ok = (cat === "all" || c.dataset.cat === cat) && +c.dataset.price <= max && (!qt.length || qt.every(t => (IX.get(c) || FOLD((c.dataset.s || c.dataset.name || "") + " " + c.textContent)).includes(t))); c.hidden = !ok; if (ok) n++; c.classList.add("in"); });
    const key = { pop: c => +c.dataset.pop, new: c => +c.dataset.new, low: c => +c.dataset.price, high: c => -c.dataset.price }[sort];
    cards.slice().sort((a, b) => key(a) - key(b)).forEach(c => g.appendChild(c));
    $("pcount").textContent = MR.bn(n) + "টা পণ্য"; $("pempty").hidden = n > 0; $("o-max").textContent = MR.tk(max);
    document.querySelectorAll("#chips .chip").forEach(b => b.setAttribute("aria-pressed", String(b.dataset.c === cat))); }
  $("chips").addEventListener("click", e => { const b = e.target.closest(".chip"); if (!b) return; cat = b.dataset.c; history.replaceState(null, "", cat === "all" ? location.pathname : "#cat-" + cat); run(); });
  $("pmax").addEventListener("input", e => { max = +e.target.value; run(); });
  $("psort").addEventListener("change", e => { sort = e.target.value; run(); });
  $("q").addEventListener("input", e => { q = e.target.value.trim(); run(); });
  $("preset").addEventListener("click", () => { cat = "all"; q = ""; $("q").value = ""; max = +$("pmax").max; $("pmax").value = max; run(); });
  window.addEventListener("hashchange", () => { const h = location.hash.slice(1); if (h.startsWith("q=")) { try { q = decodeURIComponent(h.slice(2)); } catch (e) { q = h.slice(2); } $("q").value = q; cat = "all"; run(); window.scrollTo({ top: 0 }); } if (h.startsWith("cat-")) { cat = h.slice(4); run(); window.scrollTo({ top: 0 }); } if (h === "new") { cat = "all"; sort = "new"; $("psort").value = "new"; run(); window.scrollTo({ top: 0 }); } });
  run();
})();'''
MAXP = 8000
PAGES["shop.html"] = ("সব পণ্য", "নকশিঘরের সব পণ্য — শাড়ি, পাঞ্জাবি, গয়না আর নকশিকাঁথা। ধরন, দাম আর নতুন অনুযায়ী খুঁজুন, কোড দিয়েও খোঁজা যায়।", f'''
<section class="shop-head"><div class="wrap"><ol class="crumb"><li><a href="index.html">হোম</a></li><li aria-current="page">সব পণ্য</li></ol><h1>সব পণ্য</h1><p>শাড়ি, পাঞ্জাবি, গয়না আর নকশিকাঁথা — পণ্যের কোড (যেমন NG-201) দিয়েও খুঁজতে পারেন।</p></div></section>
<section style="padding-bottom:70px"><div class="wrap">
  <div class="chips" id="chips" role="group" aria-label="Category"><button class="chip" type="button" data-c="all" aria-pressed="true">সব</button>{"".join(f'<button class="chip" type="button" data-c="{c}" aria-pressed="false">{n}</button>' for c, n, _ in CATS)}</div>
  <h2 class="sr-only">পণ্যের তালিকা</h2><div class="toolbar"><div class="tl"><span class="count" id="pcount" aria-live="polite"></span><label class="range" for="pmax">সর্বোচ্চ দাম <input type="range" id="pmax" min="500" max="{MAXP}" step="250" value="{MAXP}"> <span id="o-max"></span></label></div>
    <div class="tl"><label class="sr-only" for="q">এই তালিকায় খুঁজুন</label><input class="sel" id="q" type="search" placeholder="নাম বা কোড…" style="min-width:150px"><label class="sr-only" for="psort">সাজান</label><select class="sel" id="psort"><option value="pop">জনপ্রিয়</option><option value="new">নতুন আগে</option><option value="low">দাম: কম থেকে বেশি</option><option value="high">দাম: বেশি থেকে কম</option></select></div></div>
  <div class="grid" id="pgrid">{"".join(card(PI[i], lazy=k > 3) for k, i in enumerate(ORDER_POP))}</div>
  <div class="empty" id="pempty" hidden><p>এই filter-এ কোনো পণ্য পাওয়া যায়নি।</p><button class="btn btn-line btn-sm" type="button" id="preset">Filter মুছে দিন</button></div>
</div></section>''', SHOP_JS)

# ---- product pages ----
PROD_JS = r'''
(function(){ const $ = id => document.getElementById(id), id = document.body.dataset.pid, p = MR.P[id];
  let q = 1, c = (p.colors || [])[0] || "", s = (p.set || [])[0] || "";
  const upd = () => { $("pq").textContent = MR.bn(q); const pr = MR.price({ id, s }); $("pprice").firstChild.textContent = MR.tk(pr); };
  document.querySelectorAll("[data-col]").forEach(b => b.addEventListener("click", () => { c = b.dataset.col; document.querySelectorAll("[data-col]").forEach(x => x.setAttribute("aria-pressed", String(x === b))); $("csel").textContent = c; }));
  document.querySelectorAll("[data-set]").forEach(b => b.addEventListener("click", () => { s = b.dataset.set; document.querySelectorAll("[data-set]").forEach(x => x.setAttribute("aria-pressed", String(x === b))); upd(); }));
  $("pm").addEventListener("click", () => { q = Math.max(1, q - 1); upd(); }); $("pp").addEventListener("click", () => { q = Math.min(10, q + 1); upd(); });
  const ab = $("padd"); if (ab) ab.addEventListener("click", () => MR.add(id, q, c, s));
  const bb = $("pbuy"); if (bb) bb.addEventListener("click", () => { MR.add(id, q, c, s); location.href = "checkout.html"; });
  document.querySelectorAll(".thumbs button").forEach(b => b.addEventListener("click", () => { document.querySelectorAll(".thumbs button").forEach(x => x.setAttribute("aria-pressed", String(x === b))); const m = document.querySelector(".gal .main"); m.style.setProperty("--z", b.dataset.z); m.style.setProperty("--o", b.dataset.o); }));
  upd();
})();'''
MSGSIZE_JS = r'''
(function(){ const id = document.body.dataset.pid, p = MR.P[id]; if (!p) return;
  const upd = () => { const s = (document.querySelector('[data-set][aria-pressed="true"]') || {}).dataset, c = (document.querySelector('[data-col][aria-pressed="true"]') || {}).dataset;
    const t = "অর্ডার করতে চাই: " + p.n + " (কোড " + p.code + ")" + (s && s.set ? " — সাইজ " + s.set : "") + (c && c.col ? " — রঙ " + c.col : "");
    const m = document.getElementById("pmsg"), w = document.getElementById("pwa");
    if (m) m.href = "https://m.me/nokshighor.demo?text=" + encodeURIComponent(t); if (w) w.href = "https://wa.me/8801XXXXXXXXX?text=" + encodeURIComponent(t); };
  document.addEventListener("click", e => { if (e.target.closest("[data-set],[data-col]")) setTimeout(upd, 0); }); setTimeout(upd, 0);
})();'''
VIEWS = [("1", "center"), ("1.6", "50% 30%"), ("1.8", "50% 60%"), ("2.2", "50% 85%")]
for p in PRODUCTS:
    rel = [x for x in PRODUCTS if x["cat"] == p["cat"] and x["id"] != p["id"]] + [x for x in PRODUCTS if x["cat"] != p["cat"]]
    rel = rel[:4]
    save = round((1 - p["p"] / p["o"]) * 100) if p["o"] else 0
    sw = ""
    if p["colors"]:
        sw += f'<div class="opt"><b>রঙ: <span id="csel">{p["colors"][0]}</span></b><div class="sw" role="group" aria-label="রঙ">' + "".join(f'<button type="button" data-col="{c}" aria-pressed="{str(i == 0).lower()}"><i style="--c:{COLORS[c]}"></i>{c}</button>' for i, c in enumerate(p["colors"])) + '</div></div>'
    if p["set"]:
        sw += f'<div class="opt"><b>সাইজ {"<a class=szl href=size.html>📏 সাইজ চার্ট</a>" if p["cat"] in ("panjabi", "jewel") else ""}</b><div class="sw" role="group" aria-label="সাইজ">' + "".join(f'<button type="button" data-set="{s}" aria-pressed="{str(i == 0).lower()}">{s}</button>' for i, s in enumerate(p["set"])) + '</div></div>'
    st = p["stock"]
    stock = '<p class="stock" style="color:var(--bad)">স্টক শেষ — শীঘ্রই আসছে। কল করে আগাম বুক করতে পারেন।</p>' if st == 0 else (f'<p class="stock low">মাত্র {bn(st)}টা বাকি — তাড়াতাড়ি করুন</p>' if st < 10 else f'<p class="stock ok">✓ স্টকে আছে</p>')
    msg = f'অর্ডার করতে চাই: {p["n"]} (কোড {p["code"]})'
    buy = f'<div class="buy"><div class="qty" aria-label="পরিমাণ"><button type="button" id="pm" aria-label="কমান">−</button><span id="pq" aria-live="polite">১</span><button type="button" id="pp" aria-label="বাড়ান">+</button></div><button class="btn btn-green" type="button" id="padd"{" disabled" if st == 0 else ""}>Cart-এ যোগ করুন</button><button class="btn btn-clay" type="button" id="pbuy"{" disabled" if st == 0 else ""}>এখনই কিনুন</button><button class="ib" type="button" data-wish="{p["id"]}" aria-pressed="false" aria-label="পছন্দের তালিকায় রাখুন" style="border:1.5px solid var(--line);width:50px;height:50px">{ic("heart", 22)}</button></div>'
    alt = f'<div class="altbuy"><a class="btn btn-msg" href="#" data-msg="{msg}" id="pmsg">{msgr(20)} Messenger-এ অর্ডার</a><a class="btn btn-wa" href="#" data-wa="{msg}" id="pwa">{ic("wa", 20)} WhatsApp-এ অর্ডার</a></div>'
    PAGES[f'product-{p["id"]}.html'] = (p["n"], f'{p["n"]} — {p["d"]} দাম {tk(p["p"])}। নকশিঘর, কোড {p["code"]}, Cash on Delivery।', f'''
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

# ---- cart ----
CART_JS = r'''
(function(){ const $ = id => document.getElementById(id);
  function r(){ const a = MR.cart(); $("clist").innerHTML = a.length ? a.map((it, i) => MR.item(it, i)).join("") : `<div class="empty"><p>Cart এখনো খালি।</p><a class="btn btn-green btn-sm" href="shop.html">কেনাকাটা শুরু করুন</a></div>`; MR.fillNames($("clist"));
    const s = MR.subtotal(); $("csub").textContent = MR.tk(s); $("cship").textContent = !a.length ? "—" : s >= MR.FREE ? "ফ্রি" : "৳৮০ থেকে"; $("cgo").hidden = !a.length;
    $("cnote").textContent = !a.length ? "" : s >= MR.FREE ? "🎉 আপনি ফ্রি ডেলিভারি পাচ্ছেন" : "আরও " + MR.tk(MR.FREE - s) + " কিনলে ডেলিভারি ফ্রি"; }
  document.addEventListener("cart", r); r();
})();'''
PAGES["cart.html"] = ("Cart", "আপনার নকশিঘর Cart — পরিমাণ বদলান, তারপর checkout করুন।",
 phero("Cart", "আপনার <em>Cart</em>") + f'''
<section><div class="wrap co">
  <div class="box"><h2>পণ্য</h2><div id="clist"></div></div>
  <aside class="box sum" aria-label="হিসাব"><h2>হিসাব</h2><div class="srow"><span>পণ্যের দাম</span><b id="csub">৳০</b></div><div class="srow"><span>ডেলিভারি</span><b id="cship">—</b></div>
    <p id="cnote" style="color:var(--clay-text);font-weight:700;font-size:14.5px"></p><a class="btn btn-green" id="cgo" href="checkout.html" style="width:100%">Checkout করুন</a><a class="btn btn-line btn-sm" href="shop.html" style="width:100%;margin-top:10px">আরও কেনাকাটা</a></aside>
</div></section>''', CART_JS)

# ---- wishlist ----
WISH_JS = "const CARDS=" + json.dumps({p["id"]: card(p, lazy=False) for p in PRODUCTS}, ensure_ascii=False) + r''';
(function(){ const g = document.getElementById("wgrid");
  function r(){ const w = MR.wish(); g.innerHTML = w.map(id => CARDS[id]).join(""); g.querySelectorAll(".pc").forEach(c => c.classList.add("in")); document.getElementById("wempty").hidden = w.length > 0; MR.badges(); }
  document.addEventListener("wish", r); r();
})();'''
PAGES["wishlist.html"] = ("পছন্দের তালিকা", "আপনার পছন্দের নকশিঘর পণ্যগুলো এক জায়গায়।",
 phero("পছন্দের তালিকা", "আপনার <em>পছন্দের তালিকা</em>", "♡ চাপলে পণ্য এখানে জমা থাকে — পরে কিনতে পারবেন।") + '''
<section style="padding-bottom:70px"><div class="wrap"><div class="grid" id="wgrid"></div>
  <div class="empty" id="wempty" hidden><p>এখনো কিছু রাখেননি। পণ্যের ছবির কোণের ♡ চাপুন।</p><a class="btn btn-green btn-sm" href="shop.html">পণ্য দেখুন</a></div></div></section>''', WISH_JS)

# ---- checkout ----
CO_JS = r'''
(function(){ const $ = id => document.getElementById(id); let step = 1, coupon = null;
  const CP = { NOKSHI10: { t: "p", v: 10, min: 0, l: "প্রথম অর্ডারে ১০% ছাড়" }, BOISHAKH200: { t: "f", v: 200, min: 2500, l: "ঈদ অফার — ৳২,৫০০+ কেনাকাটায় ৳২০০ ছাড়" } };
  const area = () => (document.querySelector('[name="area"]:checked') || {}).value || "in", pay = () => (document.querySelector('[name="pay"]:checked') || {}).value || "COD";
  function calc(){ const s = MR.subtotal(); let d = 0; if (coupon) { const c = CP[coupon]; d = c.t === "p" ? Math.round(s * c.v / 100) : (s >= c.min ? c.v : 0); }
    const sh = !s ? 0 : s >= MR.FREE ? 0 : area() === "in" ? 70 : 130; const adv = pay() === "ADV" ? (sh || 130) : 0; return { s, d, sh, t: s - d + sh, adv }; }
  function sum(){ const a = MR.cart(), c = calc();
    $("olist").innerHTML = a.map((it, i) => `<div class="mini"><div class="ph"><img src="img/${MR.P[it.id].img}.webp" alt="" width="52" height="52"></div><div><b></b><small></small></div><span>${MR.tk(MR.price(it) * it.q)}</span></div>`).join("") || '<p class="empty">Cart খালি — <a href="shop.html">পণ্য বাছাই করুন</a></p>';
    $("olist").querySelectorAll(".mini").forEach((el, i) => { el.querySelector("b").textContent = MR.P[a[i].id].n; el.querySelector("small").textContent = (MR.vlabel(a[i]) ? MR.vlabel(a[i]) + " · " : "") + "×" + MR.bn(a[i].q); });
    $("s-sub").textContent = MR.tk(c.s); $("s-ship").textContent = c.sh ? MR.tk(c.sh) : (c.s ? "ফ্রি" : "—"); $("s-disc-r").hidden = !c.d; $("s-disc").textContent = "−" + MR.tk(c.d); $("s-tot").textContent = MR.tk(c.t);
    $("s-adv-r").hidden = !c.adv; $("s-adv").textContent = MR.tk(c.adv) + " এখন · " + MR.tk(c.t - c.adv) + " হাতে";
    $("place").textContent = "অর্ডার নিশ্চিত করুন · " + MR.tk(c.t); $("place").disabled = !a.length; $("next1").disabled = !a.length; }
  function go(n){ step = n; $("st1").hidden = n !== 1; $("st2").hidden = n !== 2;
    document.querySelectorAll(".steps span").forEach((s, i) => { s.className = i + 1 < n ? "done" : i + 1 === n ? "on" : ""; }); window.scrollTo({ top: 0, behavior: "smooth" }); }
  $("next1").addEventListener("click", () => { const req = ["c-name", "c-phone", "c-addr"]; const bad = req.filter(x => !$(x).value.trim());
    if (!/^01\d{9}$/.test($("c-phone").value.replace(/\D/g, "").replace(/^88/, ""))) bad.push("c-phone");
    req.forEach(x => $(x).setAttribute("aria-invalid", String(bad.includes(x)))); $("e1").hidden = !bad.length; if (bad.length) { $(bad[0]).focus(); return; } go(2); });
  $("back").addEventListener("click", () => go(1));
  document.querySelectorAll('[name="area"]').forEach(r => r.addEventListener("change", () => { if (area() === "out" && pay() === "COD") document.querySelector('[name="pay"][value="ADV"]').checked = true; sum(); }));
  document.querySelectorAll('[name="pay"]').forEach(r => r.addEventListener("change", sum));
  $("cpbtn").addEventListener("click", () => { const v = $("cp").value.trim().toUpperCase(), c = CP[v];
    if (!c) { coupon = null; $("cpmsg").textContent = "এই code কাজ করছে না। চেষ্টা করুন: NOKSHI10"; $("cpmsg").style.color = "var(--bad)"; }
    else if (MR.subtotal() < c.min) { coupon = null; $("cpmsg").textContent = "এই code-এর জন্য কমপক্ষে " + MR.tk(c.min) + " কেনাকাটা লাগবে"; $("cpmsg").style.color = "var(--bad)"; }
    else { coupon = v; $("cpmsg").textContent = "✓ " + c.l; $("cpmsg").style.color = "var(--ok)"; } sum(); });
  $("place").addEventListener("click", () => { const a = MR.cart(); if (!a.length) return; const c = calc(), id = "NG-" + String(Date.now()).slice(-5);
    const items = a.map(it => MR.P[it.id].n + (MR.vlabel(it) ? " (" + MR.vlabel(it) + ")" : "") + " ×" + MR.bn(it.q)).join(", ");
    const pm = { COD: "Cash on Delivery", ADV: "অগ্রিম ডেলিভারি চার্জ + COD", bKash: "bKash", Nagad: "Nagad" }[pay()];
    MR.adminSave("nokshighor-admin:orders", { id, name: $("c-name").value.trim(), phone: $("c-phone").value.trim(), area: area() === "in" ? "ঢাকার ভেতরে" : "ঢাকার বাইরে", address: $("c-addr").value.trim(), note: $("c-note").value.trim(), items, itemsArr: a.map(it => [MR.P[it.id].n, it.q, it.s || ""]), sub: c.s, disc: c.d, ship: c.sh, total: c.t, adv: c.adv, pay: pm, coupon: coupon || "—", source: "Website" }); MR.liveSold(a);
    MR.put("nokshighor-cart", []); MR.badges(); $("ok-id").textContent = id; $("ok-tot").textContent = MR.tk(c.t) + " · " + pm; $("ok-track").href = "track.html#" + id; $("ok-adv").hidden = !c.adv; $("ok-adv").textContent = "এখন " + MR.tk(c.adv) + " bKash/Nagad-এ পাঠান: 01XXX-XXXXXX (Send Money, reference: " + id + ") — demo"; $("ok-msg").href = "https://m.me/nokshighor.demo?text=" + encodeURIComponent("আমার অর্ডার নম্বর " + id);
    const d = $("ok"); d.showModal ? d.showModal() : d.setAttribute("open", ""); sum(); });
  document.addEventListener("cart", sum); sum();
})();'''
PAGES["checkout.html"] = ("Checkout", "নকশিঘর checkout — ঠিকানা দিন, Cash on Delivery, অগ্রিম ডেলিভারি চার্জ বা bKash / Nagad বাছাই করুন।",
 phero("Checkout", "অর্ডার <em>নিশ্চিত করুন</em>", "২টা ছোট ধাপ — ঠিকানা আর payment। অর্ডার করতে কল করুন: <a href=\"tel:+8801XXXXXXXXX\" data-tel data-phone>01XXX-XXXXXX</a>") + f'''
<section><div class="wrap co">
  <div class="box">
    <div class="steps" aria-hidden="true"><span class="on"><em>১</em>ঠিকানা</span><span><em>২</em>Payment</span><span><em>৩</em>নিশ্চিত</span></div>
    <div id="st1"><h2>ডেলিভারির ঠিকানা</h2><form class="form" onsubmit="return false" novalidate>
      <div class="fld"><label for="c-name">পুরো নাম</label><input id="c-name" autocomplete="name"></div>
      <div class="fld"><label for="c-phone">মোবাইল নম্বর</label><input id="c-phone" type="tel" inputmode="tel" autocomplete="tel" placeholder="01XXXXXXXXX"></div>
      <div class="fld full"><span style="font-weight:700;font-size:14.5px">এলাকা</span><div class="opts" role="radiogroup" aria-label="এলাকা">
        <label class="optc"><input type="radio" name="area" value="in" checked><span><b>ঢাকার ভেতরে</b><small>১–২ দিনে ডেলিভারি</small></span><span>৳৭০</span></label>
        <label class="optc"><input type="radio" name="area" value="out"><span><b>ঢাকার বাইরে</b><small>২–৩ দিনে · ডেলিভারি চার্জ আগে</small></span><span>৳১৩০</span></label></div></div>
      <div class="fld full"><label for="c-addr">পুরো ঠিকানা</label><textarea id="c-addr" autocomplete="street-address" placeholder="বাড়ি, রোড, এলাকা, জেলা"></textarea></div>
      <div class="fld full"><label for="c-note">বিশেষ নির্দেশনা <span style="font-weight:400;color:var(--muted)">(ঐচ্ছিক)</span></label><input id="c-note" placeholder="যেমন: বিকেলে কল দেবেন, উপহার হিসেবে প্যাক করবেন"></div>
      <p class="err full" id="e1" hidden>নাম, সঠিক মোবাইল নম্বর (01XXXXXXXXX) আর ঠিকানা দিন।</p></form>
      <div class="nav-btns"><a class="btn btn-line btn-sm" href="cart.html">← Cart-এ ফিরুন</a><button class="btn btn-green" type="button" id="next1">Payment-এ যান →</button></div></div>
    <div id="st2" hidden><h2>Payment মাধ্যম</h2><div class="opts" role="radiogroup" aria-label="Payment মাধ্যম">
      <label class="optc"><input type="radio" name="pay" value="COD" checked><span><b>Cash on Delivery</b><small>পুরো টাকা পণ্য হাতে পেয়ে (ঢাকার ভেতরে)</small></span></label>
      <label class="optc"><input type="radio" name="pay" value="ADV"><span><b>ডেলিভারি চার্জ আগে, বাকি Cash on Delivery</b><small>শুধু ডেলিভারি চার্জ bKash/Nagad-এ — ঢাকার বাইরের জন্য</small></span></label>
      <label class="optc"><input type="radio" name="pay" value="bKash"><span><b>bKash-এ পুরো টাকা</b><small>অর্ডারের পর পাঠানো নম্বরে Send Money (demo)</small></span></label>
      <label class="optc"><input type="radio" name="pay" value="Nagad"><span><b>Nagad-এ পুরো টাকা</b><small>অর্ডারের পর পাঠানো নম্বরে (demo)</small></span></label></div>
      <p class="demo-tag" style="margin:12px 0 0">Demo — কোনো টাকা কাটা হবে না, কোথাও কিছু পাঠানো হয় না।</p>
      <div class="nav-btns"><button class="btn btn-line btn-sm" type="button" id="back">← ঠিকানা</button><button class="btn btn-clay" type="button" id="place">অর্ডার নিশ্চিত করুন</button></div></div>
  </div>
  <aside class="box sum" aria-label="অর্ডারের হিসাব"><h2>আপনার অর্ডার</h2><div id="olist"></div>
    <div class="coupon"><label class="sr-only" for="cp">Coupon code</label><input id="cp" placeholder="Coupon code"><button class="btn btn-green btn-sm" type="button" id="cpbtn">প্রয়োগ</button></div><p id="cpmsg" aria-live="polite" style="margin:0 0 8px;font-weight:700;font-size:14px"></p>
    <div class="srow"><span>পণ্যের দাম</span><b id="s-sub"></b></div><div class="srow disc" id="s-disc-r" hidden><span>ছাড়</span><b id="s-disc"></b></div><div class="srow"><span>ডেলিভারি</span><b id="s-ship"></b></div><div class="srow big"><span>মোট</span><b id="s-tot"></b></div><div class="srow" id="s-adv-r" hidden><span>অগ্রিম</span><b id="s-adv"></b></div></aside>
</div></section>
<dialog class="mod" id="ok" aria-labelledby="ok-t"><div class="ok"><div class="okc">{ic("check", 34)}</div><h2 id="ok-t">ধন্যবাদ! অর্ডার পেয়েছি</h2><p>অর্ডার নম্বর</p><p class="ono" id="ok-id"></p><p id="ok-tot" style="font-weight:700;color:var(--green)"></p>
  <p id="ok-adv" class="okadv" hidden></p><p>১ ঘণ্টার মধ্যে কল করে নিশ্চিত করব। (demo — কোথাও পাঠানো হয়নি)</p><a class="btn btn-msg" id="ok-msg" href="#" target="_blank" rel="noopener">{msgr(18)} Messenger-এ অর্ডার নম্বর পাঠান</a>
  <a class="btn btn-green" id="ok-track" href="track.html">📦 অর্ডার ট্র্যাক করুন</a><a class="btn btn-line" href="admin.html#demo">🔐 Admin panel-এ অর্ডারটা দেখুন →</a><a class="btn btn-line btn-sm" href="shop.html">আরও কেনাকাটা</a></div></dialog>''', CO_JS)

# ---- track ----
TRACK_JS = r'''
(function(){ const $ = id => document.getElementById(id);
  const ST = [["new", "অর্ডার পেয়েছি", "আমরা আপনার অর্ডার পেয়েছি"], ["confirmed", "ফোনে নিশ্চিত", "কল করে সাইজ আর ঠিকানা নিশ্চিত করা হয়েছে"], ["packed", "প্যাক হয়েছে", "প্যাক করে courier-এর জন্য তৈরি"], ["shipped", "Courier-এ দেওয়া হয়েছে", "পথে আছে"], ["done", "ডেলিভারি হয়েছে", "পণ্য পৌঁছে গেছে — ধন্যবাদ!"]];
  function show(id){ id = id.trim().toUpperCase(); if (!id) return; const all = MR.get("nokshighor-admin:orders", []);
    let o = all.find(x => String(x.id).toUpperCase() === id); if (!o && id === "NG-DEMO") o = { id: "NG-DEMO", status: "shipped", t: Date.now() - 864e5, items: "এমব্রয়ডারি পাঞ্জাবি — ক্রিম (L) ×১", total: 2569, courier: "Steadfast (demo)", cn: "SF-2612034" };
    $("tres").hidden = false;
    if (!o) { $("tres").innerHTML = '<p class="err">এই নম্বরে কোনো অর্ডার পাওয়া যায়নি। Demo-তে চেষ্টা করুন: NG-DEMO</p>'; return; }
    if (o.status === "cancel" || o.status === "rto") { $("tres").innerHTML = `<div class="box"><h2></h2><p class="err">${o.status === "rto" ? "পার্সেলটা ফেরত এসেছে।" : "অর্ডারটা বাতিল করা হয়েছে।"} প্রশ্ন থাকলে Messenger-এ জানান।</p></div>`; $("tres").querySelector("h2").textContent = o.id; return; }
    const k = Math.max(0, ST.findIndex(s => s[0] === o.status));
    $("tres").innerHTML = `<div class="box"><h2></h2><p style="margin:0;color:var(--muted)" id="t-items"></p><p class="cour" id="t-cour" hidden></p><ol class="tl">${ST.map((s, i) => `<li class="${i < k ? "done" : i === k ? (k === ST.length - 1 ? "done" : "now") : ""}"><em>${i <= k ? "✓" : MR.bn(i + 1)}</em><div><b>${s[1]}</b><small>${s[2]}</small></div></li>`).join("")}</ol><p class="demo-tag">Admin panel-এ status বা courier বদলালে এখানে সাথে সাথে বদলায় (demo)।</p></div>`;
    $("tres").querySelector("h2").textContent = o.id + (o.total ? " · " + MR.tk(o.total) : ""); $("t-items").textContent = o.items || "";
    if (o.courier || o.cn) { const c = $("t-cour"); c.hidden = false; c.textContent = "🚚 " + (o.courier || "Courier") + (o.cn ? " · Consignment: " + o.cn : ""); } }
  $("tf").addEventListener("submit", e => { e.preventDefault(); show($("tid").value); history.replaceState(null, "", "#" + $("tid").value.trim().toUpperCase()); });
  const h = decodeURIComponent(location.hash.slice(1)); if (h) { $("tid").value = h; show(h); }
  window.addEventListener("storage", () => { if ($("tid").value) show($("tid").value); });
})();'''
PAGES["track.html"] = ("অর্ডার ট্র্যাক", "নকশিঘর অর্ডার ট্র্যাক করুন — অর্ডার নম্বর দিয়ে দেখুন আপনার পার্সেল কোথায়, কোন courier-এ।",
 phero("অর্ডার ট্র্যাক", "অর্ডার <em>কোথায় আছে?</em>", "Checkout-এর পরে পাওয়া অর্ডার নম্বর লিখুন। Demo দেখতে লিখুন: NG-DEMO") + '''
<section style="padding-bottom:80px"><div class="wrap track">
  <form class="tform" id="tf"><label class="sr-only" for="tid">অর্ডার নম্বর</label><input id="tid" placeholder="যেমন NG-12345" autocomplete="off"><button class="btn btn-green" type="submit">ট্র্যাক করুন</button></form>
  <div id="tres" hidden style="margin-top:24px" aria-live="polite"></div>
</div></section>''', TRACK_JS)

# ---- offers ----
COMBOS = [("বৈশাখী কাপল কম্বো", ["boishakhi", "pwhite"], 4100, "লাল-সাদা তাঁতের শাড়ি + সাদা বৈশাখী পাঞ্জাবি — দুজনের ম্যাচিং।"),
          ("জামদানি + গয়না", ["jamdani", "choker"], 7690, "অফ-হোয়াইট জামদানি + অক্সিডাইজড চোকার সেট।"),
          ("ঘর সাজানোর কম্বো", ["kantha", "pakha"], 1450, "নকশিকাঁথা কুশন কভার + রঙিন হাতপাখা সেট।")]
OFFER_JS = r'''
(function(){ document.querySelectorAll("[data-combo]").forEach(b => b.addEventListener("click", () => { const ids = b.dataset.combo.split(","); let ok = 0; ids.forEach(id => { if (MR.P[id] && MR.P[id].stock > 0) { MR.add(id, 1); ok++; } });
  if (ok) MR.toast("✓ কম্বোর " + MR.bn(ok) + "টা পণ্য Cart-এ — checkout-এ কোড COMBO দিন"); }));
  document.querySelectorAll("[data-copy]").forEach(b => b.addEventListener("click", () => { try { navigator.clipboard.writeText(b.dataset.copy); } catch (e) {} MR.toast("কোড কপি হয়েছে: " + b.dataset.copy); }));
})();'''
PAGES["offers.html"] = ("বিশেষ সংগ্রহ — বৈশাখী অফার ও কম্বো", "নকশিঘরের বৈশাখী অফার — কম্বো ছাড়, coupon কোড আর ফ্রি ডেলিভারি। পহেলা বৈশাখ আসতে বাকি সময় দেখুন।",
 phero("বিশেষ সংগ্রহ", "বৈশাখী অফার ও <em>কম্বো</em>", "পহেলা বৈশাখ পর্যন্ত — বাকি সময়:") + f'''
<section style="padding-bottom:20px"><div class="wrap"><div class="cdw reveal">{CD}</div></div></section>
<section class="sec tight"><div class="wrap">{head("", "Coupon কোড", center=False)}
  <div class="coupons">{"".join(f'<div class="cpn reveal"><b>{c}</b><span>{d}</span><button class="btn btn-line btn-sm" type="button" data-copy="{c}">কোড কপি করুন</button></div>' for c, d in [("NOKSHI10", "প্রথম অর্ডারে ১০% ছাড়"), ("BOISHAKH200", "বৈশাখে ৳২,৫০০+ কেনাকাটায় ৳২০০ ছাড়"), ("ফ্রি ডেলিভারি", "৳৩,০০০-এর বেশি হলে কোড ছাড়াই")])}</div></div></section>
<section class="sec tight"><div class="wrap">{head("", "কম্বো অফার", center=False)}
  <div class="combos">{"".join(f'<div class="combo reveal"><div class="cimgs">{"".join(ph(PI[i]["img"], PI[i]["n"], 500, 500) for i in ids)}</div><div class="cb"><h3>{t}</h3><p>{d}</p><p class="price">{tk(pr)}<s>{tk(sum(PI[i]["p"] for i in ids))}</s></p><button class="btn btn-clay btn-sm" type="button" data-combo="{",".join(ids)}">কম্বো Cart-এ যোগ করুন</button></div></div>' for t, ids, pr, d in COMBOS)}</div>
  <p class="note">Demo — কম্বোর দাম checkout-এ কোড দিয়ে ঠিক হবে (আসল site-এ নিজে থেকে)।</p></div></section>
<section class="sec tight"><div class="wrap">{head("", "ছাড়ে থাকা পণ্য", center=False)}<div class="grid">{"".join(card(p) for p in PRODUCTS if p["o"])}</div></div></section>''', SLIDE_JS + OFFER_JS)

# ---- কীভাবে অর্ডার ----
PAGES["order.html"] = ("কীভাবে অর্ডার করবেন", "নকশিঘরে ৪ উপায়ে অর্ডার — Messenger, WhatsApp, website আর Facebook Live। পণ্যের কোড দিয়ে সহজে।",
 phero("কীভাবে অর্ডার করবেন", "৪ উপায়ে <em>অর্ডার করুন</em>", "যেটা সুবিধা — Messenger, WhatsApp, website বা Live। সব জায়গায় পণ্যের কোড (যেমন NG-201) কাজে লাগে।") + f'''
<section class="sec tight"><div class="wrap"><div class="ways">
  <div class="way reveal"><i class="si-msg">{msgr(30)}</i><h2>Messenger-এ</h2><ol><li>পণ্যের ছবির কোণের Messenger বোতাম চাপুন</li><li>নাম আর কোড আগে থেকে লেখা থাকবে — সাইজ যোগ করুন</li><li>নাম, ফোন আর ঠিকানা দিন — আমরা কনফার্ম করব</li></ol><a class="btn btn-msg btn-sm" href="#" data-msg="অর্ডার করতে চাই">{msgr(18)} Messenger খুলুন</a></div>
  <div class="way reveal"><i class="si-wa">{ic("wa", 30)}</i><h2>WhatsApp-এ</h2><ol><li>কোড + সাইজ + পরিমাণ লিখুন (যেমন: NG-201, L, ১টা)</li><li>ঠিকানা পাঠান</li><li>কল করে নিশ্চিত করব</li></ol><a class="btn btn-wa btn-sm" href="#" data-wa="অর্ডার করতে চাই">{ic("wa", 18)} WhatsApp খুলুন</a></div>
  <div class="way reveal"><i class="si-cart">{ic("cart", 30)}</i><h2>Website-এ</h2><ol><li>সাইজ বেছে Cart-এ যোগ করুন</li><li>Checkout-এ নাম, ফোন, ঠিকানা</li><li>অর্ডার নম্বর দিয়ে <a href="track.html">ট্র্যাক</a> করুন</li></ol><a class="btn btn-clay btn-sm" href="shop.html">কেনাকাটা শুরু করুন</a></div>
  <div class="way reveal"><i class="si-live">{ic("live", 30)}</i><h2>Facebook Live-এ</h2><ol><li>প্রতি শুক্রবার রাত ৯টা (demo)</li><li>কমেন্টে লিখুন: কোড + সাইজ (যেমন NG-301 M)</li><li>Inbox-এ ঠিকানা দিন — Live-only ছাড় পাবেন</li></ol><a class="btn btn-line btn-sm" href="#">Page-এ যান</a></div>
</div></div></section>
<section class="sec white"><div class="wrap" style="max-width:860px">{head("পেমেন্ট", "কীভাবে <em>টাকা দেবেন</em>")}
  <div class="prose"><ul><li><b>ঢাকার ভেতরে:</b> পুরো টাকা Cash on Delivery — পণ্য হাতে পেয়ে।</li><li><b>ঢাকার বাইরে:</b> শুধু ডেলিভারি চার্জ (৳১৩০) bKash/Nagad/Rocket-এ আগে, বাকিটা পণ্য হাতে পেয়ে।</li><li>চাইলে পুরো টাকা আগে bKash/Nagad-এ দিতে পারেন।</li><li>পাঠানোর পর Transaction ID Messenger-এ জানান।</li></ul>{PAYS}</div></div></section>
<section class="sec"><div class="wrap">{faq_html(FAQ[:3])}</div></section>''')

# ---- সাইজ চার্ট ----
def tbl(cols, rows): return '<div class="tblw"><table class="szt"><thead><tr>' + "".join(f"<th>{c}</th>" for c in cols) + '</tr></thead><tbody>' + "".join("<tr>" + "".join(f"<td>{v}</td>" for v in r) + "</tr>" for r in rows) + '</tbody></table></div>'
PAGES["size.html"] = ("সাইজ চার্ট", "নকশিঘরের পাঞ্জাবি আর চুড়ির সাইজ চার্ট — ইঞ্চিতে বুক, লম্বা আর হাতার মাপ।",
 phero("সাইজ চার্ট", "সঠিক <em>সাইজ বাছুন</em>", "সব মাপ ইঞ্চিতে, কাপড়ের মাপ (শরীরের নয়)। দুই সাইজের মাঝে হলে বড়টা নিন।") + f'''
<section class="sec tight"><div class="wrap szg">
  <div class="box reveal"><h2>পাঞ্জাবি</h2>{tbl(["সাইজ", "বুক", "লম্বা", "হাতা", "কাঁধ"], [["M", "৪০", "৪০", "২৪", "১৮"], ["L", "৪২", "৪২", "২৪.৫", "১৮.৫"], ["XL", "৪৪", "৪৩", "২৫", "১৯"], ["XXL", "৪৬", "৪৪", "২৫.৫", "১৯.৫"]])}</div>
  <div class="box reveal"><h2>চুড়ি</h2>{tbl(["সাইজ", "ভেতরের মাপ", "কার জন্য"], [["২.৪", "২ ৪/১৬ ইঞ্চি", "সরু হাত"], ["২.৬", "২ ৬/১৬ ইঞ্চি", "বেশিরভাগের"], ["২.৮", "২ ৮/১৬ ইঞ্চি", "চওড়া হাত"]])}</div>
  <div class="box reveal"><h2>{ic("ruler", 22)} কীভাবে মাপবেন</h2><ol class="prose" style="padding-left:20px"><li><b>বুক:</b> বগলের নিচ দিয়ে বুকের সবচেয়ে চওড়া জায়গা ঘুরিয়ে।</li><li><b>লম্বা:</b> কাঁধের উঁচু জায়গা থেকে যতটা নিচে চান।</li><li><b>হাতা:</b> কাঁধের সেলাই থেকে কব্জি।</li><li>নিজের সবচেয়ে ভালো ফিট পাঞ্জাবি মেপে মিলিয়ে নেওয়া সবচেয়ে সহজ।</li></ol><p>সন্দেহ থাকলে Messenger-এ উচ্চতা আর ওজন জানান — সাইজ বলে দেব। <a class="btn btn-msg btn-sm" href="#" data-msg="আমার সাইজ জানতে চাই">{msgr(18)} জিজ্ঞেস করুন</a></p></div>
</div></section>''')

# ---- about ----
PAGES["about.html"] = ("আমাদের গল্প", "নকশিঘরের গল্প — একটা Facebook page থেকে শুরু, আজ সারাদেশে হাজারো ক্রেতা।",
 phero("আমাদের গল্প", "Facebook page থেকে <em>আজকের নকশিঘর</em>", "২০২০ সালে শুরু (demo) — আজ ৪০+ তাঁতি আর কারিগর আমাদের সাথে।") + f'''
<section style="padding-bottom:40px"><div class="wrap split">
  <div class="reveal">{ph("about", "তাঁতঘরে তাঁতে শাড়ি বুনছেন একজন তাঁতি", 1400, 800, lazy=False)}</div>
  <div class="reveal"><span class="eyebrow">শুরুর কথা</span><h2 class="h2">তাঁতির ঘর থেকে <em>আপনার ঘরে</em></h2>
    <p style="color:var(--muted)">২০২০-এ পাবনা আর রূপগঞ্জের কয়েকজন তাঁতির শাড়ি Facebook-এ তুলে শুরু (demo)। ক্রেতারা কমেন্টে কোড লিখতেন, আমরা inbox-এ ঠিকানা নিয়ে পাঠাতাম।</p>
    <p style="color:var(--muted)">এখন ৪০+ তাঁতি আর কারিগরের কাছ থেকে সরাসরি কিনি — শাড়ি, পাঞ্জাবি, টেরাকোটা আর নকশিকাঁথা। নিজের website-এ এখন অর্ডার আর tracking আরও সহজ।</p></div>
</div></section>
<section class="sec white"><div class="wrap">{head("সংখ্যায় নকশিঘর", "আমাদের <em>পথচলা</em>", "(Demo সংখ্যা)")}
  <div class="vals"><div class="vl reveal"><b class="big">৬২k+</b><span>Facebook follower</span></div><div class="vl reveal"><b class="big">১৮,০০০+</b><span>পার্সেল পৌঁছেছে</span></div><div class="vl reveal"><b class="big">৬৪</b><span>জেলায় ডেলিভারি</span></div><div class="vl reveal"><b class="big">৪.৮/৫</b><span>page rating</span></div></div></div></section>
<section class="sec"><div class="wrap">{head("আমাদের প্রতিশ্রুতি", "যা আমরা <em>কখনো বদলাই না</em>")}{VALS}</div></section>''')

# ---- contact ----
CONTACT_JS = r'''
(function(){ const $ = id => document.getElementById(id);
  $("m-send").addEventListener("click", () => { const n = $("m-name").value.trim(), p = $("m-phone").value.trim(), m = $("m-msg").value.trim();
    if (!n || !p || !m) { $("m-err").hidden = false; return; } $("m-err").hidden = true;
    MR.adminSave("nokshighor-admin:msgs", { id: "MS-" + String(Date.now()).slice(-5), name: n, phone: p, topic: $("m-topic").value, msg: m });
    ["m-name", "m-phone", "m-msg"].forEach(x => $(x).value = ""); $("m-ok").hidden = false; });
})();'''
PAGES["contact.html"] = ("যোগাযোগ", "নকশিঘরের সাথে যোগাযোগ — Messenger, WhatsApp, ফোন বা ধানমন্ডির showroom।",
 phero("যোগাযোগ", "কথা বলুন <em>আমাদের সাথে</em>", "অর্ডার, সাইজ বদল বা পার্সেলের খবর — Messenger-এ সবচেয়ে দ্রুত উত্তর পাবেন।") + f'''
<section><div class="wrap cgrid">
  <div class="box reveal"><h2>বার্তা পাঠান</h2><form class="form" onsubmit="return false" novalidate>
    <div class="fld"><label for="m-name">নাম</label><input id="m-name" autocomplete="name"></div>
    <div class="fld"><label for="m-phone">মোবাইল নম্বর</label><input id="m-phone" type="tel" inputmode="tel" autocomplete="tel" placeholder="01XXXXXXXXX"></div>
    <div class="fld full"><label for="m-topic">বিষয়</label><select id="m-topic"><option>অর্ডার নিয়ে প্রশ্ন</option><option>সাইজ বদল</option><option>বৈশাখের আগে ডেলিভারি</option><option>পার্সেল কোথায়</option><option>পাইকারি (wholesale)</option><option>অন্য কিছু</option></select></div>
    <div class="fld full"><label for="m-msg">বার্তা</label><textarea id="m-msg"></textarea></div>
    <p class="err full" id="m-err" hidden>নাম, মোবাইল আর বার্তা লিখুন।</p>
    <button class="btn btn-green full" type="button" id="m-send">বার্তা পাঠান</button>
    <p class="full" id="m-ok" hidden style="margin:0;color:var(--ok);font-weight:700">ধন্যবাদ! শীঘ্রই উত্তর দেব। (demo — কোথাও পাঠানো হয়নি) <a href="admin.html#demo">🔐 Admin panel-এ দেখুন →</a></p></form></div>
  <div class="cinfo reveal">
    <div class="c"><i class="si-msg">{msgr(22)}</i><div><b>Messenger</b><a href="#" data-msg="আসসালামু আলাইকুম">m.me/nokshighor.demo</a></div></div>
    <div class="c"><i>{ic("phone", 22)}</i><div><b>অর্ডার করতে কল করুন</b><a href="tel:+8801XXXXXXXXX" data-tel data-phone>01XXX-XXXXXX</a></div></div>
    <div class="c"><i>{ic("wa", 22)}</i><div><b>WhatsApp</b><a href="#" data-wa>WhatsApp-এ মেসেজ দিন</a></div></div>
    <div class="c"><i>{ic("mail", 22)}</i><div><b>ইমেইল</b><a href="mailto:hello@nokshighor.demo">hello@nokshighor.demo</a></div></div>
    <div class="c"><i>{ic("pin", 22)}</i><div><b>Showroom</b><span>বাড়ি ৭, রোড ৪ (demo), ধানমন্ডি, ঢাকা-১২০৫</span></div></div>
    <div class="c"><i>{ic("clock", 22)}</i><div><b>খোলা থাকে</b><span>Messenger: সকাল ৯টা – রাত ১১টা · দোকান: সকাল ১১টা – রাত ৮টা (মঙ্গলবার বন্ধ)</span></div></div>
  </div>
</div></section>''', CONTACT_JS)

# ---- faq / shipping / legal ----
PAGES["faq.html"] = ("প্রশ্নোত্তর", "নকশিঘর নিয়ে সাধারণ প্রশ্ন — অর্ডার, ডেলিভারি চার্জ, অগ্রিম, সাইজ বদল, Live।",
 phero("প্রশ্নোত্তর", "সাধারণ <em>প্রশ্নোত্তর</em>", "উত্তর না পেলে Messenger-এ জিজ্ঞেস করুন।") + f'<section style="padding-bottom:80px"><div class="wrap">{faq_html(FAQ)}</div></section>')
NOTE = '<p class="note">Demo template — আসল website-এ দোকানের নিজের নীতি বসবে।</p>'
PAGES["shipping.html"] = ("ডেলিভারি ও রিটার্ন", "নকশিঘরের ডেলিভারি চার্জ, সময়, অগ্রিম আর সাইজ বদলের নিয়ম।",
 phero("ডেলিভারি ও রিটার্ন", "ডেলিভারি আর <em>সাইজ বদলের নিয়ম</em>") + f'''
<section style="padding-bottom:80px"><div class="wrap prose">{NOTE}
<h2>ডেলিভারি চার্জ ও সময়</h2><p>ঢাকার ভেতরে ৳৭০ (১–২ দিন), ঢাকার বাইরে ৳১৩০ (২–৩ দিন)। ৳৩,০০০-এর বেশি কেনাকাটায় সারাদেশে ডেলিভারি ফ্রি। Courier: Steadfast / Pathao (demo)।</p>
<h2>ঢাকার বাইরে অগ্রিম</h2><p>ঢাকার বাইরের অর্ডারে শুধু ডেলিভারি চার্জ আগে bKash/Nagad/Rocket-এ দিতে হয় — বাকি টাকা পণ্য হাতে পেয়ে।</p>
<h2>পার্সেল খুলে দেখুন</h2><p>Delivery man-এর সামনে পার্সেল খুলে দেখুন। ভুল পণ্য বা ভাঙা থাকলে সেখানেই ফেরত দিন — কোনো টাকা লাগবে না।</p>
<h2>সাইজ বদল</h2><p>হাতে পাওয়ার ৩ দিনের মধ্যে Messenger-এ জানালে সাইজ বদলে দিই — পরা বা ধোয়া না থাকলে, ট্যাগসহ। নতুন সাইজ পাঠানোর ডেলিভারি চার্জ আমাদের।</p>
<h2>যা ফেরত হয় না</h2><p>অফার/কম্বোতে কেনা গয়না আর টেরাকোটা (ভাঙা অবস্থায় পৌঁছালে বদলে দিই), পরা বা ধোয়া পোশাক।</p></div></section>''')
PAGES["privacy.html"] = ("গোপনীয়তা নীতি", "নকশিঘরের গোপনীয়তা নীতি — কোন তথ্য নিই, কেন, কীভাবে রাখি।",
 phero("গোপনীয়তা নীতি", "গোপনীয়তা <em>নীতি</em>") + f'''
<section style="padding-bottom:80px"><div class="wrap prose">{NOTE}
<h2>১. কোন তথ্য নিই</h2><p>অর্ডারের জন্য নাম, মোবাইল, ঠিকানা; Messenger-এ যা লেখেন; যোগাযোগ form-এর বার্তা।</p>
<h2>২. কেন নিই</h2><p>অর্ডার পৌঁছানো, ফোনে নিশ্চিত করা, আর আপনি চাইলে নতুন কালেকশনের খবর দিতে।</p>
<h2>৩. কার সাথে শেয়ার করি</h2><p>শুধু courier-এর সাথে ডেলিভারির জন্য দরকারি তথ্য। কখনো বিক্রি করি না।</p>
<h2>৪. Cart ও পছন্দের তালিকা</h2><p>আপনার browser-এই জমা থাকে, আমাদের server-এ যায় না।</p>
<h2>৫. আপনার অধিকার</h2><p>তথ্য দেখতে, ঠিক করতে বা মুছতে বলতে পারেন — <a href="contact.html">যোগাযোগ করুন</a>।</p></div></section>''')
PAGES["terms.html"] = ("শর্তাবলি", "নকশিঘরে কেনাকাটার শর্তাবলি — দাম, অর্ডার নিশ্চিতকরণ, অগ্রিম, ডেলিভারি।",
 phero("শর্তাবলি", "কেনাকাটার <em>শর্তাবলি</em>") + f'''
<section style="padding-bottom:80px"><div class="wrap prose">{NOTE}
<h2>১. দাম</h2><p>সব দাম টাকায়। অফার, কম্বো আর coupon-এর মেয়াদ সীমিত।</p>
<h2>২. অর্ডার নিশ্চিতকরণ</h2><p>ফোনে নিশ্চিত হওয়ার পর পার্সেল পাঠানো হয়। বারবার অর্ডার নিয়ে পার্সেল ফেরত দিলে পরের অর্ডারে পুরো টাকা অগ্রিম চাওয়া হতে পারে।</p>
<h2>৩. রং</h2><p>মোবাইল/কম্পিউটারের ডিসপ্লে ভেদে রং সামান্য আলাদা লাগতে পারে। হাতের কাজের পণ্যে সামান্য অমিল স্বাভাবিক।</p>
<h2>৪. ডেলিভারি ও সাইজ বদল</h2><p>দেখুন <a href="shipping.html">ডেলিভারি ও রিটার্ন</a>।</p></div></section>''')

# ---------------- i18n ----------------
DP = SRC / "i18n.en.json"; BP = SRC / "i18n.blocks.json"
I18N_DICT = {k: v for k, v in json.loads(DP.read_text(encoding="utf-8")).items() if v} if DP.exists() else {}
I18N_BLOCKS = json.loads(BP.read_text(encoding="utf-8")) if BP.exists() else {}
I18N_RX = [
  [r"^(\S+) এখন · (\S+) হাতে$", "$1 now · $2 on delivery"],
  [r"^✓ Cart-এ যোগ হয়েছে: (.+)$", "✓ Added to cart: $1"],
  [r"^আরও (\S+) কিনলে ডেলিভারি ফ্রি$", "Spend $1 more for free delivery"],
  [r"^(\S+)টা পণ্য$", "$1 products"],
  [r"^অর্ডার নিশ্চিত করুন · (\S+)$", "Place order · $1"],
  [r"^এই code-এর জন্য কমপক্ষে (\S+) কেনাকাটা লাগবে$", "This code needs a minimum spend of $1"],
  [r"^(.+) · ×(\S+)$", "$1 · ×$2"], [r"^×(\S+)$", "×$1"],
  [r"^(\S+) · (Cash on Delivery|bKash|Nagad|অগ্রিম ডেলিভারি চার্জ \+ COD)$", "$1 · $2"],
  [r"^(NG-\S+) · (\S+)$", "$1 · $2"],
  [r"^পছন্দের তালিকায় রাখুন: (.+)$", "Add to wishlist: $1"], [r"^পছন্দের তালিকা থেকে সরান: (.+)$", "Remove from wishlist: $1"],
  [r"^কার্টে যোগ করুন: (.+)$", "Add to cart: $1"], [r"^বার্তা পাঠান — Messenger-এ অর্ডার: (.+)$", "Send a message — order on Messenger: $1"], [r"^Instagram post (\S+)$", "Instagram post $1"],
  [r"^\((\S+) রিভিউ, demo\)$", "($1 reviews, demo)"], [r"^· (\S+) রিভিউ \(demo\)$", "· $1 reviews (demo)"],
  [r"^(.+) \| নকশিঘর \(Demo\)$", "$1 | Nokshighor (Demo)"],
  [r"^(.+?) — (.+) দাম (\S+)। নকশিঘর, কোড (\S+), Cash on Delivery।$", "$1 — $2 Price $3. Nokshighor, code $4, Cash on Delivery."],
  [r"^মাত্র (\S+)টা বাকি — তাড়াতাড়ি করুন$", "Only $1 left — hurry"], [r"^(\S+)% ছাড়$", "$1% off"], [r"^-(\S+)%$", "-$1%"],
  [r"^(.+) · (.+)$", "$1 · $2"], [r"^(.+) ×(\S+)$", "$1 ×$2"],
  [r"^✓ (.+)$", "✓ $1"],
  [r"^(.+) \((.+)\)$", "$1 ($2)"],
  [r"^কোড: (\S+)$", "Code: $1"], [r"^পণ্যের কোড: (\S+)$", "Product code: $1"], [r"^অর্ডার করতে চাই: (.+)$", "I want to order: $1"], [r"^Messenger-এ অর্ডার: (.+)$", "Order on Messenger: $1"],
  [r"^✓ কম্বোর (\S+)টা পণ্য Cart-এ — checkout-এ কোড COMBO দিন$", "✓ $1 combo items added — use code COMBO at checkout"],
  [r"^কোড কপি হয়েছে: (.+)$", "Code copied: $1"], [r"^🚚 (.+)$", "🚚 $1"], [r"^(\S+) / (\S+)$", "$1 / $2"], [r"^Slide (\S+)$", "Slide $1"],
  [r"^ছবি (\S+)$", "Image $1"], [r"^(\S+) থেকে$", "From $1"], [r"^(\S+) তারা$", "$1 stars"],
]
I18N_KIT = (ROOT / "templates" / "i18n" / "i18n.js").read_text(encoding="utf-8")
I18N_JS = "window.I18N = " + json.dumps({"key": "nokshighor-lang", "dict": I18N_DICT, "rx": I18N_RX, "blocks": I18N_BLOCKS}, ensure_ascii=False).replace("</", "<\\/") + ";\n" + I18N_KIT

# ---------------- write ----------------
cfg = OUT / "themekit.config.js"
for fname, val in PAGES.items():
    title, desc, body = val[0], val[1], val[2]
    js = val[3] if len(val) > 3 else ""
    out = page(fname, title, desc, body, js)
    if len(val) > 4: out = out.replace("<body>", f'<body data-pid="{val[4]}">', 1)
    (OUT / fname).write_text(out, encoding="utf-8")
    if cfg.exists():
        subprocess.run([sys.executable, str(ROOT / "tools" / "add_themekit.py"), str(OUT / fname), str(cfg)], check=True, stdout=subprocess.DEVNULL)
print("built", len(PAGES), "pages")
