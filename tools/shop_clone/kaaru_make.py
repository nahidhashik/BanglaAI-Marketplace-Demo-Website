import pathlib, re
src = pathlib.Path('demos/mrinmoy-crockery/src/build.py').read_text(encoding='utf-8')
s = src
def R(old, new, cnt=1):
    global s
    c = s.count(old); assert c == cnt, (c, old[:80]); s = s.replace(old, new)
def cut(a, b, new):
    global s
    i = s.index(a); j = s.index(b, i); s = s[:i] + new + s[j:]
exec(open('tools/shop_clone/kaaru_data.py', encoding='utf-8').read())
# header
R('"""Mrinmoy — crockery e-commerce demo (multi-page). Reference: cream + deep green "All Products" crockery shop.\nব্যবহার (repo root থেকে):  python3 demos/mrinmoy-crockery/src/build.py',
  '"""Kaaru — হাতে বানানো চামড়ার ব্যাগ, e-commerce demo (multi-page). Reference: সাদা/ivory luxury handbag shop (বড় watermark, কালো বোতাম)।\nব্যবহার (repo root থেকে):  python3 demos/kaaru-leather/src/build.py')
R('BRAND = "Mrinmoy"', 'BRAND = "Kaaru"')
MARK_NEW = '<path d="M5 9h14l-1.2 10.2a1.5 1.5 0 0 1-1.5 1.3H7.7a1.5 1.5 0 0 1-1.5-1.3z"/><path d="M8.5 9V7.5a3.5 3.5 0 0 1 7 0V9"/><path d="M9.5 13.5c1.6 1 3.4 1 5 0"/>'
s = re.sub(r"(MARK = '<svg[^>]*>).*?(</svg>')", lambda m: m.group(1) + MARK_NEW + m.group(2), s, count=1)
cut('# ---------------- data ----------------', '# ---------------- layout ----------------', DATA + '\n')
R('NAV = [("index.html", "হোম"), ("shop.html", "সব পণ্য"), ("gifts.html", "Gift সেট"), ("about.html", "আমাদের গল্প"), ("track.html", "অর্ডার ট্র্যাক"), ("contact.html", "যোগাযোগ")]',
  'NAV = [("index.html", "হোম"), ("shop.html", "সব পণ্য"), ("gifts.html", "উপহার"), ("about.html", "Atelier"), ("care.html", "যত্নের নিয়ম"), ("contact.html", "যোগাযোগ")]')
R('৳৩,০০০-এর বেশি কেনাকাটায় <b>ডেলিভারি ফ্রি</b>', '৳৫,০০০-এর বেশি কেনাকাটায় <b>ডেলিভারি ফ্রি</b>')
R('<small>HANDMADE CROCKERY</small>', '<small>LEATHER ATELIER</small>', 2)
R('placeholder="মগ, প্লেট, চা সেট…"', 'placeholder="Tote, ওয়ালেট, বেল্ট…"')
R('<a href="cart.html">Cart</a></nav>', '<a href="track.html">অর্ডার ট্র্যাক</a><a href="cart.html">Cart</a></nav>')
R('<p>মাসে ২টা ইমেইল — নতুন পণ্য, অফার আর টেবিল সাজানোর আইডিয়া।</p>', '<p>মাসে ২টা ইমেইল — নতুন collection, অফার আর চামড়ার যত্নের টিপস।</p>')
R('দেশি কারিগরের হাতে বানানো মাটি, কাঠ আর ceramic-এর তৈজসপত্র — আপনার টেবিলের জন্য।', 'ঢাকার কারিগরের হাতে সেলাই করা full-grain চামড়ার ব্যাগ, ওয়ালেট আর বেল্ট — বছরের পর বছর ব্যবহারের জন্য।')
R('📍 বাড়ি ২১, রোড ১১ (demo), বনানী, ঢাকা-১২১৩', '📍 বাড়ি ৮, রোড ২৭ (demo), গুলশান-১, ঢাকা-১২১২')
R('<li><a href="gifts.html">Gift সেট</a></li></ul></div>', '<li><a href="gifts.html">উপহার</a></li></ul></div>')
R('<li><a href="faq.html">প্রশ্নোত্তর</a></li><li><a href="cart.html">Cart</a></li>', '<li><a href="faq.html">প্রশ্নোত্তর</a></li><li><a href="care.html">চামড়ার যত্নের নিয়ম</a></li>')
R('<div><h3>Mrinmoy</h3><ul><li><a href="about.html">আমাদের গল্প</a></li>', '<div><h3>Kaaru</h3><ul><li><a href="about.html">Atelier — আমাদের গল্প</a></li>')
# JS keys and texts
s = s.replace('mrinmoy-', 'kaaru-')
R('waText: "আসসালামু আলাইকুম, আমি Mrinmoy থেকে অর্ডার করতে চাই।"', 'waText: "আসসালামু আলাইকুম, আমি Kaaru থেকে অর্ডার করতে চাই।"')
R('const FREE = 3000;', 'const FREE = 5000;')
s = s.replace('"MR-" + String(Date.now())', '"KR-" + String(Date.now())').replace('MR-DEMO', 'KR-DEMO').replace('যেমন MR-12345', 'যেমন KR-12345')
R('items: "২৪ পিস ডিনার সেট ×১", total: 7990', 'items: "Everyday চামড়ার Tote (Cognac) ×১", total: 8950')
R('["packed", "প্যাক হয়েছে", "৩ স্তরের নিরাপদ packaging"]', '["packed", "প্যাক হয়েছে", "dust bag আর উপহারের বাক্সে"]')
R('MATI15: { t: "p", v: 15, min: 0, l: "প্রথম অর্ডারে ১৫% ছাড়" }, GIFT200: { t: "f", v: 200, min: 2000, l: "৳২,০০০+ কেনাকাটায় ৳২০০ ছাড়" }',
  'KAARU10: { t: "p", v: 10, min: 0, l: "প্রথম অর্ডারে ১০% ছাড়" }, GIFT500: { t: "f", v: 500, min: 5000, l: "৳৫,০০০+ কেনাকাটায় ৳৫০০ ছাড়" }')
R('"এই code কাজ করছে না। চেষ্টা করুন: MATI15"', '"এই code কাজ করছে না। চেষ্টা করুন: KAARU10"')
# VALS
cut('VALS = f\'\'\'<div class="vals">', 'QUOTES = ', '''VALS = f\'\'\'<div class="vals">
  <div class="vl reveal"><i>{ic("hand", 24)}</i><b>হাতে সেলাই</b><span>একজন কারিগর, একটা ব্যাগ — শুরু থেকে শেষ</span></div>
  <div class="vl reveal"><i>{ic("shield", 24)}</i><b>১ বছরের warranty</b><span>সেলাই আর hardware-এ (demo)</span></div>
  <div class="vl reveal"><i>{ic("truck", 24)}</i><b>সারাদেশে ডেলিভারি</b><span>ঢাকায় ১–২ দিন, বাইরে ২–৪ দিন</span></div>
  <div class="vl reveal"><i>{ic("return", 24)}</i><b>৭ দিনে ফেরত</b><span>ব্যবহার না করা পণ্য সহজে ফেরত</span></div></div>\'\'\'
''')
# page head
R('<meta name="theme-color" content="#1F3B2D">', '<meta name="theme-color" content="#1B1917">')
R('family=Fraunces:ital,opsz,wght@0,9..144,500;0,9..144,600;1,9..144,500;1,9..144,600&family=Hind+Siliguri', 'family=Cormorant+Garamond:ital,wght@0,500;0,600;1,500;1,600&family=Hind+Siliguri')
# HOME
HOME = r'''PAGES = {}
SIG = [PI[i] for i in ["tote", "cross", "laptop", "shoulder"]]
# ---- home ----
PAGES["index.html"] = ("হাতে বানানো চামড়ার ব্যাগ — Leather Shop", "Kaaru — ঢাকার কারিগরের হাতে সেলাই করা full-grain চামড়ার tote, কাঁধের ব্যাগ, ওয়ালেট আর বেল্ট। সারাদেশে ডেলিভারি, Cash on Delivery।", f\'\'\'
<section class="hero"><div class="wrap"><span class="wm" aria-hidden="true">KAARU</span>
  <div><span class="eyebrow">হাতে সেলাই · Full-grain চামড়া</span>
    <h1>প্রতিদিনের <em>বিলাসিতা</em></h1>
    <p class="lead">একটা ভালো ব্যাগ বছরের পর বছর সঙ্গী হয়। ঢাকার atelier-এ একজন কারিগরের হাতে শুরু থেকে শেষ পর্যন্ত সেলাই করা — দিনের পর দিন আরও সুন্দর হয়।</p>
    <div class="row"><a class="btn btn-green" href="shop.html">এখনই কিনুন →</a><a class="btn btn-line" href="about.html">Atelier দেখুন</a></div>
    <div class="perks"><span><i>{ic("truck", 18)}</i>৳৫,০০০+ ফ্রি ডেলিভারি</span><span><i>{ic("shield", 18)}</i>১ বছরের warranty</span><span><i>{ic("hand", 18)}</i>হাতে সেলাই</span></div></div>
  <div class="hv">{ph("hero", "Cream লিনেন পোশাকে একজন নারী হাতে cognac রঙের চামড়ার tote ধরে আছেন", 1400, 1540, lazy=False)}
    <div class="side-ic">{"".join(f'<a href="product-{i}.html" aria-label="{PI[i]["n"]}">{ph(i, "", 120, 120)}</a>' for i in ["tote", "cross", "clutch"])}</div>
    <div class="stamp"><b>-১০%</b><span>প্রথম অর্ডারে</span></div></div>
</div></section>
<section class="sec"><div class="wrap">
  {head("Category", "ধরন অনুযায়ী <em>খুঁজুন</em>")}
  <div class="cats">{"".join(f'<a class="cat reveal" href="shop.html#cat-{c}">{ph(img, "", 600, 600)}<span>{n}<small>{bn(sum(1 for p in PRODUCTS if p["cat"] == c))}টা পণ্য</small></span></a>' for c, n, img in CATS)}</div>
</div></section>
<section class="sec white"><div class="wrap dl-band">
  <div class="reveal">{ph("life1", "রোদেলা রাস্তায় হাঁটার সময় হাতে বাদামি চামড়ার tote", 1400, 1050)}</div>
  <div class="reveal"><span class="eyebrow">টেকসই নকশা</span><h2 class="h2">ট্রেন্ড পেরিয়েও <em>টিকে থাকে</em></h2>
    <p style="color:var(--muted)">মৌসুমি fashion নয় — সাধারণ, পরিষ্কার নকশা যা দশ বছর পরেও পুরনো লাগবে না। চামড়া সময়ের সাথে গাঢ় হয়, আরও সুন্দর হয়।</p>
    <div class="dl-list">{"".join(f'<a class="dl-item" href="product-{i}.html">{ph(i, "", 120, 120)}<span><b>{PI[i]["n"]}</b><small>{CN[PI[i]["cat"]]}</small></span><span class="pr">{tk(PI[i]["p"])}</span></a>' for i in ["bucket", "backpack", "wallet"])}</div></div>
</div></section>
<section class="sec"><div class="wrap">
  {head("Signature", "আমাদের <em>সিগনেচার</em> ব্যাগ", center=False, right='<a class="btn btn-line btn-sm reveal" href="shop.html">সব পণ্য →</a>')}
  <div class="grid">{"".join(card(p) for p in SIG)}</div>
</div></section>
<section class="sec white"><div class="wrap">
  {head("Atelier", "বহন করার জন্যই <em>বানানো</em>")}
  <div class="mosaic">
    <div class="big reveal">{ph("atelier", "কর্মশালায় সুই আর মোমের সুতা দিয়ে চামড়া সেলাই করছেন কারিগর", 1400, 1050)}</div>
    <div class="card-tx reveal"><span class="eyebrow" style="color:#E6C3A2">প্রতিটা ব্যাগে</span><h3>৬০০+ হাতের সেলাই</h3><p>Machine নয় — saddle stitch, তাই এক সুতা ছিঁড়লেও সেলাই খোলে না।</p><a class="btn btn-light btn-sm" href="about.html" style="align-self:flex-start">কীভাবে বানাই →</a></div>
    <div class="reveal">{ph("flat", "লিনেনের উপর চামড়ার ওয়ালেট, কার্ড হোল্ডার, বেল্ট আর চাবি", 1000, 1000)}</div>
    <div class="reveal">{ph("shelf", "সাদা তাকে সাজানো বিভিন্ন রঙের চামড়ার ব্যাগ", 1000, 1000)}</div>
    <div class="reveal">{ph("sofa", "বেইজ সোফায় বসে আছেন একজন নারী, পাশে কালো চামড়ার কাঁধের ব্যাগ", 1000, 1000)}</div>
  </div>
</div></section>
<section class="sec"><div class="wrap"><div class="promo reveal">{ph("gift", "টিস্যু পেপার আর শুকনো ফুলসহ kraft উপহারের বাক্সে চামড়ার ব্যাগ", 1200, 900)}
  <div class="tx"><span class="eyebrow">প্রথম অর্ডারের অফার</span><h2>প্রথম কেনাকাটায় ১০% ছাড়</h2><p>Checkout-এ এই code লিখুন — যেকোনো ব্যাগ, ওয়ালেট বা বেল্টে প্রযোজ্য।</p><span class="code">KAARU10</span><a class="btn btn-light" href="shop.html" style="align-self:flex-start">এখনই কিনুন</a></div></div></div></section>
<section class="sec white"><div class="wrap">
  {head("নতুন এসেছে", "নতুন <em>collection</em>", center=False, right='<a class="btn btn-line btn-sm reveal" href="shop.html">সব দেখুন →</a>')}
  <div class="grid">{"".join(card(PI[i]) for i in ["bucket", "duffel", "clutch", "card"])}</div>
</div></section>
<section class="sec"><div class="wrap">{head("কেন Kaaru", "যে কারণে <em>ক্রেতারা ফিরে আসেন</em>")}{VALS}</div></section>
<section class="sec white"><div class="wrap">{head("ক্রেতাদের কথা", "তাঁরা <em>কী বলছেন</em>", "Demo — কাল্পনিক রিভিউ; আসল website-এ ক্রেতাদের আসল রিভিউ বসবে।")}{QUOTES}</div></section>\'\'\')

'''
cut('PAGES = {}', '# ---- shop (All Products) ----', HOME)
# shop
R('PAGES["shop.html"] = ("সব পণ্য", "Mrinmoy-এর সব পণ্য — মগ, প্লেট, ডিনার সেট, বাটি, গ্লাস, মাটির জিনিস। category, দাম আর জনপ্রিয়তা অনুযায়ী খুঁজুন।"',
  'PAGES["shop.html"] = ("সব পণ্য", "Kaaru-এর সব পণ্য — tote, কাঁধের ব্যাগ, crossbody, clutch, backpack, ওয়ালেট আর বেল্ট। ধরন, দাম আর জনপ্রিয়তা অনুযায়ী খুঁজুন।"')
R('<p>হাতে বানানো মাটি, কাঠ আর ceramic-এর তৈজসপত্র — আপনার টেবিল, রান্নাঘর আর উপহারের জন্য।</p>', '<p>হাতে সেলাই করা full-grain চামড়ার ব্যাগ আর ছোট জিনিস — অফিস, দাওয়াত, ভ্রমণ আর উপহারের জন্য।</p>')
R('MAXP = 8000', 'MAXP = 13000')
R('min="500" max="{MAXP}" step="100"', 'min="1000" max="{MAXP}" step="500"')
# product
R("{p[\"n\"]} — {p[\"d\"]} দাম {tk(p[\"p\"])}। Mrinmoy, Cash on Delivery।", "{p[\"n\"]} — {p[\"d\"]} দাম {tk(p[\"p\"])}। Kaaru, Cash on Delivery।")
R('<div class="opt"><b>মাপ / সেট</b><div class="sw" role="group" aria-label="মাপ বা সেট">', '<div class="opt"><b>মাপ</b><div class="sw" role="group" aria-label="মাপ">')
R('<div><i>{ic("shield", 20)}</i>পথে ভাঙলে বিনা খরচে বদল</div>', '<div><i>{ic("shield", 20)}</i>১ বছরের warranty (demo)</div>')
R('<p>হালকা সাবান আর নরম স্পঞ্জ দিয়ে ধুয়ে নিন। হঠাৎ খুব গরম থেকে খুব ঠান্ডায় নেবেন না। মাটি আর কাঠের জিনিস ভিজিয়ে রাখবেন না।</p>', '<p>নরম শুকনো কাপড়ে মুছুন, পানিতে ভেজাবেন না। ৩–৪ মাসে একবার leather conditioner দিন। ব্যবহার না করলে dust bag-এ, কাগজ ভরে রাখুন। <a href="care.html">বিস্তারিত</a></p>')
R('<p>ঢাকার ভেতরে ৳৮০, বাইরে ৳১৫০ — ৳৩,০০০-এর বেশি হলে ফ্রি। ব্যবহার না করা পণ্য ৭ দিনে ফেরত।', '<p>ঢাকার ভেতরে ৳৮০, বাইরে ৳১৫০ — ৳৫,০০০-এর বেশি হলে ফ্রি। ব্যবহার না করা পণ্য ৭ দিনে ফেরত।')
# cart / wish / checkout / track
R('"আপনার Mrinmoy Cart — পরিমাণ বদলান, তারপর checkout করুন।"', '"আপনার Kaaru Cart — পরিমাণ বদলান, তারপর checkout করুন।"')
R('"আপনার পছন্দের Mrinmoy পণ্যগুলো এক জায়গায়।"', '"আপনার পছন্দের Kaaru পণ্যগুলো এক জায়গায়।"')
R('"Mrinmoy checkout — ঠিকানা দিন, Cash on Delivery / bKash / Nagad বাছাই করুন।"', '"Kaaru checkout — ঠিকানা দিন, Cash on Delivery / bKash / Nagad বাছাই করুন।"')
R('placeholder="যেমন: উপহার হিসেবে মুড়িয়ে দিন"', 'placeholder="যেমন: উপহারের বাক্সে দিন, ওয়ালেটে নাম খোদাই: RAFI"')
R('"Mrinmoy অর্ডার ট্র্যাক করুন — অর্ডার নম্বর দিয়ে দেখুন আপনার পণ্য কোথায়।"', '"Kaaru অর্ডার ট্র্যাক করুন — অর্ডার নম্বর দিয়ে দেখুন আপনার পণ্য কোথায়।"')
# gifts
cut('# ---- gifts ----', '# ---- about ----', '''# ---- gifts ----
GIFT_IDS = ["wallet", "card", "belt", "clutch", "cross", "tote"]
PAGES["gifts.html"] = ("উপহার", "জন্মদিন, বিয়ে, ঈদ বা corporate উপহারের জন্য হাতে বানানো চামড়ার ব্যাগ, ওয়ালেট আর বেল্ট — নাম খোদাইসহ।",
 phero("উপহার", "উপহারে দিন <em>যা টিকে থাকে</em>", "জন্মদিন, বিয়ে, ঈদ বা অফিসের উপহার — উপহারের বাক্সে, হাতে লেখা কার্ড আর নাম খোদাইসহ।") + f\'\'\'
<section style="padding-bottom:30px"><div class="wrap split">
  <div class="reveal">{ph("gift", "টিস্যু পেপার আর শুকনো ফুলসহ kraft উপহারের বাক্সে চামড়ার ব্যাগ", 1400, 1050, lazy=False)}</div>
  <div class="reveal"><span class="eyebrow">উপহার সেবা</span><h2 class="h2">বাক্স, কার্ড আর <em>নাম খোদাই</em></h2>
    <ul style="color:var(--muted);padding-left:20px"><li>প্রতিটা অর্ডারে ফ্রি উপহারের বাক্স আর dust bag</li><li>ওয়ালেট, কার্ড হোল্ডার আর বেল্টে নাম খোদাই — ৳৩০০ (demo)</li><li>হাতে লেখা শুভেচ্ছা কার্ড, দামের কাগজ ছাড়া প্রাপকের ঠিকানায়</li><li>Corporate gift (২০+): company logo খোদাই আর বিশেষ দাম</li></ul>
    <a class="btn btn-green" href="tel:+8801XXXXXXXXX" data-tel>Corporate gift-এর জন্য কল করুন</a></div>
</div></section>
<section class="sec"><div class="wrap">{head("উপহারের পছন্দ", "সবচেয়ে বেশি <em>উপহার দেওয়া হয়</em>")}<div class="grid">{"".join(card(PI[i]) for i in GIFT_IDS)}</div>
  <div class="center reveal" style="margin-top:20px"><p style="color:var(--muted)">৳৫,০০০-এর বেশি উপহারে code <b>GIFT500</b> লিখুন — ৳৫০০ ছাড়।</p></div></div></section>\'\'\')

''')
# about
cut('# ---- about ----', '# ---- contact ----', '''# ---- about ----
PAGES["about.html"] = ("Atelier — আমাদের গল্প", "Kaaru-এর গল্প — ঢাকার ছোট atelier, যেখানে একজন কারিগর একটা ব্যাগ শুরু থেকে শেষ পর্যন্ত হাতে সেলাই করেন।",
 phero("Atelier", "চামড়া থেকে <em>আপনার হাতে</em>", "২০১৮ সালে হাজারীবাগের দুইজন কারিগর নিয়ে শুরু (demo) — আজ ২৪ জনের atelier।") + f\'\'\'
<section style="padding-bottom:40px"><div class="wrap split">
  <div class="reveal">{ph("cutting", "ঢাকার ছোট কর্মশালায় চামড়া কাটার টেবিলে কাজ করছেন কারিগর", 1400, 1050, lazy=False)}</div>
  <div class="reveal"><span class="eyebrow">শুরুর কথা</span><h2 class="h2">ধীরে বানানো, <em>অনেক দিন চলে</em></h2>
    <p style="color:var(--muted)">বাজারের সস্তা ব্যাগ এক বছরেই ছিঁড়ে যায়। আমরা চেয়েছি দেশের চামড়া আর দেশের কারিগরের হাতে এমন ব্যাগ বানাতে, যা বছরের পর বছর চলবে।</p>
    <p style="color:var(--muted)">প্রতিটা ব্যাগ একজন কারিগর কাটেন, saddle stitch-এ সেলাই করেন, পাশ হাতে রং করেন — তারপর আমাদের টিম মান যাচাই করে dust bag আর বাক্সে আপনার কাছে পাঠায়।</p></div>
</div></section>
<section class="sec white"><div class="wrap">{head("Atelier-এ", "একটা ব্যাগ <em>কীভাবে হয়</em>")}
  <div class="vals"><div class="vl reveal"><b style="font-size:32px;font-family:var(--serif)">১</b><span>দেশি ট্যানারি থেকে full-grain চামড়া বাছাই</span></div><div class="vl reveal"><b style="font-size:32px;font-family:var(--serif)">২</b><span>হাতে কাটা আর পাশ চাঁছা</span></div><div class="vl reveal"><b style="font-size:32px;font-family:var(--serif)">৩</b><span>মোমের সুতায় saddle stitch</span></div><div class="vl reveal"><b style="font-size:32px;font-family:var(--serif)">৪</b><span>পাশ রং, পালিশ আর মান যাচাই</span></div></div></div></section>
<section class="sec"><div class="wrap split">
  <div class="reveal">{ph("atelier", "কর্মশালায় সুই আর মোমের সুতা দিয়ে চামড়া সেলাই করছেন কারিগর", 1400, 1050)}</div>
  <div class="reveal">{head("সংখ্যায় Kaaru", "আমাদের <em>পথচলা</em>", "(Demo সংখ্যা)", center=False)}
    <div class="vals" style="grid-template-columns:repeat(2,minmax(0,1fr))"><div class="vl"><b style="font-size:30px;font-family:var(--serif)">২৪</b><span>কারিগর</span></div><div class="vl"><b style="font-size:30px;font-family:var(--serif)">৯,৫০০+</b><span>ব্যাগ পৌঁছেছে</span></div><div class="vl"><b style="font-size:30px;font-family:var(--serif)">৬৪</b><span>জেলায় ক্রেতা</span></div><div class="vl"><b style="font-size:30px;font-family:var(--serif)">৪.৮/৫</b><span>গড় rating</span></div></div></div>
</div></section>
<section class="sec white"><div class="wrap">{head("আমাদের প্রতিশ্রুতি", "যা আমরা <em>কখনো বদলাই না</em>")}{VALS}</div></section>\'\'\')

# ---- care ----
PAGES["care.html"] = ("চামড়ার যত্নের নিয়ম", "Kaaru চামড়ার ব্যাগ, ওয়ালেট আর বেল্টের যত্ন — পরিষ্কার, conditioner, বৃষ্টি, রাখার নিয়ম আর মেরামত।",
 phero("যত্নের নিয়ম", "চামড়ার <em>যত্নের নিয়ম</em>", "একটু যত্নে চামড়া বছরের পর বছর নতুনের মতো থাকে — আর সময়ের সাথে আরও সুন্দর হয়।") + f\'\'\'
<section style="padding-bottom:30px"><div class="wrap split">
  <div class="reveal">{ph("flat", "লিনেনের উপর চামড়ার ওয়ালেট, কার্ড হোল্ডার, বেল্ট আর চাবি", 1000, 1000, lazy=False)}</div>
  <div class="reveal prose" style="padding:0"><h2>প্রতিদিন</h2><p>নরম শুকনো কাপড়ে ধুলা মুছুন। কলমের দাগ বা তেল লাগলে সাথে সাথে শুকনো কাপড়ে চাপ দিন — ঘষবেন না।</p>
    <h2>প্রতি ৩–৪ মাসে</h2><p>অল্প leather conditioner কাপড়ে নিয়ে গোল করে লাগান, ১ ঘণ্টা শুকাতে দিন, তারপর মুছে পালিশ করুন।</p>
    <h2>বৃষ্টিতে ভিজলে</h2><p>কাপড়ে পানি শুষে নিন, ভেতরে কাগজ ভরে ঘরের বাতাসে শুকান। রোদ, hair dryer বা heater-এ দেবেন না।</p></div>
</div></section>
<section class="sec"><div class="wrap">{head("রাখার নিয়ম", "ব্যবহার না করলে <em>কীভাবে রাখবেন</em>")}
  <div class="vals"><div class="vl reveal"><i>{ic("box", 24)}</i><b>Dust bag-এ</b><span>প্লাস্টিকে নয় — চামড়ার নিঃশ্বাস লাগে</span></div><div class="vl reveal"><i>{ic("leaf", 24)}</i><b>ভেতরে কাগজ</b><span>আকার ঠিক থাকে, ভাঁজ পড়ে না</span></div><div class="vl reveal"><i>{ic("clock", 24)}</i><b>শুকনো জায়গায়</b><span>স্যাঁতসেঁতে আলমারিতে ছাতা পড়ে</span></div><div class="vl reveal"><i>{ic("hand", 24)}</i><b>ঝুলিয়ে নয়</b><span>লম্বা সময় ঝুলালে হাতল টেনে যায়</span></div></div></div></section>
<section class="sec white"><div class="wrap center reveal"><h2 class="h2">মেরামত <em>লাগবে?</em></h2><p class="sub">Kaaru-এর যেকোনো ব্যাগের সেলাই আর hardware ১ বছর বিনা খরচে মেরামত করি (demo)। পরে লাগলেও কম খরচে।</p><a class="btn btn-green" href="contact.html">মেরামতের জন্য যোগাযোগ করুন</a></div></section>\'\'\')

''')
# contact
R('"Mrinmoy-এর সাথে যোগাযোগ — ফোন, WhatsApp, ইমেইল বা showroom।"', '"Kaaru-এর সাথে যোগাযোগ — ফোন, WhatsApp, ইমেইল বা atelier showroom।"')
R('<p>অর্ডার, corporate gift বা যেকোনো প্রশ্ন — আমরা সাধারণত ১ ঘণ্টার মধ্যে উত্তর দিই।</p>', '<p>অর্ডার, নাম খোদাই, মেরামত বা corporate gift — আমরা সাধারণত ১ ঘণ্টার মধ্যে উত্তর দিই।</p>') if False else None
R('"অর্ডার, corporate gift বা যেকোনো প্রশ্ন — আমরা সাধারণত ১ ঘণ্টার মধ্যে উত্তর দিই।"', '"অর্ডার, নাম খোদাই, মেরামত বা corporate gift — আমরা সাধারণত ১ ঘণ্টার মধ্যে উত্তর দিই।"')
R('<option>অর্ডার নিয়ে প্রশ্ন</option><option>Corporate / বিয়ের উপহার</option><option>ফেরত বা বদল</option><option>অন্য কিছু</option>', '<option>অর্ডার নিয়ে প্রশ্ন</option><option>নাম খোদাই / custom</option><option>মেরামত</option><option>Corporate উপহার</option><option>ফেরত বা বদল</option><option>অন্য কিছু</option>')
R('<a href="mailto:hello@mrinmoy.shop">hello@mrinmoy.shop</a>', '<a href="mailto:hello@kaaru.shop">hello@kaaru.shop</a>')
R('<b>Showroom</b><span>বাড়ি ২১, রোড ১১ (demo), বনানী, ঢাকা-১২১৩</span>', '<b>Atelier showroom</b><span>বাড়ি ৮, রোড ২৭ (demo), গুলশান-১, ঢাকা-১২১২</span>')
# faq/shipping/legal
R('"Mrinmoy নিয়ে সাধারণ প্রশ্ন — ডেলিভারি, চার্জ, ভাঙা পণ্য, payment, ফেরত।"', '"Kaaru নিয়ে সাধারণ প্রশ্ন — ডেলিভারি, চামড়া, payment, নাম খোদাই, warranty, ফেরত।"')
R('"Mrinmoy-এর ডেলিভারি চার্জ, সময়, ভাঙা পণ্য বদল আর ফেরতের নিয়ম।"', '"Kaaru-এর ডেলিভারি চার্জ, সময়, warranty আর ফেরতের নিয়ম।"')
R('ঢাকার ভেতরে ৳৮০ (১–২ দিন), ঢাকার বাইরে ৳১৫০ (২–৪ দিন)। ৳৩,০০০-এর বেশি কেনাকাটায় সারাদেশে ডেলিভারি ফ্রি।', 'ঢাকার ভেতরে ৳৮০ (১–২ দিন), ঢাকার বাইরে ৳১৫০ (২–৪ দিন)। ৳৫,০০০-এর বেশি কেনাকাটায় সারাদেশে ডেলিভারি ফ্রি।')
R('<h2>Packaging</h2><p>প্রতিটা পণ্য bubble wrap, কাগজ আর শক্ত বাক্সে — ৩ স্তরে।</p>', '<h2>Packaging</h2><p>প্রতিটা পণ্য কাপড়ের dust bag আর শক্ত উপহারের বাক্সে।</p>')
R('<h2>ভাঙা বা ভুল পণ্য</h2><p>ডেলিভারির সময় খুলে দেখুন। ভাঙা বা ভুল হলে ছবি তুলে ২৪ ঘণ্টার মধ্যে জানান — বিনা খরচে বদলে দেব।</p>', '<h2>ত্রুটি বা ভুল পণ্য</h2><p>ডেলিভারির সময় খুলে দেখুন। সেলাই বা hardware-এ ত্রুটি, বা ভুল পণ্য হলে ছবি তুলে ২৪ ঘণ্টার মধ্যে জানান — বিনা খরচে বদলে দেব।</p><h2>Warranty</h2><p>সেলাই আর hardware-এ ১ বছরের warranty (demo) — বিনা খরচে মেরামত।</p>')
R('<h2>যা ফেরত হয় না</h2><p>নাম লেখা বা অর্ডারে বানানো (custom) পণ্য, আর sale-এ কেনা পণ্য।</p>', '<h2>যা ফেরত হয় না</h2><p>নাম খোদাই করা বা অর্ডারে বানানো (custom) পণ্য, আর sale-এ কেনা পণ্য।</p>')
R('"Mrinmoy-এর গোপনীয়তা নীতি — কোন তথ্য নিই, কেন, কীভাবে রাখি।"', '"Kaaru-এর গোপনীয়তা নীতি — কোন তথ্য নিই, কেন, কীভাবে রাখি।"')
R('"Mrinmoy-এ কেনাকাটার শর্তাবলি — দাম, অর্ডার, payment, ডেলিভারি।"', '"Kaaru-এ কেনাকাটার শর্তাবলি — দাম, অর্ডার, payment, ডেলিভারি।"')
R('<h2>৩. হাতে বানানো পণ্য</h2><p>রঙ আর মাপে সামান্য পার্থক্য স্বাভাবিক — এটা ত্রুটি নয়।</p>', '<h2>৩. প্রাকৃতিক চামড়া</h2><p>চামড়ার আঁশ, দাগ আর রঙে সামান্য পার্থক্য স্বাভাবিক — এটা ত্রুটি নয়, আসল চামড়ার চিহ্ন।</p>')
# i18n key
R('"key": "kaaru-lang"' if '"key": "kaaru-lang"' in s else '"key": "mrinmoy-lang"', '"key": "kaaru-lang"') if '"key": "mrinmoy-lang"' in s else None
s = s.replace('(MR-\\S+) · (\\S+)', '(KR-\\S+) · (\\S+)')
# remove crockery-specific i18n rx (kept generic)
out = pathlib.Path('demos/kaaru-leather/src/build.py'); out.write_text(s, encoding='utf-8')
left = [w for w in ["Mrinmoy","mrinmoy","MATI15","GIFT200","মগ","প্লেট","কুমার","মাটি","crockery","৳৩,০০০","HANDMADE CROCKERY"] if w in s]
print("written; leftovers:", left)
