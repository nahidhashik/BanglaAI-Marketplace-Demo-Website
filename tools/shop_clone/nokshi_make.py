"""নকশিঘর (Nokshighor) — রঙিলার build.py থেকে বানানো দ্বিতীয় F-commerce shop।
Reference: Rang Bangladesh-এর cream layout — বাঁয়ে logo + Messenger, মাঝখানে script logo, ডানে search + icon,
নিচে সাধারণ menu; hero + পাশে ২টা tile; ৪টা রঙিন category banner; ৫টা পণ্যের সারি + পাশে "Follow Us" Instagram grid।
চালান: python3 tools/shop_clone/nokshi_make.py && python3 demos/nokshighor-fcommerce/src/build.py
"""
import pathlib, re, shutil

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "demos" / "rongila-fcommerce"
DST = ROOT / "demos" / "nokshighor-fcommerce"
(DST / "src").mkdir(parents=True, exist_ok=True)
(DST / "img").mkdir(exist_ok=True)
for f in ["pay-bkash.webp", "pay-nagad.webp", "new.webp"]:
    shutil.copy(SRC / "img" / f, DST / "img" / f)

s = (SRC / "src" / "build.py").read_text(encoding="utf-8")

def cut(a, b, new):
    """a থেকে b-এর আগ পর্যন্ত বদলায় (b থাকে)।"""
    global s
    i = s.index(a); j = s.index(b, i)
    s = s[:i] + new + s[j:]

def R(a, b, n=1):
    global s
    assert a in s, a[:80]
    s = s.replace(a, b, n)

# ---------------- data ----------------
DATA = r'''CATS = [("saree", "শাড়ি", "boishakhi"), ("panjabi", "পাঞ্জাবি", "panjabi-teal"), ("jewel", "গয়না", "choker"), ("life", "জীবনধারা", "kantha")]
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
'''
cut("CATS = [", "MSG_TXT = ", DATA)

s = s.replace('<path d="M7 20V5h6a4 4 0 0 1 0 8H7"/><path d="M12 13l5 7"/>', '<path d="M12 4c2 3 2 7 0 10-2-3-2-7 0-10z"/><path d="M4 10c3.6.2 6.6 1.8 8 5-1.6 2.6-5 2.8-8 1.6"/><path d="M20 10c-3.6.2-6.6 1.8-8 5 1.6 2.6 5 2.8 8 1.6"/><path d="M7 20h10"/>')
# ---------------- global renames ----------------
for a, b in [("রঙিলা", "নকশিঘর"), ("রঙিলার", "নকশিঘরের"), ("রঙিলায়", "নকশিঘরে"), ("Rongila", "Nokshighor"), ("rongila", "nokshighor"),
             ("RG-", "NG-"), ('"RG"', '"NG"'), ("RONG10", "NOKSHI10"), ("EID200", "BOISHAKH200"),
             ("Cart-এ যোগ করুন: ", "কার্টে যোগ করুন: ")]:
    s = s.replace(a, b)
s = s.replace("নকশিঘরর", "নকশিঘরের").replace("নকশিঘরয়", "নকশিঘরে")
s = s.replace("2027-03-08T23:59:00+06:00", "2027-04-14T00:00:00+06:00")
s = s.replace('<meta name="theme-color" content="#0F7C80">', '<meta name="theme-color" content="#1F6E6E">')
s = s.replace("family=Noto+Sans+Bengali:wght@400;500;600;700;800&family=Plus+Jakarta+Sans", "family=Cormorant+Garamond:ital,wght@1,600;1,700&family=Noto+Sans+Bengali:wght@400;500;600;700;800&family=Plus+Jakarta+Sans")

# ---------------- header ----------------
i = s.index('<div class="topbar">'); j = s.index("<header", i)
s = s[:i] + s[j:]
R('<a class="logo" href="index.html"', '<div class="nl"><a class="logo" href="index.html"')
i = s.index('<a class="mbadge"'); j = s.index("</a>", i) + 4
s = s[:j] + '''</div>
  <a class="script" href="index.html" aria-label="{BRAND} — হোম" tabindex="-1"><span>Nokshighor</span><small>F-Commerce</small></a>
  <div class="nr">''' + s[j:]
R("\n  </div>\n  <nav class=\"mnav\"", "\n  </div></div>\n  <nav class=\"mnav\"")
i = s.index('<a class="fbbtn"'); j = s.index("</a>", i) + 4
s = s[:i] + '<span class="mcall">অর্ডার করতে কল করুন: <a href="tel:+8801XXXXXXXXX" data-tel data-phone>01XXX-XXXXXX</a></span>' + s[j:]
R('<small>ট্র্যাক</small>', '<small>Account</small>')
R('<small>Cart</small>', '<small>Bag</small>')

# ---------------- footer: side widget বাদ, শুধু footer ----------------
i = s.index('FOOT = f\'\'\'<aside class="sidew"'); j = s.index('<footer class="ft">', i)
s = s[:i] + "FOOT = f'''" + s[j:]
R("<p>শাড়ি, পাঞ্জাবি, কুর্তি আর গয়না — Facebook-এ শুরু, এখন নিজের website-এ (demo)। ছবি যেমন, পণ্য তেমন।</p>",
  "<p>তাঁতের শাড়ি, পাঞ্জাবি, দেশি গয়না আর নকশিকাঁথা — Facebook-এ শুরু, এখন নিজের website-এ (demo)। ঐতিহ্যের রং, আধুনিক রুচি।</p>")
R("<li>📍 শপ ১২, ৩য় তলা (demo), নিউ মার্কেট, ঢাকা-১২০৫</li>", "<li>📍 বাড়ি ৭, রোড ৪ (demo), ধানমন্ডি, ঢাকা-১২০৫</li>")

# ---------------- card ----------------
i = s.index("def card(p, lazy=True):"); j = s.index("def phero(", i)
s = s[:i] + r'''def card(p, lazy=True):
    b = f'<span class="badge{" sale" if p["badge"] and p["badge"].startswith("-") else ""}">{p["badge"]}</span>' if p["badge"] else ""
    if p["stock"] == 0: b = '<span class="badge" style="background:#6B6B6B">স্টক শেষ</span>'
    add = f'<button class="add add-full" type="button" data-add="{p["id"]}" aria-label="কার্টে যোগ করুন: {p["n"]}">{ic("cart", 18, 2.2)} কার্টে যোগ করুন</button>' if p["stock"] else '<span class="oos add-full">শীঘ্রই আসছে</span>'
    msg = f'অর্ডার করতে চাই: {p["n"]} (কোড {p["code"]}) — দাম {tk(p["p"])}'
    return f\'\'\'<article class="pc reveal" data-id="{p["id"]}" data-cat="{p["cat"]}" data-price="{p["p"]}" data-pop="{ORDER_POP.index(p["id"])}" data-new="{ORDER_NEW.index(p["id"])}" data-name="{html.escape(p["n"].lower() + " " + p["code"].lower())}">
  {b}<button class="wish" type="button" data-wish="{p["id"]}" aria-pressed="false" aria-label="পছন্দের তালিকায় রাখুন">{ic("heart", 20)}</button>
  <div class="pimg"><a href="product-{p["id"]}.html" tabindex="-1" aria-hidden="true">{ph(p["img"], p["n"], lazy=lazy)}</a></div>
  <div class="pb"><h3><a href="product-{p["id"]}.html">{p["n"]}</a></h3><span class="sku">কোড: {p["code"]}</span>
  <div class="pr"><span class="price">{tk(p["p"])}{f"<s>{tk(p['o'])}</s>" if p["o"] else ""}</span><a class="cmsg2" href="#" data-msg="{msg}" aria-label="বার্তা পাঠান — Messenger-এ অর্ডার: {p["n"]}">{msgr(18)}<span>বার্তা পাঠান</span></a></div>
  {add}</div></article>\'\'\'

''' + s[j:]

# ---------------- home ----------------
i = s.index("HOMEGRID = "); j = s.index("SLIDE_JS = r'''", i)
s = s[:i] + '''ROW5 = [PI[i] for i in ["boishakhi", "pteal", "jamdani", "pwhite", "katan"]]
NEWA = [PI[i] for i in ["silk", "kantha", "terracotta", "psky"]]
SIDES = [("side1", "পহেলা বৈশাখ<br>প্রস্তুতি", "offers.html", "লাল-সাদা শাড়ি পরা নারী, পেছনে বৈশাখী রং"),
         ("side2", "জামদানি<br>উৎসব", "shop.html#cat-saree", "জামদানি শাড়ি পরে হাসছেন একজন নারী")]
BANS = [("ban1", "জামদানি<br>কালেকশন", "shop.html#cat-saree", "b-teal"), ("ban2", "বৈশাখী<br>শাড়ি", "product-boishakhi.html", "b-green"),
        ("ban3", "পাঞ্জাবি<br>কালেকশন", "shop.html#cat-panjabi", "b-teal2"), ("ban4", "গয়না ও<br>উপহার", "shop.html#cat-jewel", "b-brown")]
''' + s[j:]
i = s.index('PAGES["index.html"] = ('); j = s.index("# ---- shop (All Products) ----", i)
s = s[:i] + r'''PAGES["index.html"] = ("তাঁতের শাড়ি, পাঞ্জাবি, গয়না ও নকশিকাঁথা — F-commerce Shop", "নকশিঘর — Facebook-এর দেশি পোশাকের দোকান: বৈশাখী তাঁতের শাড়ি, জামদানি, কাতান, পাঞ্জাবি, দেশি গয়না আর নকশিকাঁথা। Messenger বা website-এ অর্ডার, Cash on Delivery, সারাদেশে ডেলিভারি।", f\'\'\'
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
<section class="sec"><div class="wrap">{head("ক্রেতাদের কথা", "তাঁরা <em>কী বলছেন</em>", "Demo — কাল্পনিক রিভিউ; আসল website-এ page-এর আসল রিভিউ বসবে।")}{QUOTES}</div></section>\'\'\', SLIDE_JS)

''' + s[j:]
s = s.replace("\\'\\'\\'", "'''")
R('''VALS = f\'\'\'<div class="vals">''', '''VALS = f\'\'\'<div class="vals">''')
R('<i>{ic("camera", 24)}</i><b>নিজেদের তোলা ছবি</b><span>ছবি যেমন, পণ্য তেমন</span>', '<i>{ic("gift", 24)}</i><b>কারিগরের হাতে বানানো</b><span>তাঁতি আর কারিগরের কাছ থেকে সরাসরি</span>')

# ---------------- offers / size / about / contact ----------------
i = s.index("COMBOS = ["); j = s.index("OFFER_JS = ", i)
s = s[:i] + '''COMBOS = [("বৈশাখী কাপল কম্বো", ["boishakhi", "pwhite"], 4100, "লাল-সাদা তাঁতের শাড়ি + সাদা বৈশাখী পাঞ্জাবি — দুজনের ম্যাচিং।"),
          ("জামদানি + গয়না", ["jamdani", "choker"], 7690, "অফ-হোয়াইট জামদানি + অক্সিডাইজড চোকার সেট।"),
          ("ঘর সাজানোর কম্বো", ["kantha", "pakha"], 1450, "নকশিকাঁথা কুশন কভার + রঙিন হাতপাখা সেট।")]
''' + s[j:]
s = s.replace("ঈদ অফার ও <em>কম্বো</em>", "বৈশাখী অফার ও <em>কম্বো</em>").replace('phero("অফার",', 'phero("বিশেষ সংগ্রহ",')
s = s.replace('PAGES["offers.html"] = ("অফার ও কম্বো", "নকশিঘরের ঈদ অফার — কম্বো ছাড়, coupon কোড আর ফ্রি ডেলিভারি। অফার শেষ হতে বাকি সময় দেখুন।"',
              'PAGES["offers.html"] = ("বিশেষ সংগ্রহ — বৈশাখী অফার ও কম্বো", "নকশিঘরের বৈশাখী অফার — কম্বো ছাড়, coupon কোড আর ফ্রি ডেলিভারি। পহেলা বৈশাখ আসতে বাকি সময় দেখুন।"')
s = s.replace("সীমিত সময় — অফার শেষ হতে বাকি:", "পহেলা বৈশাখ পর্যন্ত — বাকি সময়:")
s = s.replace('("BOISHAKH200", "৳২,৫০০+ কেনাকাটায় ৳২০০ ছাড়")', '("BOISHAKH200", "বৈশাখে ৳২,৫০০+ কেনাকাটায় ৳২০০ ছাড়")')
i = s.index('  <div class="box reveal"><h2>কুর্তি ও থ্রি-পিস</h2>'); j = s.index("\n", i) + 1
s = s[:i] + s[j:]
s = s.replace("নকশিঘরের পাঞ্জাবি, কুর্তি আর চুড়ির সাইজ চার্ট", "নকশিঘরের পাঞ্জাবি আর চুড়ির সাইজ চার্ট")
s = s.replace("নিজের সবচেয়ে ভালো ফিট পাঞ্জাবি/কুর্তি মেপে", "নিজের সবচেয়ে ভালো ফিট পাঞ্জাবি মেপে")
s = s.replace('ph("about", "ছোট পোশাকের দোকানে courier-এর জন্য পার্সেল প্যাক করছেন মালিক"', 'ph("about", "তাঁতঘরে তাঁতে শাড়ি বুনছেন একজন তাঁতি"')
s = s.replace("<h2 class=\"h2\">একটা phone আর <em>কয়েকটা শাড়ি</em></h2>", "<h2 class=\"h2\">তাঁতির ঘর থেকে <em>আপনার ঘরে</em></h2>")
s = s.replace("২০১৯-এ নিজের কয়েকটা শাড়ির ছবি Facebook-এ দিয়ে শুরু। ক্রেতারা কমেন্টে কোড লিখতেন, আমরা inbox-এ ঠিকানা নিয়ে পাঠাতাম।",
              "২০২০-এ পাবনা আর রূপগঞ্জের কয়েকজন তাঁতির শাড়ি Facebook-এ তুলে শুরু (demo)। ক্রেতারা কমেন্টে কোড লিখতেন, আমরা inbox-এ ঠিকানা নিয়ে পাঠাতাম।")
s = s.replace("এখন তাঁতি আর কারিগরদের কাছ থেকে সরাসরি কিনি — তাই দাম কম, মান ভালো।", "এখন ৪০+ তাঁতি আর কারিগরের কাছ থেকে সরাসরি কিনি — শাড়ি, পাঞ্জাবি, টেরাকোটা আর নকশিকাঁথা।")
s = s.replace("২০১৯ সালে ঘর থেকে শুরু (demo) — আজ ৮ জনের টিম।", "২০২০ সালে শুরু (demo) — আজ ৪০+ তাঁতি আর কারিগর আমাদের সাথে।")
s = s.replace("<b class=\"big\">৮৫k+</b>", "<b class=\"big\">৬২k+</b>").replace("<b class=\"big\">২৪,০০০+</b>", "<b class=\"big\">১৮,০০০+</b>")
s = s.replace("রঙিলার সাথে যোগাযোগ — Messenger, WhatsApp, ফোন বা নিউ মার্কেটের দোকান।", "নকশিঘরের সাথে যোগাযোগ — Messenger, WhatsApp, ফোন বা ধানমন্ডির showroom।")
s = s.replace("নকশিঘরের সাথে যোগাযোগ — Messenger, WhatsApp, ফোন বা নিউ মার্কেটের দোকান।", "নকশিঘরের সাথে যোগাযোগ — Messenger, WhatsApp, ফোন বা ধানমন্ডির showroom।")
s = s.replace("<b>দোকান</b><span>শপ ১২, ৩য় তলা (demo), নিউ মার্কেট, ঢাকা-১২০৫</span>", "<b>Showroom</b><span>বাড়ি ৭, রোড ৪ (demo), ধানমন্ডি, ঢাকা-১২০৫</span>")
s = s.replace("অফার/কম্বোতে কেনা গয়না আর কাঁচের চুড়ি (ভাঙা অবস্থায় পৌঁছালে বদলে দিই), পরা বা ধোয়া পোশাক।", "অফার/কম্বোতে কেনা গয়না আর টেরাকোটা (ভাঙা অবস্থায় পৌঁছালে বদলে দিই), পরা বা ধোয়া পোশাক।")
s = s.replace("<option>সাইজ বদল</option>", "<option>সাইজ বদল</option><option>বৈশাখের আগে ডেলিভারি</option>")

s = s.replace("শাড়ি, পাঞ্জাবি, কুর্তি আর গয়না", "শাড়ি, পাঞ্জাবি, গয়না আর নকশিকাঁথা").replace('("panjabi", "kurti", "jewel")', '("panjabi", "jewel")')
s = s.replace("MAXP = 7000", "MAXP = 8000")
# i18n: নতুন rx
R('[r"^কার্টে যোগ করুন: (.+)$", "Add to cart: $1"],', '[r"^কার্টে যোগ করুন: (.+)$", "Add to cart: $1"], [r"^বার্তা পাঠান — Messenger-এ অর্ডার: (.+)$", "Send a message — order on Messenger: $1"], [r"^Instagram post (\\S+)$", "Instagram post $1"],')

(DST / "src" / "build.py").write_text(s, encoding="utf-8")
import sys; sys.path.insert(0, str(pathlib.Path(__file__).parent))
from search_patch import patch as search_patch, NOKSHI_KW, NOKSHI_CAT
search_patch(DST / "src" / "build.py", NOKSHI_KW, NOKSHI_CAT)

# ---------------- CSS ----------------
css = (SRC / "src" / "style.css").read_text(encoding="utf-8")
css = css.replace("রঙিলা (F-commerce) overrides", "F-commerce base (রঙিলা থেকে)")
css += r'''

/* ================= নকশিঘর overrides (cream + teal + কমলা + বাদামি) ================= */
:root{
  --green:#1F6E6E; --green2:#257D7D; --on-green:#fff;
  --clay:#E2622B; --clay-text:#A8431A; --clay-soft:#FBE6DA;
  --cream:#FAF5EC; --cream2:#F1E7D6; --paper:#FFFFFF;
  --ink:#2A211B; --muted:#5F554B; --line:#E8DDCB; --brown:#5A3A26; --gold:#EDBE52;
}
body{background:var(--cream)}
header{background:var(--cream);border-bottom:1px solid var(--line)}
header .nav{display:grid;grid-template-columns:1fr auto 1fr;align-items:center;gap:18px}
.nl{display:flex;align-items:center;gap:12px}
.nl .mbadge{margin-right:0}
.script{display:flex;flex-direction:column;align-items:center;text-decoration:none;line-height:1}
.script span{font-family:'Cormorant Garamond',Georgia,serif;font-style:italic;font-weight:700;font-size:38px;color:var(--brown);letter-spacing:.01em}
.script small{font-size:10.5px;font-weight:800;letter-spacing:.14em;color:var(--green);margin-top:2px}
.nr{display:flex;align-items:center;justify-content:flex-end;gap:10px;min-width:0}
header .nr .search{max-width:300px;flex:1 1 auto;margin-left:0}
header .search input{background:#fff;border-radius:999px 0 0 999px}
header .search button{border-radius:0 999px 999px 0}
.logo .mk{border-radius:12px;background:linear-gradient(135deg,var(--green),var(--clay))}
.logo .lt b{color:var(--clay-text)}
.menubar{background:transparent;border-top:1px solid var(--line)}
.menubar .mb{min-height:50px}
.menu a{color:var(--ink);font-weight:600;padding:12px 12px;font-size:16px}
.menu a:hover{color:var(--clay-text);background:transparent}
.menu a[aria-current="page"]{color:var(--green);background:transparent;box-shadow:inset 0 -3px 0 var(--clay)}
.mcall{font-size:14.5px;color:var(--muted);white-space:nowrap}.mcall a{color:var(--green);font-weight:800;text-decoration:none}
.btn{border-radius:8px}
.btn-gold{background:var(--gold);color:#2A1A0E}.btn-gold:hover{color:#2A1A0E;filter:brightness(1.05)}
/* hero */
.hx2{padding:18px 0 8px}
.hgrid2{display:grid;grid-template-columns:minmax(0,3.1fr) minmax(0,1fr);gap:14px}
.hero2{position:relative;border-radius:14px;overflow:hidden;min-height:400px;background:var(--brown)}
.hero2 .ph{position:absolute;inset:0;background:#4A2F1F}.hero2 .ph img{object-position:65% 40%}
.hero2::after{content:"";position:absolute;inset:0;z-index:1;background:linear-gradient(90deg,rgba(52,32,20,.9) 0%,rgba(52,32,20,.62) 40%,rgba(52,32,20,0) 70%)}
.htx{position:absolute;z-index:2;left:40px;top:50%;transform:translateY(-50%);max-width:48%;color:#fff}
.htx h1{margin:0;font-size:clamp(28px,3.3vw,44px);line-height:1.25;font-weight:800;color:#fff}
.htx h1 em{font-style:normal;color:#FFE1A8}
.htx p{margin:10px 0 18px;color:#F4E8DA}
.hstack{display:grid;grid-template-rows:1fr 1fr;gap:14px}
.stile,.ban{position:relative;display:block;border-radius:14px;overflow:hidden;text-decoration:none;color:#fff;background:var(--brown)}
.stile .ph,.ban .ph{position:absolute;top:0;right:0;bottom:0;width:58%;background:transparent}
.stile .ph img,.ban .ph img{object-position:50% 25%}
.stile::after,.ban::after{content:"";position:absolute;inset:0;z-index:1;background:linear-gradient(90deg,var(--bg,#5A3A26) 38%,rgba(0,0,0,0) 70%)}
.stile{--bg:#5A3A26;min-height:150px}
.stile span,.ban span{position:absolute;z-index:2;left:18px;top:50%;transform:translateY(-50%);font-weight:800;font-size:clamp(19px,1.6vw,24px);line-height:1.25}
.bans{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:14px;margin-top:14px}
.ban{min-height:150px}
.b-teal{--bg:#1F6B6B;background:#1F6B6B}.b-green{--bg:#2C6E3A;background:#2C6E3A}.b-teal2{--bg:#1D5F66;background:#1D5F66}.b-brown{--bg:#6A4228;background:#6A4228}
.stile:hover .ph img,.ban:hover .ph img{transform:scale(1.05)}.stile .ph img,.ban .ph img{transition:transform .4s}
/* product row + follow */
.prow{display:grid;grid-template-columns:minmax(0,1fr) 260px;gap:18px;align-items:start}
.grid5{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:14px;margin-top:16px}
.pc{border-radius:10px;background:#fff}
.pc .ph{aspect-ratio:4/5}
.pc .pb{padding:10px 12px 12px}
.pc h3{font-size:15.5px;line-height:1.35}
.pr{display:flex;align-items:center;justify-content:space-between;gap:6px;flex-wrap:wrap}
.cmsg2{position:relative;z-index:2;display:inline-flex;align-items:center;gap:5px;background:var(--msg);color:#fff;text-decoration:none;border-radius:999px;padding:4px 10px 4px 6px;font-size:12.5px;font-weight:700;white-space:nowrap}
.cmsg2 svg path:first-child{fill:#fff}.cmsg2 svg path:last-child{fill:var(--msg)}
.add.add-full,.oos.add-full{width:100%;height:auto;min-height:42px;border-radius:8px;margin-top:10px;gap:8px;font-weight:700;font-size:15px;display:flex;align-items:center;justify-content:center}
.add.add-full{background:var(--green);color:#fff}.add.add-full:hover{transform:none;filter:brightness(1.1)}
.oos.add-full{background:#F3EEE6;color:var(--bad)}
.follow{background:#fff;border:1px solid var(--line);border-radius:12px;padding:16px;text-align:center;margin-top:52px;position:sticky;top:20px}
.follow h2{margin:0 0 12px;font-size:22px;font-weight:600;color:var(--ink);font-family:var(--font)}
.ig{display:grid;grid-template-columns:1fr 1fr;gap:6px}.ig a{display:block;border-radius:6px;overflow:hidden}.ig .ph{aspect-ratio:1}
.follow .social{justify-content:center;margin:12px 0}
.follow .social a{color:#fff}.follow .s-fb{background:#1877F2}.follow .s-ig{background:linear-gradient(45deg,#F58529,#DD2A7B,#8134AF)}.follow .s-yt{background:#E52D27}.follow .s-wa{background:#128C3E}
.btn-ig{width:100%;background:#2F6FD6;color:#fff;min-height:44px;font-size:15px}.btn-ig:hover{color:#fff;filter:brightness(1.08)}
.obanner{background:linear-gradient(110deg,var(--brown),#7A4B2C)}
.obanner h2 em,.obanner .eyebrow{color:#FFE1A8}
.cdw .cd span{background:var(--brown)}
.ctile .ph{aspect-ratio:1/0.9}
.vl i{background:#F6E9DA;color:var(--clay-text)}
.szt th{background:#F6E9DA;color:var(--brown)}
footer.ft{background:#fff}
.fab{bottom:22px}
@media (max-width:1200px){.grid5{grid-template-columns:repeat(4,minmax(0,1fr))}.grid5 .pc:nth-child(5){display:none}}
@media (max-width:1100px){
  header .nav{grid-template-columns:auto 1fr auto}
  .script span{font-size:30px}
  header .nr .search{display:none}
  .prow{grid-template-columns:minmax(0,1fr)}
  .follow{margin-top:0;position:static;display:grid;grid-template-columns:1fr 1fr;gap:16px;text-align:left;align-items:center}
  .follow h2{grid-column:1/-1;margin:0}
  .follow .ig{grid-row:2/4}.follow .social{justify-content:flex-start;margin:0}
  .grid5{grid-template-columns:repeat(3,minmax(0,1fr))}.grid5 .pc:nth-child(5){display:flex}
  .bans{grid-template-columns:repeat(2,minmax(0,1fr))}
}
@media (max-width:960px){
  header .nav{grid-template-columns:1fr auto;}
  .script{display:none}
  .hgrid2{grid-template-columns:minmax(0,1fr)}
  .hstack{grid-template-columns:1fr 1fr;grid-template-rows:none}
}
@media (max-width:640px){
  .hero2{min-height:360px}
  .hero2::after{background:linear-gradient(0deg,rgba(52,32,20,.94) 0%,rgba(52,32,20,.6) 55%,rgba(52,32,20,.05) 100%)}
  .htx{left:18px;right:18px;max-width:none;top:auto;bottom:22px;transform:none}
  .hstack,.bans{grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:10px}
  .stile,.ban{min-height:120px}.stile span,.ban span{left:12px;font-size:16.5px}
  .grid5{grid-template-columns:repeat(2,minmax(0,1fr));gap:10px}
  .grid5 .pc:nth-child(5){display:none}
  .follow{grid-template-columns:minmax(0,1fr)}.follow .ig{grid-row:auto}.follow .social{justify-content:center}
  .follow h2{text-align:center}
  .pr{flex-direction:column;align-items:flex-start}
  .add.add-full,.oos.add-full{font-size:13.5px;min-height:40px}
}
@media (max-width:380px){.hstack,.bans{grid-template-columns:minmax(0,1fr)}}
.stile .ph img{object-position:88% 30%}.ban .ph img{object-position:60% 30%}
.stile::after,.ban::after{background:linear-gradient(90deg,var(--bg,#5A3A26) 34%,rgba(0,0,0,0) 62%)}
.logo .lt small{white-space:nowrap}.nl{min-width:0}
@media (max-width:480px){.nl .mbadge{display:none}.logo .lt b{font-size:20px}}
'''
(DST / "src" / "style.css").write_text(css, encoding="utf-8")
print("ok", len(s))

# ---------------- admin.config.js ----------------
import json
a = (SRC / "admin.config.js").read_text(encoding="utf-8")
a = a.replace("রঙিলা", "নকশিঘর").replace("rongila", "nokshighor").replace('prefix: "RG"', 'prefix: "NG"')
a = a.replace('colors: { line: "#0C6F73", p: "#0C6F73", p2: "#0E7C80", a: "#E8632A", onA: "#FFFFFF" }', 'colors: { line: "#1F6E6E", p: "#1F6E6E", p2: "#257D7D", a: "#E2622B", onA: "#FFFFFF" }')
a = a.replace("পাঞ্জাবি-কুর্তির স্টক সাইজ ধরে।", "পাঞ্জাবি আর চুড়ির স্টক সাইজ ধরে। বৈশাখের আগে (মার্চ–এপ্রিল) সবচেয়ে বেশি বিক্রি।")
a = a.replace('cats: [["saree", "শাড়ি"], ["panjabi", "পাঞ্জাবি"], ["kurti", "কুর্তি ও থ্রি-পিস"], ["jewel", "গয়না"]]', 'cats: [["saree", "শাড়ি"], ["panjabi", "পাঞ্জাবি"], ["jewel", "গয়না"], ["life", "জীবনধারা"]]')
a = a.replace('newHint: "যেমন নতুন ঈদ কুর্তি"', 'newHint: "যেমন নতুন বৈশাখী শাড়ি"')
a = a.replace('suppliers: ["তাঁতি — শেখের চর, নরসিংদী (demo)", "টাঙ্গাইল তাঁত (demo)", "ইসলামপুর পাইকারি (demo)", "নিউ মার্কেট গয়নার দোকান (demo)"]',
              'suppliers: ["তাঁতি — পাবনা (demo)", "জামদানি তাঁতি — রূপগঞ্জ (demo)", "কাতান — মিরপুর বেনারসি পল্লী (demo)", "টেরাকোটা কারিগর — বগুড়া (demo)", "কাঁথা কারিগর — যশোর (demo)"]')
a = a.replace('"চুড়ি ভাঙা"', '"টেরাকোটা ভাঙা"')
a = a.replace('["গয়নার বাক্স", 70, 30, "পিস", 25, "packaging"]', '["গয়নার বাক্স", 70, 30, "পিস", 25, "packaging"], ["কাগজের shopping bag (বৈশাখী)", 150, 60, "পিস", 12, "packaging"]')
items = [
 {"id": "boishakhi", "code": "NG-101", "name": "লাল-সাদা বৈশাখী তাঁতের শাড়ি", "cat": "saree", "price": 2450, "cost": 1300, "min": 10, "unit": "পিস", "start": 40},
 {"id": "jamdani", "code": "NG-102", "name": "অফ-হোয়াইট ঢাকাই জামদানি", "cat": "saree", "price": 7200, "cost": 4100, "min": 3, "unit": "পিস", "start": 8},
 {"id": "katan", "code": "NG-103", "name": "মেরুন কাতান শাড়ি", "cat": "saree", "price": 5400, "cost": 3000, "min": 4, "unit": "পিস", "start": 10},
 {"id": "silk", "code": "NG-104", "name": "হলুদ রাজশাহী সিল্ক শাড়ি", "cat": "saree", "price": 4900, "cost": 2700, "min": 4, "unit": "পিস", "start": 12},
 {"id": "psky", "code": "NG-201", "name": "আকাশি সুতি পাঞ্জাবি", "cat": "panjabi", "price": 1490, "cost": 720, "min": 10, "unit": "পিস", "vars": [["M", 7], ["L", 10], ["XL", 9], ["XXL", 5]]},
 {"id": "pteal", "code": "NG-202", "name": "টিল এমব্রয়ডারি পাঞ্জাবি", "cat": "panjabi", "price": 2790, "cost": 1390, "min": 8, "unit": "পিস", "vars": [["M", 4], ["L", 6], ["XL", 6], ["XXL", 3]]},
 {"id": "pwhite", "code": "NG-203", "name": "সাদা বৈশাখী পাঞ্জাবি — লাল সুতার কাজ", "cat": "panjabi", "price": 1990, "cost": 960, "min": 10, "unit": "পিস", "vars": [["M", 6], ["L", 9], ["XL", 8], ["XXL", 4]]},
 {"id": "choker", "code": "NG-301", "name": "অক্সিডাইজড চোকার সেট", "cat": "jewel", "price": 890, "cost": 340, "min": 10, "unit": "সেট", "start": 45},
 {"id": "terracotta", "code": "NG-302", "name": "টেরাকোটা গয়না সেট", "cat": "jewel", "price": 650, "cost": 230, "min": 8, "unit": "সেট", "start": 30},
 {"id": "churi", "code": "NG-303", "name": "লাল-সাদা চুড়ি সেট (১২টা)", "cat": "jewel", "price": 380, "cost": 150, "min": 10, "unit": "সেট", "vars": [["২.৪", 0], ["২.৬", 0], ["২.৮", 0]]},
 {"id": "kantha", "code": "NG-401", "name": "নকশিকাঁথা কুশন কভার (২টা)", "cat": "life", "price": 1150, "cost": 560, "min": 5, "unit": "সেট", "start": 20},
 {"id": "pakha", "code": "NG-402", "name": "রঙিন হাতপাখা সেট (৩টা)", "cat": "life", "price": 450, "cost": 160, "min": 10, "unit": "সেট", "start": 35}]
i = a.index("    items: ["); j = a.index("    ] },", i)
a = a[:i] + "    items: [\n" + ",\n".join("      " + json.dumps(x, ensure_ascii=False) for x in items) + "\n" + a[j:]
seedmv = [{"ago": 15000, "name": "লাল-সাদা বৈশাখী তাঁতের শাড়ি", "type": "buy", "q": 25, "sup": "তাঁতি — পাবনা (demo)", "cost": 32500, "note": "বৈশাখের চালান"},
          {"ago": 12000, "name": "টিল এমব্রয়ডারি পাঞ্জাবি", "v": "L", "type": "buy", "q": 6, "sup": "কাতান — মিরপুর বেনারসি পল্লী (demo)", "cost": 8340},
          {"ago": 8000, "name": "টেরাকোটা গয়না সেট", "type": "dmg", "q": -2, "note": "টেরাকোটা ভাঙা"},
          {"ago": 5200, "name": "আকাশি সুতি পাঞ্জাবি", "v": "M", "type": "ret", "q": 1, "note": "সাইজ মেলেনি · NG-30412"},
          {"ago": 2600, "name": "সাদা বৈশাখী পাঞ্জাবি — লাল সুতার কাজ", "v": "XL", "type": "xch", "q": 1, "note": "ফেরত এল"},
          {"ago": 2600, "name": "সাদা বৈশাখী পাঞ্জাবি — লাল সুতার কাজ", "v": "L", "type": "xch", "q": -1, "note": "বদলে দেওয়া হলো"}]
a = re.sub(r"seedMv: \[.*?\],\n", "seedMv: " + json.dumps(seedmv, ensure_ascii=False) + ",\n", a, count=1, flags=re.S)
P = {x["id"]: x for x in items}
def o(ago, st, src, name, ph, area, addr, lines, ship, adv, pay, **kw):
    arr = [[P[i]["name"], q] + ([v] if v else []) for i, q, v in lines]
    sub = sum(P[i]["price"] * q for i, q, v in lines)
    items_s = ", ".join(f'{P[i]["name"]}{f" ({v})" if v else ""} ×{str(q).translate(str.maketrans("0123456789", "০১২৩৪৫৬৭৮৯"))}' for i, q, v in lines)
    d = {"ago": ago, "status": st, "source": src, "name": name, "phone": ph, "area": area, "address": addr, "items": items_s, "itemsArr": arr, "sub": sub, "disc": 0, "ship": ship, "total": sub + ship, "adv": adv, "pay": pay, "coupon": "—"}
    d.update(kw); return d
ADV = "অগ্রিম ডেলিভারি চার্জ + COD"
seeds = [o(12, "new", "Facebook Live", "সাবরিনা আক্তার", "01714000001", "ঢাকার বাইরে", "সদর রোড, বরিশাল", [("boishakhi", 1, None)], 130, 130, ADV, trx="BK8X2Q91"),
         o(55, "new", "Website", "শাহেদ চৌধুরী", "01714000002", "ঢাকার বাইরে", "আগ্রাবাদ, চট্টগ্রাম", [("boishakhi", 1, None), ("pwhite", 1, "L")], 0, 130, ADV, trx="NG7K1P20"),
         o(210, "confirmed", "Messenger", "নুসরাত জাহান", "01714000003", "ঢাকার বাইরে", "সাহেব বাজার, রাজশাহী", [("jamdani", 1, None)], 0, 130, ADV, trx="BK55T2K0"),
         o(700, "shipped", "WhatsApp", "ইমরান হোসেন", "01714000004", "ঢাকার ভেতরে", "সেক্টর ৭, উত্তরা", [("kantha", 1, None), ("pakha", 1, None)], 70, 0, "Cash on Delivery", courier="Pathao", cn="PT-55871"),
         o(1600, "done", "Website", "শাহেদ চৌধুরী", "01714000002", "ঢাকার বাইরে", "আগ্রাবাদ, চট্টগ্রাম", [("pteal", 1, "XL")], 130, 130, ADV, courier="Steadfast", cn="SF-2611520"),
         o(3200, "rto", "Facebook কমেন্ট", "জুবায়ের আলম", "01714000006", "ঢাকার বাইরে", "কোতোয়ালি, কুমিল্লা", [("katan", 1, None)], 130, 0, "Cash on Delivery", courier="Steadfast", cn="SF-2609114"),
         o(5600, "cancel", "Messenger", "জুবায়ের আলম", "01714000006", "ঢাকার বাইরে", "কোতোয়ালি, কুমিল্লা", [("psky", 1, "L")], 130, 0, "Cash on Delivery"),
         o(7400, "done", "Facebook Live", "নাসরিন সুলতানা", "01714000008", "ঢাকার ভেতরে", "ধানমন্ডি ১৫", [("choker", 1, None), ("terracotta", 2, None)], 70, 0, "bKash", courier="নিজে দিয়ে আসা")]
a = re.sub(r'seed: \[\{"ago": 12, "status": "new", "source": "Facebook Live".*?\] \},', "seed: " + json.dumps(seeds, ensure_ascii=False) + " },", a, count=1, flags=re.S)
a = a.replace("আমার দোকানের জন্য ২০টা ব্লক প্রিন্ট কুর্তি নিতে চাই — পাইকারি দাম কত?", "আমার boutique-এর জন্য ২০টা বৈশাখী শাড়ি নিতে চাই — পাইকারি দাম কত?")
a = a.replace("season: [1.0, 1.05, 1.6, 1.25, 0.95, 1.4, 0.8, 0.8, 0.9, 1.05, 1.1, 1.2]", "season: [1.0, 1.15, 1.55, 1.8, 0.95, 1.2, 0.8, 0.8, 0.9, 1.05, 1.1, 1.25]")
a = a.replace("// ঈদের মাসে বিক্রি অনেক বেশি; বর্ষায় কম", "// মার্চ–এপ্রিল (বৈশাখ) সবচেয়ে বেশি, ঈদে আবার বাড়ে; বর্ষায় কম")
a = a.replace('"মাল কেনা (তাঁতি/পাইকারি)"', '"মাল কেনা (তাঁতি/কারিগর)"').replace('"ঈদ campaign photoshoot"', '"বৈশাখ campaign photoshoot"').replace("নিউ মার্কেটের দোকান + গুদাম ভাড়া", "ধানমন্ডির showroom + গুদাম ভাড়া")
a = a.replace('<path d="M7 20V5h6a4 4 0 0 1 0 8H7"/><path d="M12 13l5 7"/>', '<path d="M12 4c2 3 2 7 0 10-2-3-2-7 0-10z"/><path d="M4 10c3.6.2 6.6 1.8 8 5-1.6 2.6-5 2.8-8 1.6"/><path d="M20 10c-3.6.2-6.6 1.8-8 5 1.6 2.6 5 2.8 8 1.6"/><path d="M7 20h10"/>')
(DST / "admin.config.js").write_text(a, encoding="utf-8")

t = (SRC / "themekit.config.js").read_text(encoding="utf-8")
t = t.replace("রঙিলা। brand = teal (topbar, বোতাম, heading), accent = কমলা (menu bar, CTA, search)", "নকশিঘর। brand = teal (বোতাম, heading), accent = কমলা (search, CTA)")
t = t.replace("rongila-fcommerce", "nokshighor-fcommerce").replace("রঙিলা", "নকশিঘর").replace('sw: ["#0C6F73", "#E8632A"]', 'sw: ["#1F6E6E", "#E2622B"]')
t = t.replace('U.readable(U.shade(accent, 38, 60), "#FFFFFF", 4.8)', 'U.readable(U.shade(accent, 38, 60), "#FAF5EC", 4.9)')
(DST / "themekit.config.js").write_text(t, encoding="utf-8")
print("admin ok")
