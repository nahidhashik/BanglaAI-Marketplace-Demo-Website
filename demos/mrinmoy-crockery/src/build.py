"""Mrinmoy — crockery e-commerce demo (multi-page). Reference: cream + deep green "All Products" crockery shop.
ব্যবহার (repo root থেকে):  python3 demos/mrinmoy-crockery/src/build.py
প্রতিটা পণ্যের আলাদা page (product-<id>.html); cart/wishlist/checkout localStorage-এ (demo)।
"""
import pathlib, subprocess, sys, html, json
SRC = pathlib.Path(__file__).resolve().parent
OUT = SRC.parent
ROOT = OUT.parent.parent
CSS = (SRC / "style.css").read_text(encoding="utf-8")
BRAND = "Mrinmoy"
BN = str.maketrans("0123456789", "০১২৩৪৫৬৭৮৯")
def bn(x): return str(x).translate(BN)
def tk(n): return "৳" + bn(f"{n:,}")

MARK = '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9 3.8h6"/><path d="M10 3.8v2.6C6.6 7.7 5 10.3 5 13.4a7 7 0 0 0 14 0c0-3.1-1.6-5.7-5-7V3.8"/><path d="M5.6 11.6h12.8"/><path d="M6.2 15.6h11.6"/></svg>'
I = {
 "bag": '<path d="M5 8h14l-1 12H6z"/><path d="M9 8a3 3 0 0 1 6 0"/>',
 "heart": '<path d="M20.8 4.6a5.5 5.5 0 0 0-7.8 0L12 5.7l-1-1.1a5.5 5.5 0 0 0-7.8 7.8L12 21l8.8-8.6a5.5 5.5 0 0 0 0-7.8z"/>',
 "search": '<circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4"/>',
 "plus": '<path d="M12 5v14M5 12h14"/>',
 "truck": '<path d="M2 6h12v10H2zM14 10h4l3 3v3h-7"/><circle cx="6" cy="18" r="2"/><circle cx="17" cy="18" r="2"/>',
 "shield": '<path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/><path d="M8.5 12l2.5 2.5 4.5-5"/>',
 "hand": '<path d="M7 11V5a1.5 1.5 0 0 1 3 0v5M10 10V4a1.5 1.5 0 0 1 3 0v6M13 10V5a1.5 1.5 0 0 1 3 0v6M16 11V8a1.5 1.5 0 0 1 3 0v6a7 7 0 0 1-7 7h-1a7 7 0 0 1-6-3.5L3 13a1.5 1.5 0 0 1 2.5-1.6L7 13"/>',
 "return": '<path d="M9 14L4 9l5-5"/><path d="M4 9h11a5 5 0 0 1 0 10h-3"/>',
 "leaf": '<path d="M5 19c0-8 5-14 15-14 0 10-6 15-14 15"/><path d="M5 19l7-7"/>',
 "gift": '<rect x="3" y="8" width="18" height="13" rx="2"/><path d="M12 8v13M3 12h18M12 8c-2-3-6-3-6-1s3 1 6 1c3 0 6 1 6-1s-4-2-6 1"/>',
 "phone": '<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/>',
 "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>',
 "pin": '<path d="M12 21s-7-5.6-7-11a7 7 0 0 1 14 0c0 5.4-7 11-7 11z"/><circle cx="12" cy="10" r="2.5"/>',
 "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 "wa": '<path d="M3.5 20.5l1.3-4.3A8.3 8.3 0 1 1 8 19.3z"/>',
 "check": '<path d="M5 12l5 5 9-10"/>',
 "box": '<path d="M3 7l9-4 9 4-9 4z"/><path d="M3 7v10l9 4 9-4V7M12 11v10"/>',
 "x": '<path d="M6 6l12 12M18 6L6 18"/>',
 "fire": '<path d="M12 3c1 4 5 5 5 10a5 5 0 0 1-10 0c0-3 2-4 2-7 2 1 3 3 3 5"/>',
}
def ic(n, s=22, w=2): return f'<svg width="{s}" height="{s}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{I[n]}</svg>'
def ph(src, alt, w=1000, h=1000, lazy=True, extra=""):
    return f'<div class="ph"{extra}><span class="pi">{ic("bag", 70, 1)}</span><img src="img/{src}.webp" alt="{alt}" width="{w}" height="{h}"{" loading=\"lazy\"" if lazy else ""} onerror="this.remove()"></div>'

# ---------------- data ----------------
CATS = [("mug", "মগ ও কাপ", "mug"), ("plate", "প্লেট ও ডিনার সেট", "dinner"), ("bowl", "বাটি ও পরিবেশন", "bowl"),
        ("kitchen", "রান্নাঘর", "pot"), ("glass", "গ্লাস ও জগ", "glass"), ("decor", "মাটির ও সাজসজ্জা", "terracotta")]
CN = {c: n for c, n, _ in CATS}
COLORS = {"Sage": "#8FA58B", "Cream": "#EFE6D6", "Terracotta": "#A85A22", "Forest": "#2F4A3A", "Charcoal": "#3A3A38", "Mustard": "#D4A017", "Indigo": "#2E4A7D", "Natural": "#C9A97A"}
PRODUCTS = [
 dict(id="mug", img="mug", cat="mug", n="Sage মাটির মগ", p=450, o=550, r=4.8, rc=126, stock=24, badge="বেস্ট সেলার", colors=["Sage", "Cream", "Terracotta"], set=None,
      d="কুমারের চাকায় হাতে বানানো ৩৫০ ml মগ। ম্যাট glaze, হাতে ধরতে আরামের গোল হাতল — সকালের চা বা কফির জন্য।",
      spec=["মাপ: ৩৫০ ml, উচ্চতা ৯ সেমি", "উপাদান: stoneware মাটি, food-safe glaze", "Microwave ও dishwasher-এ ব্যবহার করা যায়", "হাতে বানানো — প্রতিটার রঙ সামান্য আলাদা"]),
 dict(id="plates", img="plates", cat="plate", n="Forest stoneware প্লেট সেট", p=2490, o=2990, r=4.9, rc=88, stock=9, badge="-১৭%", colors=["Forest", "Charcoal"], set=["৪টা", "৬টা"],
      d="ছিট-ছিট glaze-এর গাঢ় সবুজ ডিনার প্লেট — ভাত-তরকারি থেকে পাস্তা, সব খাবারে সুন্দর দেখায়।",
      spec=["মাপ: ২৭ সেমি ব্যাস", "উপাদান: stoneware, chip-resistant", "Microwave, oven (২০০°C) ও dishwasher safe", "সেটে ৪টা বা ৬টা প্লেট"]),
 dict(id="bamboo", img="bamboo", cat="bowl", n="বাঁশের বাটি সেট (৩টা)", p=890, o=None, r=4.6, rc=54, stock=30, badge="পরিবেশবান্ধব", colors=None, set=None,
      d="প্রাকৃতিক বাঁশের তিন মাপের বাটি — সালাদ, ফল বা শুকনো খাবার পরিবেশনে। হালকা আর টেকসই।",
      spec=["মাপ: ১৪, ১৮ আর ২২ সেমি", "উপাদান: প্রাকৃতিক বাঁশ, food-safe coating", "হাতে ধুয়ে নিন — dishwasher নয়", "Plastic-মুক্ত packaging"]),
 dict(id="pot", img="pot", cat="kitchen", n="Mustard enamel ডাচ ওভেন", p=5500, o=6500, r=4.9, rc=41, stock=4, badge="-১৫%", colors=["Mustard", "Forest"], set=["২.৫ লিটার", "৪ লিটার"],
      d="ভারী cast iron-এর উপর enamel — ধীরে রান্না, বিরিয়ানি বা কষা মাংসে তাপ সমানভাবে ছড়ায়। চুলা থেকে সরাসরি টেবিলে।",
      spec=["মাপ: ২.৫ বা ৪ লিটার", "উপাদান: enameled cast iron", "গ্যাস, ইলেকট্রিক, induction আর oven-এ চলে", "ঢাকনাসহ, ১০ বছরের enamel ওয়ারেন্টি (demo)"]),
 dict(id="terracotta", img="terracotta", cat="decor", n="টেরাকোটা জগ ও ২টা কাপ", p=950, o=None, r=4.7, rc=67, stock=15, badge="দেশি কারিগর", colors=None, set=None,
      d="বগুড়ার কুমারদের হাতে বানানো মাটির জগ — পানি প্রাকৃতিকভাবে ঠান্ডা রাখে। সাথে মিলিয়ে ২টা কাপ।",
      spec=["মাপ: জগ ১.২ লিটার, কাপ ২০০ ml", "উপাদান: পোড়ামাটি (terracotta)", "প্রথম ব্যবহারের আগে ২ ঘণ্টা পানিতে ভিজিয়ে রাখুন", "হাতে ধুয়ে নিন"]),
 dict(id="tea", img="tea", cat="mug", n="সোনালি রিমের চা সেট", p=3950, o=4500, r=4.8, rc=73, stock=7, badge="উপহারের জন্য", colors=None, set=["৪ কাপ", "৬ কাপ"],
      d="সাদা porcelain-এ সূক্ষ্ম সোনালি রিম — অতিথি আপ্যায়ন বা বিয়ের উপহারের জন্য। কেটলি, কাপ আর ট্রে।",
      spec=["সেটে: টিপট, ৪ বা ৬টা কাপ ও পিরিচ, ট্রে", "উপাদান: fine porcelain, ২৪ ক্যারেট রঙের রিম", "সোনালি রিম থাকায় microwave নয়", "উপহারের বাক্সে"]),
 dict(id="bowl", img="bowl", cat="bowl", n="নীল-সাদা হাতে আঁকা বাটি", p=1200, o=None, r=4.7, rc=39, stock=0, badge=None, colors=["Indigo"], set=None,
      d="হাতে আঁকা নীল ফুলের নকশার বড় বাটি — ডাল, তরকারি বা ফ্রুট সালাদ পরিবেশনের জন্য।",
      spec=["মাপ: ২৪ সেমি ব্যাস, ১.৫ লিটার", "উপাদান: ceramic, হাতে আঁকা নকশা", "Microwave ও dishwasher safe", "প্রতিটার নকশা সামান্য আলাদা"]),
 dict(id="glass", img="glass", cat="glass", n="Ribbed গ্লাস সেট ও জগ", p=1850, o=2200, r=4.6, rc=58, stock=18, badge="নতুন", colors=None, set=["৪ গ্লাস + জগ", "৬ গ্লাস + জগ"],
      d="ভাঁজকাটা নকশার মোটা কাচের গ্লাস আর জগ — লেবুর শরবত থেকে পানি, সবকিছুতে।",
      spec=["মাপ: গ্লাস ৩০০ ml, জগ ১.২ লিটার", "উপাদান: lead-free মোটা কাচ", "Dishwasher safe", "নিরাপদ packaging, ভাঙলে বদলে দিই"]),
 dict(id="cutlery", img="cutlery", cat="kitchen", n="Brass রঙের কাটলারি সেট (১৬ পিস)", p=2900, o=3400, r=4.5, rc=32, stock=12, badge=None, colors=["Natural", "Charcoal"], set=None,
      d="ম্যাট সোনালি রঙের stainless steel চামচ, কাঁটা আর ছুরি — ৪ জনের টেবিলের জন্য পুরো সেট।",
      spec=["সেটে: ৪টা করে চামচ, কাঁটা, ছুরি, চা-চামচ", "উপাদান: ১৮/১০ stainless steel, PVD রঙ", "মরিচা ধরে না, dishwasher safe", "উপহারের বাক্সে"]),
 dict(id="platter", img="platter", cat="bowl", n="আমকাঠের সার্ভিং প্লেটার", p=1650, o=None, r=4.8, rc=47, stock=20, badge=None, colors=None, set=["মাঝারি", "বড়"],
      d="আমকাঠের হাতলওয়ালা প্লেটার — পিঠা, স্ন্যাকস বা পনির পরিবেশনে। প্রতিটার কাঠের আঁশ আলাদা।",
      spec=["মাপ: মাঝারি ৩৬ সেমি, বড় ৪৬ সেমি", "উপাদান: আমকাঠ, food-safe oil", "হাতে ধুয়ে নিন, মাঝে মাঝে তেল দিন", "দেশি কাঠমিস্ত্রির হাতে তৈরি"]),
 dict(id="dinner", img="dinner", cat="plate", n="২৪ পিস ডিনার সেট", p=7990, o=9500, r=4.9, rc=112, stock=6, badge="বেস্ট সেলার", colors=["Cream", "Sage"], set=None,
      d="৬ জনের জন্য পুরো ডিনার সেট — বড় প্লেট, ছোট প্লেট, বাটি আর মগ। নতুন সংসার বা বিয়ের উপহারের সেরা পছন্দ।",
      spec=["সেটে: ৬টা করে ডিনার প্লেট, সাইড প্লেট, বাটি, মগ", "উপাদান: stoneware, ম্যাট glaze", "Microwave ও dishwasher safe", "নিরাপদ ৩ স্তরের packaging"]),
 dict(id="vase", img="vase", cat="decor", n="মাটির ফুলদানি", p=650, o=None, r=4.6, rc=29, stock=26, badge=None, colors=["Natural", "Terracotta"], set=["ছোট", "বড়"],
      d="মাটির রঙের ছোট ফুলদানি — শুকনো ফুল বা একটা কাশফুলেই টেবিল সাজান।",
      spec=["মাপ: ছোট ১৫ সেমি, বড় ২৫ সেমি", "উপাদান: পোড়ামাটি, ভেতরে glaze", "পানি দিয়ে তাজা ফুলও রাখা যায়", "হাতে তৈরি"]),
]
PI = {p["id"]: p for p in PRODUCTS}
ORDER_POP = ["mug", "dinner", "plates", "tea", "pot", "terracotta", "glass", "platter", "bamboo", "cutlery", "vase", "bowl"]
ORDER_NEW = ["glass", "vase", "cutlery", "platter", "pot", "bamboo", "bowl", "tea", "terracotta", "plates", "dinner", "mug"]

REVIEWS = [("অসাধারণ মান — মগটা হাতে নিলেই বোঝা যায় যত্ন করে বানানো। packaging-ও খুব নিরাপদ ছিল।", "সাবরিনা, ধানমন্ডি", 5),
           ("ডিনার সেটটা মায়ের জন্মদিনে দিয়েছি — মা খুব খুশি। ঢাকার বাইরে ৩ দিনে পেয়েছি।", "তানভীর, রাজশাহী", 5),
           ("রঙ ছবির মতোই, ডেলিভারি দ্রুত। শুধু বাক্সটা আরেকটু সুন্দর হলে ভালো হতো।", "নাদিয়া, উত্তরা", 4)]

FAQ = [("ডেলিভারি কত দিনে পাব?", "ঢাকার ভেতরে ১–২ দিন, ঢাকার বাইরে ২–৪ দিন। অর্ডার নিশ্চিত হলে SMS-এ tracking নম্বর পাঠাই।"),
       ("ডেলিভারি চার্জ কত?", "ঢাকার ভেতরে ৳৮০, বাইরে ৳১৫০। ৳৩,০০০-এর বেশি কেনাকাটায় ডেলিভারি ফ্রি।"),
       ("পথে ভেঙে গেলে কী হবে?", "ডেলিভারি নেওয়ার সময় খুলে দেখুন। ভাঙা থাকলে ছবি তুলে ২৪ ঘণ্টার মধ্যে জানালে বিনা খরচে বদলে দিই।"),
       ("কীভাবে payment করব?", "Cash on Delivery, bKash বা Nagad — যেটা সুবিধা।"),
       ("হাতে বানানো জিনিস কি একদম ছবির মতো হবে?", "রঙ আর নকশা প্রায় একই, তবে হাতে বানানো বলে প্রতিটায় সামান্য পার্থক্য থাকে — এটাই এর সৌন্দর্য।"),
       ("Corporate বা বিয়ের উপহারের জন্য অনেকগুলো নেওয়া যায়?", "যায় — ২০টার বেশি অর্ডারে বিশেষ দাম আর নাম লেখা gift card দিই। কল করুন।"),
       ("ফেরত দেওয়া যায়?", "ব্যবহার না করা পণ্য ৭ দিনের মধ্যে ফেরত দেওয়া যায়। বিস্তারিত Shipping ও Return page-এ।")]

# ---------------- layout ----------------
NAV = [("index.html", "হোম"), ("shop.html", "সব পণ্য"), ("gifts.html", "Gift সেট"), ("about.html", "আমাদের গল্প"), ("track.html", "অর্ডার ট্র্যাক"), ("contact.html", "যোগাযোগ")]

def header(cur):
    def a(h, l): return f'<a href="{h}"{" aria-current=\"page\"" if cur == h or (h == "shop.html" and cur.startswith("product-")) else ""}>{l}</a>'
    return f'''<div class="topbar">৳৩,০০০-এর বেশি কেনাকাটায় <b>ডেলিভারি ফ্রি</b> · অর্ডার করতে কল করুন: <a href="tel:+8801XXXXXXXXX" data-tel><b data-phone>01XXX-XXXXXX</b></a></div>
<header id="top"><div class="wrap nav">
  <a class="logo" href="index.html" aria-label="{BRAND} — হোম"><span class="mk" data-brand-logo>{MARK}</span><span><span data-brand-name>{BRAND}</span><small>HANDMADE CROCKERY</small></span></a>
  <nav class="menu" aria-label="প্রধান মেনু">{"".join(a(h, l) for h, l in NAV)}</nav>
  <form class="search" role="search" data-search><label class="sr-only" for="q-top">পণ্য খুঁজুন</label>{ic("search", 18)}<input id="q-top" type="search" placeholder="মগ, প্লেট, চা সেট…" autocomplete="off"></form>
  <div class="icons">
    <button class="langbtn" type="button" data-i18n-toggle data-i18n-skip lang="en" aria-label="View in English">EN</button>
    <a class="ib hide-xs" href="wishlist.html" aria-label="পছন্দের তালিকা">{ic("heart", 22)}<span class="n" data-wish-n></span></a>
    <button class="ib" type="button" data-open-cart aria-label="Cart খুলুন">{ic("bag", 22)}<span class="n" data-cart-n></span></button>
    <button class="ib burger" type="button" id="burger" aria-expanded="false" aria-controls="mnav" aria-label="মেনু খুলুন"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg></button>
  </div>
  <nav class="mnav" id="mnav" aria-label="মোবাইল মেনু"><form class="search" role="search" data-search><label class="sr-only" for="q-m">পণ্য খুঁজুন</label>{ic("search", 18)}<input id="q-m" type="search" placeholder="পণ্য খুঁজুন…" autocomplete="off"></form>{"".join(a(h, l) for h, l in NAV)}<a href="wishlist.html">পছন্দের তালিকা</a><a href="cart.html">Cart</a></nav>
</div></header>'''

SOCIAL = f'''<div class="social" aria-label="Social media">
  <a href="#" aria-label="Facebook"><svg width="20" height="20" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M13.5 21v-7.5h2.5l.4-3h-2.9V8.6c0-.9.3-1.5 1.5-1.5h1.5V4.4c-.3 0-1.2-.1-2.3-.1-2.3 0-3.8 1.4-3.8 3.9v2.3H7.9v3h2.5V21z"/></svg></a>
  <a href="#" aria-label="Instagram"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="currentColor"/></svg></a>
  <a href="#" aria-label="YouTube"><svg width="20" height="20" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M22 8.2a3 3 0 0 0-2.1-2.1C18 5.6 12 5.6 12 5.6s-6 0-7.9.5A3 3 0 0 0 2 8.2 31 31 0 0 0 1.6 12 31 31 0 0 0 2 15.8a3 3 0 0 0 2.1 2.1c1.9.5 7.9.5 7.9.5s6 0 7.9-.5a3 3 0 0 0 2.1-2.1 31 31 0 0 0 .4-3.8 31 31 0 0 0-.4-3.8zM10 15V9l5.2 3z"/></svg></a>
  <a href="#" data-wa aria-label="WhatsApp">{ic("wa", 20)}</a></div>'''

FOOT = f'''<footer class="ft"><div class="wrap">
  <div class="fnews"><div><h2>নতুন collection আর অফার আগে জানুন</h2><p>মাসে ২টা ইমেইল — নতুন পণ্য, অফার আর টেবিল সাজানোর আইডিয়া।</p></div>
    <form class="nf" id="nf" novalidate><label class="sr-only" for="nf-mail">আপনার ইমেইল</label><input id="nf-mail" type="email" autocomplete="email" placeholder="আপনার ইমেইল ঠিকানা"><button class="btn btn-clay" type="submit">Subscribe করুন</button></form></div>
  <div class="fgrid">
    <div><a class="logo" href="index.html"><span class="mk" data-brand-logo>{MARK}</span><span><span data-brand-name>{BRAND}</span><small>HANDMADE CROCKERY</small></span></a>
      <p style="margin:14px 0 0;max-width:330px">দেশি কারিগরের হাতে বানানো মাটি, কাঠ আর ceramic-এর তৈজসপত্র — আপনার টেবিলের জন্য।</p>
      <p style="margin:8px 0 0">📍 বাড়ি ২১, রোড ১১ (demo), বনানী, ঢাকা-১২১৩</p>
      {SOCIAL}
      <div class="pay" aria-label="Payment মাধ্যম"><span class="cod">Cash on Delivery</span><span class="pl"><img src="img/pay-bkash.webp" alt="bKash" width="158" height="72" loading="lazy"></span><span class="pl"><img src="img/pay-nagad.webp" alt="Nagad" width="164" height="72" loading="lazy"></span><span class="pl"><img src="img/pay-visa.webp" alt="VISA" width="219" height="72" loading="lazy"></span><span class="pl"><img src="img/pay-mastercard.webp" alt="Mastercard" width="115" height="72" loading="lazy"></span></div></div>
    <div><h3>কেনাকাটা</h3><ul><li><a href="shop.html">সব পণ্য</a></li>{"".join(f'<li><a href="shop.html#cat-{c}">{n}</a></li>' for c, n, _ in CATS[:4])}<li><a href="gifts.html">Gift সেট</a></li></ul></div>
    <div><h3>সহায়তা</h3><ul><li><a href="track.html">অর্ডার ট্র্যাক করুন</a></li><li><a href="shipping.html">Shipping ও Return</a></li><li><a href="faq.html">প্রশ্নোত্তর</a></li><li><a href="cart.html">Cart</a></li><li><a href="wishlist.html">পছন্দের তালিকা</a></li></ul></div>
    <div><h3>Mrinmoy</h3><ul><li><a href="about.html">আমাদের গল্প</a></li><li><a href="contact.html">যোগাযোগ</a></li><li><a href="privacy.html">গোপনীয়তা নীতি</a></li><li><a href="terms.html">শর্তাবলি</a></li><li><a href="admin.html">Admin panel (demo)</a></li></ul></div>
  </div>
  <div class="copy"><span>© <span id="yr">২০২৬</span> <span data-brand-name>{BRAND}</span>। সর্বস্বত্ব সংরক্ষিত।</span><span>Designed &amp; developed by <a href="https://www.banglaai.io" target="_blank" rel="noopener" style="font-weight:600;text-decoration:underline">www.banglaai.io</a></span></div>
</div></footer>
<a class="fab" href="#" data-wa aria-label="WhatsApp-এ অর্ডার করুন">{ic("wa", 26)}</a>
<div class="drawer" id="drawer" aria-hidden="true" inert><div class="bg" data-close-cart></div>
  <aside class="pn" role="dialog" aria-modal="true" aria-labelledby="dr-t"><div class="dh"><h2 id="dr-t">আপনার Cart</h2><button class="ib" type="button" data-close-cart aria-label="Cart বন্ধ করুন">{ic("x", 20)}</button></div>
    <div class="ship-bar" id="shipbar"></div><div class="dl" id="dlist"></div>
    <div class="df"><div class="tot"><span>মোট</span><span id="dtot">৳০</span></div><a class="btn btn-green" href="checkout.html">Checkout করুন</a><a class="btn btn-line btn-sm" href="cart.html">পুরো Cart দেখুন</a></div></aside></div>
<div class="toast" id="toast" role="status" aria-live="polite"></div>'''

PJS = {p["id"]: {"n": p["n"], "p": p["p"], "o": p["o"], "img": p["img"], "cat": p["cat"], "stock": p["stock"], "colors": p["colors"], "set": p["set"]} for p in PRODUCTS}
BASE_JS = "const P=" + json.dumps(PJS, ensure_ascii=False) + ";" + r'''
const LIVE = (function(){ try { return JSON.parse(localStorage.getItem("mrinmoy-admin:live")) || null; } catch (e) { return null; } })();
if (LIVE) { (LIVE.added || []).forEach(a => { if (!P[a.id]) P[a.id] = { n: a.n, p: a.p, o: null, img: "new", cat: a.cat, stock: a.stock, colors: null, set: null, sa: 0, x: 1, hidden: !!a.hidden }; });
  Object.keys(LIVE.items || {}).forEach(id => { const p = P[id], o = LIVE.items[id]; if (!p) return; p.stock = o.left; if (o.price) p.p = o.price; p.hidden = !!o.hidden; p.vleft = o.vleft || null; }); }
(function(){
  const CONFIG = { phone: "01XXXXXXXXX", phoneShow: "01XXX-XXXXXX", whatsapp: "8801XXXXXXXXX", waText: "আসসালামু আলাইকুম, আমি Mrinmoy থেকে অর্ডার করতে চাই।" };
  const bn = n => String(n).replace(/\d/g, d => "০১২৩৪৫৬৭৮৯"[d]), tk = n => "৳" + bn(Math.round(n).toLocaleString("en-IN"));
  const get = (k, d) => { try { return JSON.parse(localStorage.getItem(k)) || d; } catch (e) { return d; } }, put = (k, v) => { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} };
  const adminSave = (key, rec) => { const a = get(key, []); a.unshift(Object.assign({ t: Date.now(), status: "new", mine: true }, rec)); put(key, a.slice(0, 200)); };
  const FREE = 3000;
  let tt; const toast = (m, html) => { const t = document.getElementById("toast"); if (html) t.innerHTML = html; else t.textContent = m; t.classList.add("show"); clearTimeout(tt); tt = setTimeout(() => t.classList.remove("show"), 3600); };
  const cart = () => get("mrinmoy-cart", []), wish = () => get("mrinmoy-wish", []);
  const vlabel = it => [it.c, it.s].filter(Boolean).join(" · ");
  const price = it => P[it.id].p + (it.s && P[it.id].set && P[it.id].set.indexOf(it.s) > 0 ? Math.round(P[it.id].p * 0.45 * P[it.id].set.indexOf(it.s)) : 0);
  const subtotal = () => cart().reduce((a, it) => a + price(it) * it.q, 0);
  function badges(){ const n = cart().reduce((a, b) => a + b.q, 0), w = wish().length;
    document.querySelectorAll("[data-cart-n]").forEach(e => { e.textContent = n ? bn(n) : ""; e.dataset.z = n ? "0" : "1"; });
    document.querySelectorAll("[data-wish-n]").forEach(e => { e.textContent = w ? bn(w) : ""; e.dataset.z = w ? "0" : "1"; });
    document.querySelectorAll("[data-wish]").forEach(b => { const on = wish().includes(b.dataset.wish); b.setAttribute("aria-pressed", String(on)); b.setAttribute("aria-label", (on ? "পছন্দের তালিকা থেকে সরান: " : "পছন্দের তালিকায় রাখুন: ") + P[b.dataset.wish].n); }); }
  function add(id, q, c, s){ const a = cart(); c = c || (P[id].colors || [])[0] || ""; s = s || (P[id].set || []).find(v => vOK(id, v)) || (P[id].set || [])[0] || "";
    if (P[id].hidden || P[id].stock <= 0 || !vOK(id, s)) { toast("দুঃখিত, এটা এখন স্টকে নেই"); return; }
    const f = a.find(x => x.id === id && x.c === c && x.s === s); if (f) f.q = Math.min(10, f.q + q); else a.push({ id, q, c, s }); put("mrinmoy-cart", a); badges(); drawer();
    toast("", `<span>✓ Cart-এ যোগ হয়েছে: ${P[id].n.replace(/</g, "&lt;")}</span><a href="#" data-open-cart>Cart দেখুন</a>`); }
  function setQ(i, q){ const a = cart(); if (q < 1) a.splice(i, 1); else a[i].q = Math.min(10, q); put("mrinmoy-cart", a); badges(); drawer(); document.dispatchEvent(new Event("cart")); }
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
    const w = t.closest("[data-wish]"); if (w) { e.preventDefault(); const a = wish(), id = w.dataset.wish, i = a.indexOf(id); if (i < 0) a.push(id); else a.splice(i, 1); put("mrinmoy-wish", a); badges(); toast(i < 0 ? "♥ পছন্দের তালিকায় রাখা হলো" : "পছন্দের তালিকা থেকে সরানো হলো"); document.dispatchEvent(new Event("wish")); return; }
    if (t.closest("[data-open-cart]")) { e.preventDefault(); openCart(); return; }
    if (t.closest("[data-close-cart]")) { closeCart(); return; }
    const q = t.closest("[data-q]"); if (q) { const i = +q.dataset.q; setQ(i, cart()[i].q + +q.dataset.d); return; }
    const rm = t.closest("[data-rm]"); if (rm) { setQ(+rm.dataset.rm, 0); return; } });
  document.addEventListener("keydown", e => { if (e.key === "Escape" && dr.classList.contains("open")) closeCart(); });
  document.querySelectorAll("[data-search]").forEach(f => f.addEventListener("submit", e => { e.preventDefault(); const v = f.querySelector("input").value.trim(); try { sessionStorage.setItem("mrinmoy-q", v); } catch (x) {} location.href = "shop.html"; }));

  // ---- stock v4: admin-এর স্টক website-এ ----
  const vOK = (id, s) => { const p = P[id]; return !(p.vleft && s && p.vleft[s] != null && p.vleft[s] <= 0); };
  function liveSold(a){ try { const L = JSON.parse(localStorage.getItem("mrinmoy-admin:live")); if (!L) return;
    a.forEach(it => { const o = L.items && L.items[it.id], n = (L.added || []).find(x => x.id === it.id);
      if (o) { o.left = Math.max(0, o.left - it.q); if (o.vleft && it.s && o.vleft[it.s] != null) o.vleft[it.s] = Math.max(0, o.vleft[it.s] - it.q); }
      if (n) n.stock = Math.max(0, n.stock - it.q); });
    localStorage.setItem("mrinmoy-admin:live", JSON.stringify(L)); } catch (e) {} }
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
      c.querySelectorAll("[data-add]").forEach(x => { x.dataset.add = a.id; x.setAttribute("aria-label", "Cart-এ যোগ করুন: " + a.n); });
      g.prepend(c); });
    document.querySelectorAll(".pc[data-id]").forEach(c => { const p = P[c.dataset.id]; if (!p) return;
      if (p.hidden) { c.remove(); return; }
      c.dataset.price = p.p; const pr = c.querySelector(".price"); if (pr) { const s = pr.querySelector("s"); pr.textContent = tk(p.p); if (s && !p.x && p.o && p.o > p.p) pr.appendChild(s); }
      const cur = c.querySelector("[data-add], .oos"), gray = [...c.querySelectorAll(".badge")].find(b => b.textContent.trim() === "স্টক শেষ");
      if (p.stock <= 0) { if (cur && cur.matches("[data-add]")) { const o = document.createElement("span"); o.className = "oos" + full; o.textContent = "শীঘ্রই আসছে"; cur.replaceWith(o); }
        if (!gray) { c.querySelectorAll(".badge").forEach(b => b.remove()); const b = document.createElement("span"); b.className = "badge"; b.style.background = "#6B6B6B"; b.textContent = "স্টক শেষ"; c.prepend(b); } }
      else { if (cur && cur.matches(".oos") && tplAdd) { const nb = tplAdd.cloneNode(true); nb.dataset.add = c.dataset.id; nb.setAttribute("aria-label", "Cart-এ যোগ করুন: " + p.n); cur.replaceWith(nb); } if (gray) gray.remove(); } });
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
  document.querySelectorAll("[data-wa]").forEach(a => { a.href = "https://wa.me/" + CONFIG.whatsapp + "?text=" + encodeURIComponent(CONFIG.waText); a.target = "_blank"; a.rel = "noopener"; });
  const mn = document.getElementById("mnav"), bg = document.getElementById("burger");
  bg.addEventListener("click", () => { const o = mn.classList.toggle("open"); bg.setAttribute("aria-expanded", String(o)); bg.setAttribute("aria-label", o ? "মেনু বন্ধ করুন" : "মেনু খুলুন"); });
  const yr = document.getElementById("yr"); if (yr) yr.textContent = bn(new Date().getFullYear());
  const header = document.getElementById("top"); window.addEventListener("scroll", () => header.classList.toggle("scrolled", scrollY > 10), { passive: true });
  const ds = document.querySelectorAll(".faq details"); ds.forEach(d => d.addEventListener("toggle", () => { if (d.open) ds.forEach(o => o !== d && (o.open = false)); }));
  if ("IntersectionObserver" in window) { const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); } }), { threshold: 0.08 }); document.querySelectorAll(".reveal").forEach(el => io.observe(el)); }
  else document.querySelectorAll(".reveal").forEach(el => el.classList.add("in"));
  const nf = document.getElementById("nf"); nf.addEventListener("submit", e => { e.preventDefault(); const m = document.getElementById("nf-mail"), v = m.value.trim();
    if (!/^\S+@\S+\.\S+$/.test(v)) { toast("সঠিক ইমেইল ঠিকানা দিন"); m.focus(); return; } adminSave("mrinmoy-admin:subs", { id: "NL-" + String(Date.now()).slice(-5), email: v }); m.value = ""; toast("ধন্যবাদ! Subscribe হয়েছে (demo — কোথাও পাঠানো হয়নি)"); });
  document.querySelectorAll("dialog.mod").forEach(d => d.addEventListener("click", e => { if (e.target === d || e.target.closest("[data-close]")) d.close(); }));
  badges(); drawer();
})();
'''

def stars(r): return "★" * round(r) + "☆" * (5 - round(r))
def card(p, lazy=True):
    b = f'<span class="badge{" sale" if p["badge"] and p["badge"].startswith("-") else ""}">{p["badge"]}</span>' if p["badge"] else ""
    if p["stock"] == 0: b = '<span class="badge" style="background:#6B6B6B">স্টক শেষ</span>'
    add = f'<button class="add" type="button" data-add="{p["id"]}" aria-label="Cart-এ যোগ করুন: {p["n"]}">{ic("plus", 20, 2.4)}</button>' if p["stock"] else '<span class="oos">শীঘ্রই আসছে</span>'
    return f'''<article class="pc reveal" data-id="{p["id"]}" data-cat="{p["cat"]}" data-price="{p["p"]}" data-pop="{ORDER_POP.index(p["id"])}" data-new="{ORDER_NEW.index(p["id"])}" data-name="{html.escape(p["n"].lower())}">
  {b}<button class="wish" type="button" data-wish="{p["id"]}" aria-pressed="false" aria-label="পছন্দের তালিকায় রাখুন">{ic("heart", 20)}</button>
  <a href="product-{p["id"]}.html" tabindex="-1" aria-hidden="true">{ph(p["img"], p["n"], lazy=lazy)}</a>
  <div class="pb"><span class="cat-l">{CN[p["cat"]]}</span><h3><a href="product-{p["id"]}.html">{p["n"]}</a></h3><span class="rate"><b>★ {bn(p["r"])}</b> ({bn(p["rc"])} রিভিউ, demo)</span>
  <div class="pr"><span class="price">{tk(p["p"])}{f"<s>{tk(p['o'])}</s>" if p["o"] else ""}</span>{add}</div></div></article>'''

def phero(crumb, h1, p=""):
    return f'<section class="phero"><div class="wrap"><ol class="crumb" aria-label="আপনি এখানে"><li><a href="index.html">হোম</a></li><li aria-current="page">{crumb}</li></ol><h1>{h1}</h1>{f"<p>{p}</p>" if p else ""}</div></section>'
def head(eb, h2, sub="", center=True, right=""):
    inner = f'<div><span class="eyebrow">{eb}</span><h2 class="h2">{h2}</h2>{f"<p class=sub style=margin-left:0>{sub}</p>" if sub and not center else (f"<p class=sub>{sub}</p>" if sub else "")}</div>'
    return f'<div class="{"center" if center else "head-row"} reveal">{inner}{right}</div>'
def faq_html(items): return '<div class="faq">' + "".join(f'<details class="reveal"{" open" if i == 0 else ""}><summary>{q}</summary><p>{a}</p></details>' for i, (q, a) in enumerate(items)) + '</div>'
VALS = f'''<div class="vals">
  <div class="vl reveal"><i>{ic("hand", 24)}</i><b>হাতে বানানো</b><span>দেশি কারিগরের হাতে, প্রতিটা আলাদা</span></div>
  <div class="vl reveal"><i>{ic("truck", 24)}</i><b>সারাদেশে ডেলিভারি</b><span>ঢাকায় ১–২ দিন, বাইরে ২–৪ দিন</span></div>
  <div class="vl reveal"><i>{ic("shield", 24)}</i><b>ভাঙলে বদলে দিই</b><span>নিরাপদ packaging, ঝুঁকি আমাদের</span></div>
  <div class="vl reveal"><i>{ic("return", 24)}</i><b>৭ দিনে ফেরত</b><span>ব্যবহার না করা পণ্য সহজে ফেরত</span></div></div>'''
QUOTES = '<div class="quotes">' + "".join(f'<div class="q reveal"><span class="stars" aria-label="{bn(s)} তারা">{"★" * s}{"☆" * (5 - s)}</span><p>“{t}”</p><b>{w}</b><small>যাচাই করা ক্রেতা (demo — কাল্পনিক রিভিউ)</small></div>' for t, w, s in REVIEWS) + '</div>'

def page(fname, title, desc, body, js=""):
    return f'''<!doctype html>
<html lang="bn">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} | {BRAND} (Demo)</title>
<meta name="description" content="{html.escape(desc)}">
<meta name="theme-color" content="#1F3B2D">
<link rel="icon" href="data:,">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,500;0,9..144,600;1,9..144,500;1,9..144,600&family=Hind+Siliguri:wght@400;500;600;700&display=swap" rel="stylesheet">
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
BEST = [PI[i] for i in ["mug", "dinner", "plates", "tea"]]
# ---- home ----
PAGES["index.html"] = ("হাতে বানানো তৈজসপত্র — Crockery Shop", "Mrinmoy — দেশি কারিগরের হাতে বানানো মগ, প্লেট, ডিনার সেট, মাটি আর কাঠের তৈজসপত্র। সারাদেশে ডেলিভারি, Cash on Delivery।", f'''
<section class="hero"><div class="wrap">
  <div><span class="eyebrow">হাতে বানানো · দেশি মাটি</span>
    <h1>প্রতিদিনের টেবিলে <em>একটু শিল্প</em></h1>
    <p class="lead">কুমারের চাকা থেকে আপনার খাবার টেবিলে — মাটি, কাঠ আর ceramic-এর তৈজসপত্র, যত্নে বানানো আর নিরাপদে পৌঁছানো।</p>
    <div class="row"><a class="btn btn-green" href="shop.html">সব পণ্য দেখুন</a><a class="btn btn-line" href="gifts.html">Gift সেট</a></div>
    <div class="perks"><span><i>{ic("truck", 18)}</i>৳৩,০০০+ ফ্রি ডেলিভারি</span><span><i>{ic("shield", 18)}</i>ভাঙলে বদলে দিই</span><span><i>{ic("hand", 18)}</i>হাতে বানানো</span></div></div>
  <div class="hv">{ph("hero", "সকালের রোদে হাতে বানানো প্লেট, মগ আর লিনেন ন্যাপকিন সাজানো খাবার টেবিল", 1600, 1100, lazy=False)}<div class="stamp"><b>-১৫%</b><span>প্রথম অর্ডারে</span></div></div>
</div></section>
<section class="sec white"><div class="wrap">
  {head("Category", "কী <em>খুঁজছেন?</em>")}
  <div class="cats">{"".join(f'<a class="cat reveal" href="shop.html#cat-{c}">{ph(img, "", 600, 600)}<span>{n}<small>{bn(sum(1 for p in PRODUCTS if p["cat"] == c))}টা পণ্য</small></span></a>' for c, n, img in CATS)}</div>
</div></section>
<section class="sec"><div class="wrap">
  {head("সবচেয়ে জনপ্রিয়", "বেস্ট <em>সেলার</em>", center=False, right='<a class="btn btn-line btn-sm reveal" href="shop.html">সব পণ্য →</a>')}
  <div class="grid">{"".join(card(p) for p in BEST)}</div>
</div></section>
<section class="sec" style="padding-top:0"><div class="wrap"><div class="promo reveal">{ph("gift", "শুকনো ফুল আর kraft কাগজে মোড়া মগসহ উপহারের বাক্স", 1200, 900)}
  <div class="tx"><span class="eyebrow">প্রথম অর্ডারের অফার</span><h2>প্রথম কেনাকাটায় ১৫% ছাড়</h2><p>Checkout-এ এই code লিখুন — হাতে বানানো যেকোনো পণ্যে প্রযোজ্য।</p><span class="code">MATI15</span><a class="btn btn-light" href="shop.html" style="align-self:flex-start">এখনই কিনুন</a></div></div></div></section>
<section class="sec white"><div class="wrap">
  {head("নতুন এসেছে", "নতুন <em>collection</em>", center=False, right='<a class="btn btn-line btn-sm reveal" href="shop.html">সব দেখুন →</a>')}
  <div class="grid">{"".join(card(PI[i]) for i in ["glass", "vase", "cutlery", "platter"])}</div>
</div></section>
<section class="sec"><div class="wrap split">
  <div class="reveal">{ph("about", "রোদেলা কর্মশালায় কুমারের চাকায় মাটি দিয়ে পাত্র গড়ছেন একজন কারিগর", 1200, 900)}</div>
  <div class="reveal"><span class="eyebrow">আমাদের গল্প</span><h2 class="h2">মাটির গন্ধ, <em>কারিগরের হাত</em></h2>
    <p style="color:var(--muted)">বগুড়া, ধামরাই আর পটুয়াখালীর ৪০+ কারিগর পরিবারের সাথে কাজ করি (demo)। প্রতিটা অর্ডারে তাঁদের ন্যায্য মজুরি নিশ্চিত হয়।</p>
    <a class="btn btn-green" href="about.html" style="margin-top:8px">আমাদের গল্প পড়ুন</a></div>
</div></section>
<section class="sec white"><div class="wrap">{head("কেন Mrinmoy", "যে কারণে <em>ক্রেতারা ফিরে আসেন</em>")}{VALS}</div></section>
<section class="sec"><div class="wrap">{head("ক্রেতাদের কথা", "তাঁরা <em>কী বলছেন</em>", "Demo — কাল্পনিক রিভিউ; আসল website-এ ক্রেতাদের আসল রিভিউ বসবে।")}{QUOTES}</div></section>''')

# ---- shop (All Products) ----
SHOP_JS = r'''
(function(){ const $ = id => document.getElementById(id), g = $("pgrid"), cards = [...g.querySelectorAll(".pc")];
  let cat = "all", max = +$("pmax").max, sort = "pop", q = "";
  try { q = sessionStorage.getItem("mrinmoy-q") || ""; sessionStorage.removeItem("mrinmoy-q"); } catch (e) {}
  const h = location.hash.slice(1); if (h.startsWith("cat-")) cat = h.slice(4);
  $("q").value = q;
  function run(){ let n = 0; const ql = q.toLowerCase();
    cards.forEach(c => { const ok = (cat === "all" || c.dataset.cat === cat) && +c.dataset.price <= max && (!ql || c.dataset.name.includes(ql) || c.textContent.toLowerCase().includes(ql)); c.hidden = !ok; if (ok) n++; c.classList.add("in"); });
    const key = { pop: c => +c.dataset.pop, new: c => +c.dataset.new, low: c => +c.dataset.price, high: c => -c.dataset.price }[sort];
    cards.slice().sort((a, b) => key(a) - key(b)).forEach(c => g.appendChild(c));
    $("pcount").textContent = MR.bn(n) + "টা পণ্য"; $("pempty").hidden = n > 0; $("o-max").textContent = MR.tk(max);
    document.querySelectorAll("#chips .chip").forEach(b => b.setAttribute("aria-pressed", String(b.dataset.c === cat))); }
  $("chips").addEventListener("click", e => { const b = e.target.closest(".chip"); if (!b) return; cat = b.dataset.c; history.replaceState(null, "", cat === "all" ? location.pathname : "#cat-" + cat); run(); });
  $("pmax").addEventListener("input", e => { max = +e.target.value; run(); });
  $("psort").addEventListener("change", e => { sort = e.target.value; run(); });
  $("q").addEventListener("input", e => { q = e.target.value.trim(); run(); });
  $("preset").addEventListener("click", () => { cat = "all"; q = ""; $("q").value = ""; max = +$("pmax").max; $("pmax").value = max; run(); });
  window.addEventListener("hashchange", () => { const h = location.hash.slice(1); if (h.startsWith("cat-")) { cat = h.slice(4); run(); window.scrollTo({ top: 0 }); } });
  run();
})();'''
MAXP = 8000
PAGES["shop.html"] = ("সব পণ্য", "Mrinmoy-এর সব পণ্য — মগ, প্লেট, ডিনার সেট, বাটি, গ্লাস, মাটির জিনিস। category, দাম আর জনপ্রিয়তা অনুযায়ী খুঁজুন।", f'''
<section class="shop-head"><div class="wrap"><ol class="crumb"><li><a href="index.html">হোম</a></li><li aria-current="page">সব পণ্য</li></ol><h1>সব পণ্য</h1><p>হাতে বানানো মাটি, কাঠ আর ceramic-এর তৈজসপত্র — আপনার টেবিল, রান্নাঘর আর উপহারের জন্য।</p></div></section>
<section style="padding-bottom:70px"><div class="wrap">
  <div class="chips" id="chips" role="group" aria-label="Category"><button class="chip" type="button" data-c="all" aria-pressed="true">সব</button>{"".join(f'<button class="chip" type="button" data-c="{c}" aria-pressed="false">{n}</button>' for c, n, _ in CATS)}</div>
  <h2 class="sr-only">পণ্যের তালিকা</h2><div class="toolbar"><div class="tl"><span class="count" id="pcount" aria-live="polite"></span><label class="range" for="pmax">সর্বোচ্চ দাম <input type="range" id="pmax" min="500" max="{MAXP}" step="100" value="{MAXP}"> <span id="o-max"></span></label></div>
    <div class="tl"><label class="sr-only" for="q">এই তালিকায় খুঁজুন</label><input class="sel" id="q" type="search" placeholder="খুঁজুন…" style="min-width:150px"><label class="sr-only" for="psort">সাজান</label><select class="sel" id="psort"><option value="pop">জনপ্রিয়</option><option value="new">নতুন আগে</option><option value="low">দাম: কম থেকে বেশি</option><option value="high">দাম: বেশি থেকে কম</option></select></div></div>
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
VIEWS = [("1", "center"), ("1.6", "30% 35%"), ("1.8", "70% 60%"), ("2.2", "50% 80%")]
for p in PRODUCTS:
    rel = [x for x in PRODUCTS if x["cat"] == p["cat"] and x["id"] != p["id"]] + [x for x in PRODUCTS if x["cat"] != p["cat"]]
    rel = rel[:4]
    save = round((1 - p["p"] / p["o"]) * 100) if p["o"] else 0
    sw = ""
    if p["colors"]:
        sw += f'<div class="opt"><b>রঙ: <span id="csel">{p["colors"][0]}</span></b><div class="sw" role="group" aria-label="রঙ">' + "".join(f'<button type="button" data-col="{c}" aria-pressed="{str(i == 0).lower()}"><i style="--c:{COLORS[c]}"></i>{c}</button>' for i, c in enumerate(p["colors"])) + '</div></div>'
    if p["set"]:
        sw += '<div class="opt"><b>মাপ / সেট</b><div class="sw" role="group" aria-label="মাপ বা সেট">' + "".join(f'<button type="button" data-set="{s}" aria-pressed="{str(i == 0).lower()}">{s}</button>' for i, s in enumerate(p["set"])) + '</div></div>'
    st = p["stock"]
    stock = '<p class="stock" style="color:var(--bad)">স্টক শেষ — শীঘ্রই আসছে। কল করে আগাম বুক করতে পারেন।</p>' if st == 0 else (f'<p class="stock low">মাত্র {bn(st)}টা বাকি — তাড়াতাড়ি করুন</p>' if st < 10 else f'<p class="stock ok">✓ স্টকে আছে</p>')
    buy = f'<div class="buy"><div class="qty" aria-label="পরিমাণ"><button type="button" id="pm" aria-label="কমান">−</button><span id="pq" aria-live="polite">১</span><button type="button" id="pp" aria-label="বাড়ান">+</button></div><button class="btn btn-green" type="button" id="padd"{" disabled" if st == 0 else ""}>Cart-এ যোগ করুন</button><button class="btn btn-clay" type="button" id="pbuy"{" disabled" if st == 0 else ""}>এখনই কিনুন</button><button class="ib" type="button" data-wish="{p["id"]}" aria-pressed="false" aria-label="পছন্দের তালিকায় রাখুন" style="border:1.5px solid var(--line);width:50px;height:50px">{ic("heart", 22)}</button></div>'
    PAGES[f'product-{p["id"]}.html'] = (p["n"], f'{p["n"]} — {p["d"]} দাম {tk(p["p"])}। Mrinmoy, Cash on Delivery।', f'''
<section><div class="wrap"><ol class="crumb left" style="padding-top:24px"><li><a href="index.html">হোম</a></li><li><a href="shop.html">সব পণ্য</a></li><li><a href="shop.html#cat-{p["cat"]}">{CN[p["cat"]]}</a></li><li aria-current="page">{p["n"]}</li></ol>
<div class="pp">
  <div class="gal">{ph(p["img"], p["n"], lazy=False).replace('class="ph"', 'class="ph main"', 1)}
    <div class="thumbs" role="group" aria-label="ছবি">{"".join(f'<button type="button" data-z="{z}" data-o="{o}" aria-pressed="{str(i == 0).lower()}" aria-label="ছবি {bn(i + 1)}"><div class="ph" style="--z:{z};--o:{o}"><img src="img/{p["img"]}.webp" alt="" width="200" height="200" loading="lazy"></div></button>' for i, (z, o) in enumerate(VIEWS))}</div></div>
  <div class="pinfo"><span class="eyebrow">{CN[p["cat"]]}</span><h1>{p["n"]}</h1>
    <span class="rate"><b>{stars(p["r"])} {bn(p["r"])}</b> · {bn(p["rc"])} রিভিউ (demo)</span>
    <p class="price" id="pprice" style="margin:14px 0 0">{tk(p["p"])}{f"<s>{tk(p['o'])}</s><span class='save'>{bn(save)}% ছাড়</span>" if p["o"] else ""}</p>
    <p class="desc">{p["d"]}</p>{sw}{buy}{stock}
    <div class="fe"><div><i>{ic("truck", 20)}</i>ঢাকায় ১–২ দিন, বাইরে ২–৪ দিন</div><div><i>{ic("shield", 20)}</i>পথে ভাঙলে বিনা খরচে বদল</div><div><i>{ic("return", 20)}</i>৭ দিনে সহজ ফেরত</div></div>
    <p style="margin:16px 0 0;font-weight:600">অর্ডার করতে কল করুন: <a href="tel:+8801XXXXXXXXX" data-tel data-phone>01XXX-XXXXXX</a></p>
    <div class="details"><details open><summary>বিস্তারিত</summary><ul>{"".join(f"<li>{x}</li>" for x in p["spec"])}</ul></details>
      <details><summary>যত্ন নেওয়ার নিয়ম</summary><p>হালকা সাবান আর নরম স্পঞ্জ দিয়ে ধুয়ে নিন। হঠাৎ খুব গরম থেকে খুব ঠান্ডায় নেবেন না। মাটি আর কাঠের জিনিস ভিজিয়ে রাখবেন না।</p></details>
      <details><summary>ডেলিভারি ও ফেরত</summary><p>ঢাকার ভেতরে ৳৮০, বাইরে ৳১৫০ — ৳৩,০০০-এর বেশি হলে ফ্রি। ব্যবহার না করা পণ্য ৭ দিনে ফেরত। <a href="shipping.html">বিস্তারিত</a></p></details></div>
  </div>
</div></div></section>
<section class="sec white"><div class="wrap">{head("রিভিউ", "ক্রেতারা <em>কী বলছেন</em>", "Demo — কাল্পনিক রিভিউ")}<div class="reviews">{"".join(f'<div class="rv reveal"><span class="stars" aria-label="{bn(s)} তারা">{"★" * s}{"☆" * (5 - s)}</span><p>“{t}”</p><small>{w} · যাচাই করা ক্রেতা</small></div>' for t, w, s in REVIEWS)}</div></div></section>
<section class="sec"><div class="wrap">{head("আরও দেখুন", "এর সাথে <em>মানাবে</em>", center=False)}<div class="grid">{"".join(card(x) for x in rel)}</div></div></section>''', PROD_JS, p["id"])

# ---- cart ----
CART_JS = r'''
(function(){ const $ = id => document.getElementById(id);
  function r(){ const a = MR.cart(); $("clist").innerHTML = a.length ? a.map((it, i) => MR.item(it, i)).join("") : `<div class="empty"><p>Cart এখনো খালি।</p><a class="btn btn-green btn-sm" href="shop.html">কেনাকাটা শুরু করুন</a></div>`; MR.fillNames($("clist"));
    const s = MR.subtotal(); $("csub").textContent = MR.tk(s); $("cship").textContent = !a.length ? "—" : s >= MR.FREE ? "ফ্রি" : "৳৮০ থেকে"; $("cgo").hidden = !a.length;
    $("cnote").textContent = !a.length ? "" : s >= MR.FREE ? "🎉 আপনি ফ্রি ডেলিভারি পাচ্ছেন" : "আরও " + MR.tk(MR.FREE - s) + " কিনলে ডেলিভারি ফ্রি"; }
  document.addEventListener("cart", r); r();
})();'''
PAGES["cart.html"] = ("Cart", "আপনার Mrinmoy Cart — পরিমাণ বদলান, তারপর checkout করুন।",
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
PAGES["wishlist.html"] = ("পছন্দের তালিকা", "আপনার পছন্দের Mrinmoy পণ্যগুলো এক জায়গায়।",
 phero("পছন্দের তালিকা", "আপনার <em>পছন্দের তালিকা</em>", "♡ চাপলে পণ্য এখানে জমা থাকে — পরে কিনতে পারবেন।") + '''
<section style="padding-bottom:70px"><div class="wrap"><div class="grid" id="wgrid"></div>
  <div class="empty" id="wempty" hidden><p>এখনো কিছু রাখেননি। পণ্যের ছবির কোণের ♡ চাপুন।</p><a class="btn btn-green btn-sm" href="shop.html">পণ্য দেখুন</a></div></div></section>''', WISH_JS)

# ---- checkout ----
CO_JS = r'''
(function(){ const $ = id => document.getElementById(id); let step = 1, coupon = null;
  const CP = { MATI15: { t: "p", v: 15, min: 0, l: "প্রথম অর্ডারে ১৫% ছাড়" }, GIFT200: { t: "f", v: 200, min: 2000, l: "৳২,০০০+ কেনাকাটায় ৳২০০ ছাড়" } };
  const area = () => (document.querySelector('[name="area"]:checked') || {}).value || "in", pay = () => (document.querySelector('[name="pay"]:checked') || {}).value || "COD";
  function calc(){ const s = MR.subtotal(); let d = 0; if (coupon) { const c = CP[coupon]; d = c.t === "p" ? Math.round(s * c.v / 100) : (s >= c.min ? c.v : 0); }
    const sh = !s ? 0 : s >= MR.FREE ? 0 : area() === "in" ? 80 : 150; return { s, d, sh, t: s - d + sh }; }
  function sum(){ const a = MR.cart(), c = calc();
    $("olist").innerHTML = a.map((it, i) => `<div class="mini"><div class="ph"><img src="img/${MR.P[it.id].img}.webp" alt="" width="52" height="52"></div><div><b></b><small></small></div><span>${MR.tk(MR.price(it) * it.q)}</span></div>`).join("") || '<p class="empty">Cart খালি — <a href="shop.html">পণ্য বাছাই করুন</a></p>';
    $("olist").querySelectorAll(".mini").forEach((el, i) => { el.querySelector("b").textContent = MR.P[a[i].id].n; el.querySelector("small").textContent = (MR.vlabel(a[i]) ? MR.vlabel(a[i]) + " · " : "") + "×" + MR.bn(a[i].q); });
    $("s-sub").textContent = MR.tk(c.s); $("s-ship").textContent = c.sh ? MR.tk(c.sh) : (c.s ? "ফ্রি" : "—"); $("s-disc-r").hidden = !c.d; $("s-disc").textContent = "−" + MR.tk(c.d); $("s-tot").textContent = MR.tk(c.t);
    $("place").textContent = "অর্ডার নিশ্চিত করুন · " + MR.tk(c.t); $("place").disabled = !a.length; $("next1").disabled = !a.length; }
  function go(n){ step = n; $("st1").hidden = n !== 1; $("st2").hidden = n !== 2;
    document.querySelectorAll(".steps span").forEach((s, i) => { s.className = i + 1 < n ? "done" : i + 1 === n ? "on" : ""; }); window.scrollTo({ top: 0, behavior: "smooth" }); }
  $("next1").addEventListener("click", () => { const req = ["c-name", "c-phone", "c-addr"]; const bad = req.filter(x => !$(x).value.trim());
    if (!/^01\d{9}$/.test($("c-phone").value.replace(/\D/g, "").replace(/^88/, ""))) bad.push("c-phone");
    req.forEach(x => $(x).setAttribute("aria-invalid", String(bad.includes(x)))); $("e1").hidden = !bad.length; if (bad.length) { $(bad[0]).focus(); return; } go(2); });
  $("back").addEventListener("click", () => go(1));
  document.querySelectorAll('[name="area"]').forEach(r => r.addEventListener("change", sum));
  $("cpbtn").addEventListener("click", () => { const v = $("cp").value.trim().toUpperCase(), c = CP[v];
    if (!c) { coupon = null; $("cpmsg").textContent = "এই code কাজ করছে না। চেষ্টা করুন: MATI15"; $("cpmsg").style.color = "var(--bad)"; }
    else if (MR.subtotal() < c.min) { coupon = null; $("cpmsg").textContent = "এই code-এর জন্য কমপক্ষে " + MR.tk(c.min) + " কেনাকাটা লাগবে"; $("cpmsg").style.color = "var(--bad)"; }
    else { coupon = v; $("cpmsg").textContent = "✓ " + c.l; $("cpmsg").style.color = "var(--ok)"; } sum(); });
  $("place").addEventListener("click", () => { const a = MR.cart(); if (!a.length) return; const c = calc(), id = "MR-" + String(Date.now()).slice(-5);
    const items = a.map(it => MR.P[it.id].n + (MR.vlabel(it) ? " (" + MR.vlabel(it) + ")" : "") + " ×" + MR.bn(it.q)).join(", ");
    const pm = { COD: "Cash on Delivery", bKash: "bKash", Nagad: "Nagad", Card: "Card" }[pay()];
    MR.adminSave("mrinmoy-admin:orders", { id, name: $("c-name").value.trim(), phone: $("c-phone").value.trim(), area: area() === "in" ? "ঢাকার ভেতরে" : "ঢাকার বাইরে", address: $("c-addr").value.trim(), note: $("c-note").value.trim(), items, itemsArr: a.map(it => [MR.P[it.id].n, it.q, it.s || ""]), sub: c.s, disc: c.d, ship: c.sh, total: c.t, pay: pm, coupon: coupon || "—" }); MR.liveSold(a);
    MR.put("mrinmoy-cart", []); MR.badges(); $("ok-id").textContent = id; $("ok-tot").textContent = MR.tk(c.t) + " · " + pm; $("ok-track").href = "track.html#" + id;
    const d = $("ok"); d.showModal ? d.showModal() : d.setAttribute("open", ""); sum(); });
  document.addEventListener("cart", sum); sum();
})();'''
PAGES["checkout.html"] = ("Checkout", "Mrinmoy checkout — ঠিকানা দিন, Cash on Delivery / bKash / Nagad বাছাই করুন।",
 phero("Checkout", "অর্ডার <em>নিশ্চিত করুন</em>", "২টা ছোট ধাপ — ঠিকানা আর payment। অর্ডার করতে কল করুন: <a href=\"tel:+8801XXXXXXXXX\" data-tel data-phone>01XXX-XXXXXX</a>") + f'''
<section><div class="wrap co">
  <div class="box">
    <div class="steps" aria-hidden="true"><span class="on"><em>১</em>ঠিকানা</span><span><em>২</em>Payment</span><span><em>৩</em>নিশ্চিত</span></div>
    <div id="st1"><h2>ডেলিভারির ঠিকানা</h2><form class="form" onsubmit="return false" novalidate>
      <div class="fld"><label for="c-name">পুরো নাম</label><input id="c-name" autocomplete="name"></div>
      <div class="fld"><label for="c-phone">মোবাইল নম্বর</label><input id="c-phone" type="tel" inputmode="tel" autocomplete="tel" placeholder="01XXXXXXXXX"></div>
      <div class="fld full"><span style="font-weight:700;font-size:14.5px">এলাকা</span><div class="opts" role="radiogroup" aria-label="এলাকা">
        <label class="optc"><input type="radio" name="area" value="in" checked><span><b>ঢাকার ভেতরে</b><small>১–২ দিনে ডেলিভারি</small></span><span>৳৮০</span></label>
        <label class="optc"><input type="radio" name="area" value="out"><span><b>ঢাকার বাইরে</b><small>২–৪ দিনে ডেলিভারি</small></span><span>৳১৫০</span></label></div></div>
      <div class="fld full"><label for="c-addr">পুরো ঠিকানা</label><textarea id="c-addr" autocomplete="street-address" placeholder="বাড়ি, রোড, এলাকা, জেলা"></textarea></div>
      <div class="fld full"><label for="c-note">বিশেষ নির্দেশনা <span style="font-weight:400;color:var(--muted)">(ঐচ্ছিক)</span></label><input id="c-note" placeholder="যেমন: উপহার হিসেবে মুড়িয়ে দিন"></div>
      <p class="err full" id="e1" hidden>নাম, সঠিক মোবাইল নম্বর (01XXXXXXXXX) আর ঠিকানা দিন।</p></form>
      <div class="nav-btns"><a class="btn btn-line btn-sm" href="cart.html">← Cart-এ ফিরুন</a><button class="btn btn-green" type="button" id="next1">Payment-এ যান →</button></div></div>
    <div id="st2" hidden><h2>Payment মাধ্যম</h2><div class="opts" role="radiogroup" aria-label="Payment মাধ্যম">
      <label class="optc"><input type="radio" name="pay" value="COD" checked><span><b>Cash on Delivery</b><small>পণ্য হাতে পেয়ে টাকা দিন</small></span></label>
      <label class="optc"><input type="radio" name="pay" value="bKash"><span><b>bKash</b><small>অর্ডারের পর পাঠানো নম্বরে পেমেন্ট (demo)</small></span></label>
      <label class="optc"><input type="radio" name="pay" value="Nagad"><span><b>Nagad</b><small>অর্ডারের পর পাঠানো নম্বরে পেমেন্ট (demo)</small></span></label>
      <label class="optc"><input type="radio" name="pay" value="Card"><span><b>Card (Visa / Mastercard)</b><small>অর্ডারের পর নিরাপদ payment link পাঠানো হবে (demo)</small></span></label></div>
      <p class="demo-tag" style="margin:12px 0 0">Demo — কোনো টাকা কাটা হবে না, কোথাও কিছু পাঠানো হয় না।</p>
      <div class="nav-btns"><button class="btn btn-line btn-sm" type="button" id="back">← ঠিকানা</button><button class="btn btn-clay" type="button" id="place">অর্ডার নিশ্চিত করুন</button></div></div>
  </div>
  <aside class="box sum" aria-label="অর্ডারের হিসাব"><h2>আপনার অর্ডার</h2><div id="olist"></div>
    <div class="coupon"><label class="sr-only" for="cp">Coupon code</label><input id="cp" placeholder="Coupon code"><button class="btn btn-green btn-sm" type="button" id="cpbtn">প্রয়োগ</button></div><p id="cpmsg" aria-live="polite" style="margin:0 0 8px;font-weight:700;font-size:14px"></p>
    <div class="srow"><span>পণ্যের দাম</span><b id="s-sub"></b></div><div class="srow disc" id="s-disc-r" hidden><span>ছাড়</span><b id="s-disc"></b></div><div class="srow"><span>ডেলিভারি</span><b id="s-ship"></b></div><div class="srow big"><span>মোট</span><b id="s-tot"></b></div></aside>
</div></section>
<dialog class="mod" id="ok" aria-labelledby="ok-t"><div class="ok"><div class="okc">{ic("check", 34)}</div><h2 id="ok-t">ধন্যবাদ! অর্ডার পেয়েছি</h2><p>অর্ডার নম্বর</p><p class="ono" id="ok-id"></p><p id="ok-tot" style="font-weight:700;color:var(--green)"></p>
  <p>১ ঘণ্টার মধ্যে কল করে নিশ্চিত করব। (demo — কোথাও পাঠানো হয়নি)</p>
  <a class="btn btn-green" id="ok-track" href="track.html">📦 অর্ডার ট্র্যাক করুন</a><a class="btn btn-line" href="admin.html#demo">🔐 Admin panel-এ অর্ডারটা দেখুন →</a><a class="btn btn-line btn-sm" href="shop.html">আরও কেনাকাটা</a></div></dialog>''', CO_JS)

# ---- track ----
TRACK_JS = r'''
(function(){ const $ = id => document.getElementById(id);
  const ST = [["new", "অর্ডার পেয়েছি", "আমরা আপনার অর্ডার পেয়েছি"], ["confirmed", "নিশ্চিত হয়েছে", "কল করে নিশ্চিত করা হয়েছে"], ["packed", "প্যাক হয়েছে", "৩ স্তরের নিরাপদ packaging"], ["shipped", "পথে আছে", "Courier-এর হাতে দেওয়া হয়েছে"], ["done", "ডেলিভারি হয়েছে", "পণ্য পৌঁছে গেছে — ধন্যবাদ!"]];
  function show(id){ id = id.trim().toUpperCase(); if (!id) return; const all = MR.get("mrinmoy-admin:orders", []);
    let o = all.find(x => String(x.id).toUpperCase() === id); if (!o && id === "MR-DEMO") o = { id: "MR-DEMO", status: "shipped", t: Date.now() - 2 * 864e5, items: "২৪ পিস ডিনার সেট ×১", total: 7990 };
    $("tres").hidden = false;
    if (!o) { $("tres").innerHTML = '<p class="err">এই নম্বরে কোনো অর্ডার পাওয়া যায়নি। Demo-তে চেষ্টা করুন: MR-DEMO</p>'; return; }
    if (o.status === "cancel") { $("tres").innerHTML = `<div class="box"><h2></h2><p class="err">অর্ডারটা বাতিল করা হয়েছে। প্রশ্ন থাকলে কল করুন।</p></div>`; $("tres").querySelector("h2").textContent = o.id; return; }
    const k = Math.max(0, ST.findIndex(s => s[0] === o.status));
    $("tres").innerHTML = `<div class="box"><h2></h2><p style="margin:0;color:var(--muted)"></p><ol class="tl">${ST.map((s, i) => `<li class="${i < k ? "done" : i === k ? (k === ST.length - 1 ? "done" : "now") : ""}"><em>${i <= k ? "✓" : MR.bn(i + 1)}</em><div><b>${s[1]}</b><small>${s[2]}</small></div></li>`).join("")}</ol><p class="demo-tag">Admin panel-এ status বদলালে এখানে সাথে সাথে বদলায় (demo)।</p></div>`;
    $("tres").querySelector("h2").textContent = o.id + (o.total ? " · " + MR.tk(o.total) : ""); $("tres").querySelector("p").textContent = o.items || ""; }
  $("tf").addEventListener("submit", e => { e.preventDefault(); show($("tid").value); history.replaceState(null, "", "#" + $("tid").value.trim().toUpperCase()); });
  const h = decodeURIComponent(location.hash.slice(1)); if (h) { $("tid").value = h; show(h); }
  window.addEventListener("storage", () => { if ($("tid").value) show($("tid").value); });
})();'''
PAGES["track.html"] = ("অর্ডার ট্র্যাক", "Mrinmoy অর্ডার ট্র্যাক করুন — অর্ডার নম্বর দিয়ে দেখুন আপনার পণ্য কোথায়।",
 phero("অর্ডার ট্র্যাক", "অর্ডার <em>কোথায় আছে?</em>", "Checkout-এর পরে পাওয়া অর্ডার নম্বর লিখুন। Demo দেখতে লিখুন: MR-DEMO") + '''
<section style="padding-bottom:80px"><div class="wrap track">
  <form class="tform" id="tf"><label class="sr-only" for="tid">অর্ডার নম্বর</label><input id="tid" placeholder="যেমন MR-12345" autocomplete="off"><button class="btn btn-green" type="submit">ট্র্যাক করুন</button></form>
  <div id="tres" hidden style="margin-top:24px" aria-live="polite"></div>
</div></section>''', TRACK_JS)

# ---- gifts ----
GIFT_IDS = ["tea", "dinner", "cutlery", "mug", "glass", "terracotta"]
PAGES["gifts.html"] = ("Gift সেট", "বিয়ে, জন্মদিন, নতুন সংসার বা corporate উপহারের জন্য হাতে বানানো crockery gift সেট।",
 phero("Gift সেট", "উপহারে দিন <em>হাতের ছোঁয়া</em>", "বিয়ে, জন্মদিন, নতুন সংসার বা অফিসের উপহার — সুন্দর বাক্সে, হাতে লেখা কার্ডসহ।") + f'''
<section style="padding-bottom:30px"><div class="wrap split">
  <div class="reveal">{ph("gift2", "শুকনো ফুল আর kraft কাগজে মোড়া ৪টা মগসহ উপহারের বাক্স", 1400, 1045, lazy=False)}</div>
  <div class="reveal"><span class="eyebrow">উপহার সেবা</span><h2 class="h2">বাক্স, কার্ড আর <em>ফ্রি মোড়ক</em></h2>
    <ul style="color:var(--muted);padding-left:20px"><li>যেকোনো অর্ডারে ফ্রি gift wrap — checkout-এর নির্দেশনায় লিখুন</li><li>হাতে লেখা শুভেচ্ছা কার্ড</li><li>সরাসরি প্রাপকের ঠিকানায় পাঠাই, দামের কাগজ ছাড়া</li><li>Corporate gift (২০+): নাম লেখা কার্ড আর বিশেষ দাম</li></ul>
    <a class="btn btn-green" href="tel:+8801XXXXXXXXX" data-tel>Corporate gift-এর জন্য কল করুন</a></div>
</div></section>
<section class="sec"><div class="wrap">{head("উপহারের পছন্দ", "সবচেয়ে বেশি <em>উপহার দেওয়া হয়</em>")}<div class="grid">{"".join(card(PI[i]) for i in GIFT_IDS)}</div>
  <div class="center reveal" style="margin-top:20px"><p style="color:var(--muted)">৳২,০০০-এর বেশি উপহারে code <b>GIFT200</b> লিখুন — ৳২০০ ছাড়।</p></div></div></section>''')

# ---- about ----
PAGES["about.html"] = ("আমাদের গল্প", "Mrinmoy-এর গল্প — বাংলাদেশের কুমার আর কারিগরদের হাতে বানানো তৈজসপত্র, ন্যায্য মজুরিতে।",
 phero("আমাদের গল্প", "মাটি থেকে <em>আপনার টেবিলে</em>", "২০১৯ সালে ধামরাইয়ের এক কুমার পরিবারের সাথে শুরু (demo) — আজ ৪০+ কারিগর পরিবার।") + f'''
<section style="padding-bottom:40px"><div class="wrap split">
  <div class="reveal">{ph("about2", "মাটির ঘরের কর্মশালায় কুমারের চাকায় পাত্র গড়ছেন কারিগর", 1400, 1045, lazy=False)}</div>
  <div class="reveal"><span class="eyebrow">শুরুর কথা</span><h2 class="h2">হারিয়ে যাওয়া <em>কারুকাজ বাঁচাতে</em></h2>
    <p style="color:var(--muted)">শহরের দোকানে plastic আর আমদানি করা প্লেটের ভিড়ে আমাদের কুমারপাড়াগুলো হারিয়ে যাচ্ছিল। আমরা চেয়েছি তাঁদের কাজ আধুনিক ঘরে পৌঁছাক — সুন্দর নকশা, নিরাপদ glaze আর ন্যায্য দামে।</p>
    <p style="color:var(--muted)">প্রতিটা পণ্য কারিগরের হাতে বানানো, আমাদের টিম মান যাচাই করে, তারপর ৩ স্তরের packaging-এ আপনার কাছে পৌঁছায়।</p></div>
</div></section>
<section class="sec white"><div class="wrap">{head("সংখ্যায় Mrinmoy", "আমাদের <em>পথচলা</em>", "(Demo সংখ্যা)")}
  <div class="vals"><div class="vl reveal"><b style="font-size:32px;font-family:var(--serif)">৪০+</b><span>কারিগর পরিবার</span></div><div class="vl reveal"><b style="font-size:32px;font-family:var(--serif)">১৮,০০০+</b><span>ডেলিভারি হওয়া অর্ডার</span></div><div class="vl reveal"><b style="font-size:32px;font-family:var(--serif)">৬৪</b><span>জেলায় পৌঁছেছি</span></div><div class="vl reveal"><b style="font-size:32px;font-family:var(--serif)">৪.৮/৫</b><span>গড় rating</span></div></div></div></section>
<section class="sec"><div class="wrap">{head("আমাদের প্রতিশ্রুতি", "যা আমরা <em>কখনো বদলাই না</em>")}{VALS}</div></section>''')

# ---- contact ----
CONTACT_JS = r'''
(function(){ const $ = id => document.getElementById(id);
  $("m-send").addEventListener("click", () => { const n = $("m-name").value.trim(), p = $("m-phone").value.trim(), m = $("m-msg").value.trim();
    if (!n || !p || !m) { $("m-err").hidden = false; return; } $("m-err").hidden = true;
    MR.adminSave("mrinmoy-admin:msgs", { id: "MS-" + String(Date.now()).slice(-5), name: n, phone: p, topic: $("m-topic").value, msg: m });
    ["m-name", "m-phone", "m-msg"].forEach(x => $(x).value = ""); $("m-ok").hidden = false; });
})();'''
PAGES["contact.html"] = ("যোগাযোগ", "Mrinmoy-এর সাথে যোগাযোগ — ফোন, WhatsApp, ইমেইল বা showroom।",
 phero("যোগাযোগ", "কথা বলুন <em>আমাদের সাথে</em>", "অর্ডার, corporate gift বা যেকোনো প্রশ্ন — আমরা সাধারণত ১ ঘণ্টার মধ্যে উত্তর দিই।") + f'''
<section><div class="wrap cgrid">
  <div class="box reveal"><h2>বার্তা পাঠান</h2><form class="form" onsubmit="return false" novalidate>
    <div class="fld"><label for="m-name">নাম</label><input id="m-name" autocomplete="name"></div>
    <div class="fld"><label for="m-phone">মোবাইল নম্বর</label><input id="m-phone" type="tel" inputmode="tel" autocomplete="tel" placeholder="01XXXXXXXXX"></div>
    <div class="fld full"><label for="m-topic">বিষয়</label><select id="m-topic"><option>অর্ডার নিয়ে প্রশ্ন</option><option>Corporate / বিয়ের উপহার</option><option>ফেরত বা বদল</option><option>অন্য কিছু</option></select></div>
    <div class="fld full"><label for="m-msg">বার্তা</label><textarea id="m-msg"></textarea></div>
    <p class="err full" id="m-err" hidden>নাম, মোবাইল আর বার্তা লিখুন।</p>
    <button class="btn btn-green full" type="button" id="m-send">বার্তা পাঠান</button>
    <p class="full" id="m-ok" hidden style="margin:0;color:var(--ok);font-weight:700">ধন্যবাদ! শীঘ্রই উত্তর দেব। (demo — কোথাও পাঠানো হয়নি) <a href="admin.html#demo">🔐 Admin panel-এ দেখুন →</a></p></form></div>
  <div class="cinfo reveal">
    <div class="c"><i>{ic("phone", 22)}</i><div><b>অর্ডার করতে কল করুন</b><a href="tel:+8801XXXXXXXXX" data-tel data-phone>01XXX-XXXXXX</a></div></div>
    <div class="c"><i>{ic("wa", 22)}</i><div><b>WhatsApp</b><a href="#" data-wa>WhatsApp-এ মেসেজ দিন</a></div></div>
    <div class="c"><i>{ic("mail", 22)}</i><div><b>ইমেইল</b><a href="mailto:hello@mrinmoy.shop">hello@mrinmoy.shop</a></div></div>
    <div class="c"><i>{ic("pin", 22)}</i><div><b>Showroom</b><span>বাড়ি ২১, রোড ১১ (demo), বনানী, ঢাকা-১২১৩</span></div></div>
    <div class="c"><i>{ic("clock", 22)}</i><div><b>খোলা থাকে</b><span>প্রতিদিন সকাল ১০টা – রাত ৮টা</span></div></div>
  </div>
</div></section>''', CONTACT_JS)

# ---- faq / shipping / legal ----
PAGES["faq.html"] = ("প্রশ্নোত্তর", "Mrinmoy নিয়ে সাধারণ প্রশ্ন — ডেলিভারি, চার্জ, ভাঙা পণ্য, payment, ফেরত।",
 phero("প্রশ্নোত্তর", "সাধারণ <em>প্রশ্নোত্তর</em>", "উত্তর না পেলে কল করুন বা WhatsApp করুন।") + f'<section style="padding-bottom:80px"><div class="wrap">{faq_html(FAQ)}</div></section>')
NOTE = '<p class="note">Demo template — আসল website-এ দোকানের নিজের নীতি বসবে।</p>'
PAGES["shipping.html"] = ("Shipping ও Return", "Mrinmoy-এর ডেলিভারি চার্জ, সময়, ভাঙা পণ্য বদল আর ফেরতের নিয়ম।",
 phero("Shipping ও Return", "ডেলিভারি আর <em>ফেরতের নিয়ম</em>") + f'''
<section style="padding-bottom:80px"><div class="wrap prose">{NOTE}
<h2>ডেলিভারি চার্জ ও সময়</h2><p>ঢাকার ভেতরে ৳৮০ (১–২ দিন), ঢাকার বাইরে ৳১৫০ (২–৪ দিন)। ৳৩,০০০-এর বেশি কেনাকাটায় সারাদেশে ডেলিভারি ফ্রি।</p>
<h2>Packaging</h2><p>প্রতিটা পণ্য bubble wrap, কাগজ আর শক্ত বাক্সে — ৩ স্তরে।</p>
<h2>ভাঙা বা ভুল পণ্য</h2><p>ডেলিভারির সময় খুলে দেখুন। ভাঙা বা ভুল হলে ছবি তুলে ২৪ ঘণ্টার মধ্যে জানান — বিনা খরচে বদলে দেব।</p>
<h2>ফেরত</h2><p>ব্যবহার না করা, আসল বাক্সে থাকা পণ্য ৭ দিনের মধ্যে ফেরত দেওয়া যায়। টাকা ৩–৫ কর্মদিবসে bKash/Nagad বা ব্যাংকে ফেরত।</p>
<h2>যা ফেরত হয় না</h2><p>নাম লেখা বা অর্ডারে বানানো (custom) পণ্য, আর sale-এ কেনা পণ্য।</p></div></section>''')
PAGES["privacy.html"] = ("গোপনীয়তা নীতি", "Mrinmoy-এর গোপনীয়তা নীতি — কোন তথ্য নিই, কেন, কীভাবে রাখি।",
 phero("গোপনীয়তা নীতি", "গোপনীয়তা <em>নীতি</em>") + f'''
<section style="padding-bottom:80px"><div class="wrap prose">{NOTE}
<h2>১. কোন তথ্য নিই</h2><p>অর্ডারের জন্য নাম, মোবাইল, ঠিকানা; newsletter-এর জন্য ইমেইল; যোগাযোগ form-এ লেখা বার্তা।</p>
<h2>২. কেন নিই</h2><p>অর্ডার পৌঁছানো, নিশ্চিত করতে কল, আর আপনি চাইলে অফারের খবর পাঠাতে।</p>
<h2>৩. কার সাথে শেয়ার করি</h2><p>শুধু courier-এর সাথে ডেলিভারির জন্য দরকারি তথ্য। কখনো বিক্রি করি না।</p>
<h2>৪. Cart ও পছন্দের তালিকা</h2><p>আপনার browser-এই জমা থাকে, আমাদের server-এ যায় না।</p>
<h2>৫. আপনার অধিকার</h2><p>তথ্য দেখতে, ঠিক করতে বা মুছতে বলতে পারেন — <a href="contact.html">যোগাযোগ করুন</a>।</p></div></section>''')
PAGES["terms.html"] = ("শর্তাবলি", "Mrinmoy-এ কেনাকাটার শর্তাবলি — দাম, অর্ডার, payment, ডেলিভারি।",
 phero("শর্তাবলি", "কেনাকাটার <em>শর্তাবলি</em>") + f'''
<section style="padding-bottom:80px"><div class="wrap prose">{NOTE}
<h2>১. দাম</h2><p>সব দাম টাকায়, ভ্যাটসহ। অফার আর coupon-এর মেয়াদ সীমিত।</p>
<h2>২. অর্ডার নিশ্চিতকরণ</h2><p>কল বা SMS-এ নিশ্চিত হওয়ার পর অর্ডার প্রক্রিয়া শুরু হয়। স্টক না থাকলে জানিয়ে টাকা ফেরত দিই।</p>
<h2>৩. হাতে বানানো পণ্য</h2><p>রঙ আর মাপে সামান্য পার্থক্য স্বাভাবিক — এটা ত্রুটি নয়।</p>
<h2>৪. ডেলিভারি ও ফেরত</h2><p>দেখুন <a href="shipping.html">Shipping ও Return</a>।</p></div></section>''')

# ---------------- i18n ----------------
DP = SRC / "i18n.en.json"; BP = SRC / "i18n.blocks.json"
I18N_DICT = {k: v for k, v in json.loads(DP.read_text(encoding="utf-8")).items() if v} if DP.exists() else {}
I18N_BLOCKS = json.loads(BP.read_text(encoding="utf-8")) if BP.exists() else {}
I18N_RX = [
  [r"^✓ Cart-এ যোগ হয়েছে: (.+)$", "✓ Added to cart: $1"],
  [r"^আরও (\S+) কিনলে ডেলিভারি ফ্রি$", "Spend $1 more for free delivery"],
  [r"^(\S+)টা পণ্য$", "$1 products"],
  [r"^অর্ডার নিশ্চিত করুন · (\S+)$", "Place order · $1"],
  [r"^এই code-এর জন্য কমপক্ষে (\S+) কেনাকাটা লাগবে$", "This code needs a minimum spend of $1"],
  [r"^(.+) · ×(\S+)$", "$1 · ×$2"], [r"^×(\S+)$", "×$1"],
  [r"^(\S+) · (Cash on Delivery|bKash|Nagad)$", "$1 · $2"],
  [r"^(MR-\S+) · (\S+)$", "$1 · $2"],
  [r"^পছন্দের তালিকায় রাখুন: (.+)$", "Add to wishlist: $1"], [r"^পছন্দের তালিকা থেকে সরান: (.+)$", "Remove from wishlist: $1"],
  [r"^Cart-এ যোগ করুন: (.+)$", "Add to cart: $1"],
  [r"^\((\S+) রিভিউ, demo\)$", "($1 reviews, demo)"], [r"^· (\S+) রিভিউ \(demo\)$", "· $1 reviews (demo)"],
  [r"^(.+) \| Mrinmoy \(Demo\)$", "$1 | Mrinmoy (Demo)"],
  [r"^(.+?) — (.+) দাম (\S+)। Mrinmoy, Cash on Delivery।$", "$1 — $2 Price $3. Mrinmoy, Cash on Delivery."],
  [r"^মাত্র (\S+)টা বাকি — তাড়াতাড়ি করুন$", "Only $1 left — hurry"], [r"^(\S+)% ছাড়$", "$1% off"], [r"^-(\S+)%$", "-$1%"],
  [r"^(.+) · (.+)$", "$1 · $2"], [r"^(.+) ×(\S+)$", "$1 ×$2"],
  [r"^✓ (.+)$", "✓ $1"],
  [r"^ছবি (\S+)$", "Image $1"], [r"^(\S+) তারা$", "$1 stars"],
]
I18N_KIT = (ROOT / "templates" / "i18n" / "i18n.js").read_text(encoding="utf-8")
I18N_JS = "window.I18N = " + json.dumps({"key": "mrinmoy-lang", "dict": I18N_DICT, "rx": I18N_RX, "blocks": I18N_BLOCKS}, ensure_ascii=False).replace("</", "<\\/") + ";\n" + I18N_KIT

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
