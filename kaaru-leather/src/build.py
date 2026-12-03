"""Kaaru — হাতে বানানো চামড়ার ব্যাগ, e-commerce demo (multi-page). Reference: সাদা/ivory luxury handbag shop (বড় watermark, কালো বোতাম)।
ব্যবহার (repo root থেকে):  python3 demos/kaaru-leather/src/build.py
প্রতিটা পণ্যের আলাদা page (product-<id>.html); cart/wishlist/checkout localStorage-এ (demo)।
"""
import pathlib, subprocess, sys, html, json
SRC = pathlib.Path(__file__).resolve().parent
OUT = SRC.parent
ROOT = OUT.parent.parent
CSS = (SRC / "style.css").read_text(encoding="utf-8")
BRAND = "Kaaru"
BN = str.maketrans("0123456789", "০১২৩৪৫৬৭৮৯")
def bn(x): return str(x).translate(BN)
def tk(n): return "৳" + bn(f"{n:,}")

MARK = '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 9h14l-1.2 10.2a1.5 1.5 0 0 1-1.5 1.3H7.7a1.5 1.5 0 0 1-1.5-1.3z"/><path d="M8.5 9V7.5a3.5 3.5 0 0 1 7 0V9"/><path d="M9.5 13.5c1.6 1 3.4 1 5 0"/></svg>'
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
CATS = [("tote", "Tote ও বড় ব্যাগ", "tote"), ("shoulder", "কাঁধের ব্যাগ", "shoulder"), ("cross", "Crossbody ও Mini", "cross"),
        ("evening", "পার্টি ও Clutch", "clutch"), ("work", "কাজ ও ভ্রমণ", "backpack"), ("small", "ওয়ালেট ও ছোট জিনিস", "wallet")]
CN = {c: n for c, n, _ in CATS}
COLORS = {"Cognac": "#9A5B2E", "Black": "#1B1917", "Tan": "#C08A55", "Taupe": "#8E7F70", "Ivory": "#EFE6D6", "Dark Brown": "#4A2E1D", "Burgundy": "#6E1F2B", "Cream": "#E9DFCD", "Olive": "#5E6241"}
PRODUCTS = [
 dict(id="tote", img="tote", cat="tote", n="Everyday চামড়ার Tote", p=8950, o=10500, r=4.9, rc=142, stock=14, badge="বেস্ট সেলার", colors=["Cognac", "Black", "Taupe"], set=None,
      d="পুরো দিনের জন্য একটাই ব্যাগ — ল্যাপটপ, পানির বোতল আর দিনের সব জিনিস ধরে। শক্ত গড়ন, নরম full-grain চামড়া।",
      spec=["মাপ: ৩৮ × ২৯ × ১৪ সেমি", "উপাদান: full-grain গরুর চামড়া, cotton lining", "ভেতরে zip পকেট আর ল্যাপটপ sleeve (১৪″)", "হাতে সেলাই করা হাতল"]),
 dict(id="shoulder", img="shoulder", cat="shoulder", n="Crescent কাঁধের ব্যাগ", p=7500, o=None, r=4.8, rc=96, stock=9, badge="নতুন", colors=["Black", "Cognac"], set=None,
      d="অর্ধচন্দ্র আকারের নরম কাঁধের ব্যাগ — অফিস থেকে দাওয়াত, সব পোশাকে মানায়।",
      spec=["মাপ: ৩২ × ১৮ × ৯ সেমি", "উপাদান: নরম nappa চামড়া", "চুম্বকের বোতাম, ভেতরে ২টা পকেট", "কাঁধের strap ২৪ সেমি"]),
 dict(id="cross", img="cross", cat="cross", n="Mini Crossbody ব্যাগ", p=5900, o=6900, r=4.8, rc=118, stock=21, badge="-১৪%", colors=["Tan", "Black", "Olive"], set=None,
      d="ফোন, কার্ড আর চাবি — যা লাগে শুধু সেটুকু। হাত খালি রেখে বাইরে ঘোরার জন্য।",
      spec=["মাপ: ২১ × ১৪ × ৬ সেমি", "উপাদান: full-grain চামড়া", "লম্বা করা যায় এমন strap (১১০–১৩০ সেমি)", "পেছনে কার্ড পকেট"]),
 dict(id="bucket", img="bucket", cat="shoulder", n="Drawstring Bucket ব্যাগ", p=6800, o=None, r=4.7, rc=64, stock=7, badge=None, colors=["Taupe", "Cognac"], set=None,
      d="দড়ি টেনে বন্ধ করার bucket ব্যাগ — হালকা, গোল তলা, ভেতরে অনেক জায়গা।",
      spec=["মাপ: ২৬ × ২৪ × ১৬ সেমি", "উপাদান: নরম suede-finish চামড়া", "চামড়ার দড়ি, ছোট ভেতরের pouch", "কাঁধে বা crossbody দুইভাবে"]),
 dict(id="clutch", img="clutch", cat="evening", n="Evening Clutch", p=4500, o=5200, r=4.6, rc=38, stock=12, badge="উপহারের জন্য", colors=["Ivory", "Black"], set=None,
      d="বিয়ে আর দাওয়াতের জন্য ছোট clutch — সোনালি clasp, সাথে লুকানো chain strap।",
      spec=["মাপ: ২৪ × ১৩ × ৫ সেমি", "উপাদান: মসৃণ চামড়া, satin lining", "খুলে ফেলা যায় এমন chain strap", "উপহারের বাক্সে"]),
 dict(id="backpack", img="backpack", cat="work", n="City চামড়ার Backpack", p=9500, o=None, r=4.8, rc=57, stock=6, badge=None, colors=["Dark Brown", "Black"], set=None,
      d="অফিস আর ছোট ভ্রমণের backpack — ল্যাপটপ sleeve, পানি-প্রতিরোধী তলা আর পিঠে আরামের padding।",
      spec=["মাপ: ৪২ × ৩০ × ১৩ সেমি", "উপাদান: waxed চামড়া", "১৫″ ল্যাপটপ sleeve", "YKK zip"]),
 dict(id="laptop", img="laptop", cat="work", n="Work ল্যাপটপ ব্যাগ", p=10500, o=12000, r=4.9, rc=73, stock=8, badge="-১৩%", colors=["Black", "Cognac"], set=["১৪ ইঞ্চি", "১৬ ইঞ্চি"], sa=1000,
      d="Meeting-এ পরিচ্ছন্ন দেখাতে slim briefcase — ল্যাপটপ, ফাইল আর charger আলাদা ঘরে।",
      spec=["মাপ: ১৪″ বা ১৬″ ল্যাপটপ", "উপাদান: full-grain চামড়া, padded ভেতর", "খুলে ফেলা যায় এমন কাঁধের strap", "trolley-তে বসানোর strap"]),
 dict(id="wallet", img="wallet", cat="small", n="Long Zip ওয়ালেট", p=2950, o=None, r=4.7, rc=88, stock=30, badge=None, colors=["Burgundy", "Black", "Tan"], set=None,
      d="১২টা কার্ড, টাকা আর ফোন — সব এক zip ওয়ালেটে।",
      spec=["মাপ: ১৯ × ১০ সেমি", "১২টা কার্ড slot, coin পকেট", "উপাদান: full-grain চামড়া", "RFID-blocking lining"]),
 dict(id="card", img="card", cat="small", n="Slim কার্ড হোল্ডার", p=1250, o=None, r=4.8, rc=154, stock=45, badge="উপহারের জন্য", colors=["Tan", "Black", "Burgundy"], set=None,
      d="পকেটে রাখার পাতলা কার্ড হোল্ডার — ৬টা কার্ড আর ভাঁজ করা নোট।",
      spec=["মাপ: ১০.৫ × ৭.৫ সেমি", "৪টা slot + মাঝের পকেট", "উপাদান: veg-tan চামড়া", "নাম খোদাই করা যায় (৳৩০০, demo)"]),
 dict(id="belt", img="belt", cat="small", n="Classic চামড়ার বেল্ট", p=2200, o=None, r=4.6, rc=47, stock=26, badge=None, colors=["Dark Brown", "Black"], set=["৩২", "৩৪", "৩৬", "৩৮"],
      d="এক টুকরো চামড়ার মোটা বেল্ট — brass buckle, বছরের পর বছর চলে।",
      spec=["চওড়া: ৩.৫ সেমি", "উপাদান: full-grain চামড়া, brass buckle", "কোমরের মাপ ৩২–৩৮", "পাশ হাতে রং করা"]),
 dict(id="duffel", img="duffel", cat="work", n="Weekender Duffel", p=12500, o=14500, r=4.9, rc=31, stock=4, badge="-১৪%", colors=["Cognac"], set=None,
      d="২–৩ দিনের ভ্রমণের duffel — জুতার আলাদা ঘর আর কাঁধের padded strap।",
      spec=["মাপ: ৫০ × ২৮ × ২৫ সেমি (৪০ লিটার)", "উপাদান: waxed চামড়া, canvas lining", "আলাদা জুতার ঘর", "brass-এর পা তলায়"]),
 dict(id="hobo", img="hobo", cat="shoulder", n="Soft Hobo ব্যাগ", p=7200, o=None, r=4.7, rc=42, stock=0, badge=None, colors=["Cream"], set=None,
      d="নরম ঝুলে থাকা hobo ব্যাগ — হালকা, আরামদায়ক, সারাদিন কাঁধে রাখা যায়।",
      spec=["মাপ: ৩৬ × ৩০ × ১২ সেমি", "উপাদান: নরম nappa চামড়া", "ভেতরে zip পকেট", "চওড়া কাঁধের strap"]),
]
PI = {p["id"]: p for p in PRODUCTS}
ORDER_POP = ["tote", "cross", "card", "laptop", "shoulder", "wallet", "backpack", "bucket", "clutch", "duffel", "belt", "hobo"]
ORDER_NEW = ["shoulder", "bucket", "duffel", "clutch", "laptop", "backpack", "belt", "cross", "hobo", "card", "wallet", "tote"]

REVIEWS = [("চামড়ার গন্ধ আর সেলাই দেখেই বোঝা যায় যত্ন করে বানানো। এক বছর ধরে প্রতিদিন tote-টা ব্যবহার করছি।", "সাবরিনা, ধানমন্ডি", 5),
           ("বাবার জন্মদিনে ওয়ালেট আর বেল্ট দিয়েছি — বাক্স আর কার্ড দেখে বাবা খুব খুশি।", "তানভীর, রাজশাহী", 5),
           ("রং ছবির মতোই, ডেলিভারি দ্রুত। strap-টা আরেকটু লম্বা হলে ভালো হতো।", "নাদিয়া, উত্তরা", 4)]

FAQ = [("ডেলিভারি কত দিনে পাব?", "ঢাকার ভেতরে ১–২ দিন, ঢাকার বাইরে ২–৪ দিন। অর্ডার নিশ্চিত হলে SMS-এ tracking নম্বর পাঠাই।"),
       ("ডেলিভারি চার্জ কত?", "ঢাকার ভেতরে ৳৮০, বাইরে ৳১৫০। ৳৫,০০০-এর বেশি কেনাকাটায় ডেলিভারি ফ্রি।"),
       ("আসল চামড়া তো?", "হ্যাঁ — full-grain গরুর চামড়া, দেশের ট্যানারি থেকে (demo)। প্রতিটা ব্যাগের সাথে চামড়ার কার্ড দিই।"),
       ("কীভাবে payment করব?", "Cash on Delivery, bKash বা Nagad — যেটা সুবিধা।"),
       ("নাম খোদাই (monogram) করা যায়?", "যায় — ওয়ালেট, কার্ড হোল্ডার আর বেল্টে ৳৩০০-তে (demo)। checkout-এর নির্দেশনায় লিখুন।"),
       ("Warranty আছে?", "সেলাই আর hardware-এ ১ বছরের warranty (demo)। সমস্যা হলে বিনা খরচে মেরামত করে দিই।"),
       ("ফেরত দেওয়া যায়?", "ব্যবহার না করা পণ্য ৭ দিনের মধ্যে ফেরত দেওয়া যায়। বিস্তারিত Shipping ও Return page-এ।")]

# ---------------- layout ----------------
NAV = [("index.html", "হোম"), ("shop.html", "সব পণ্য"), ("gifts.html", "উপহার"), ("about.html", "Atelier"), ("care.html", "যত্নের নিয়ম"), ("contact.html", "যোগাযোগ")]

def header(cur):
    def a(h, l): return f'<a href="{h}"{" aria-current=\"page\"" if cur == h or (h == "shop.html" and cur.startswith("product-")) else ""}>{l}</a>'
    return f'''<div class="topbar">৳৫,০০০-এর বেশি কেনাকাটায় <b>ডেলিভারি ফ্রি</b> · অর্ডার করতে কল করুন: <a href="tel:+8801XXXXXXXXX" data-tel><b data-phone>01XXX-XXXXXX</b></a></div>
<header id="top"><div class="wrap nav">
  <a class="logo" href="index.html" aria-label="{BRAND} — হোম"><span class="mk" data-brand-logo>{MARK}</span><span><span data-brand-name>{BRAND}</span><small>LEATHER ATELIER</small></span></a>
  <nav class="menu" aria-label="প্রধান মেনু">{"".join(a(h, l) for h, l in NAV)}</nav>
  <form class="search" role="search" data-search><label class="sr-only" for="q-top">পণ্য খুঁজুন</label>{ic("search", 18)}<input id="q-top" type="search" placeholder="Tote, ওয়ালেট, বেল্ট…" autocomplete="off"></form>
  <div class="icons">
    <button class="langbtn" type="button" data-i18n-toggle data-i18n-skip lang="en" aria-label="View in English">EN</button>
    <a class="ib hide-xs" href="wishlist.html" aria-label="পছন্দের তালিকা">{ic("heart", 22)}<span class="n" data-wish-n></span></a>
    <button class="ib" type="button" data-open-cart aria-label="Cart খুলুন">{ic("bag", 22)}<span class="n" data-cart-n></span></button>
    <button class="ib burger" type="button" id="burger" aria-expanded="false" aria-controls="mnav" aria-label="মেনু খুলুন"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg></button>
  </div>
  <nav class="mnav" id="mnav" aria-label="মোবাইল মেনু"><form class="search" role="search" data-search><label class="sr-only" for="q-m">পণ্য খুঁজুন</label>{ic("search", 18)}<input id="q-m" type="search" placeholder="পণ্য খুঁজুন…" autocomplete="off"></form>{"".join(a(h, l) for h, l in NAV)}<a href="wishlist.html">পছন্দের তালিকা</a><a href="track.html">অর্ডার ট্র্যাক</a><a href="cart.html">Cart</a></nav>
</div></header>'''

SOCIAL = f'''<div class="social" aria-label="Social media">
  <a href="#" aria-label="Facebook"><svg width="20" height="20" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M13.5 21v-7.5h2.5l.4-3h-2.9V8.6c0-.9.3-1.5 1.5-1.5h1.5V4.4c-.3 0-1.2-.1-2.3-.1-2.3 0-3.8 1.4-3.8 3.9v2.3H7.9v3h2.5V21z"/></svg></a>
  <a href="#" aria-label="Instagram"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="currentColor"/></svg></a>
  <a href="#" aria-label="YouTube"><svg width="20" height="20" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M22 8.2a3 3 0 0 0-2.1-2.1C18 5.6 12 5.6 12 5.6s-6 0-7.9.5A3 3 0 0 0 2 8.2 31 31 0 0 0 1.6 12 31 31 0 0 0 2 15.8a3 3 0 0 0 2.1 2.1c1.9.5 7.9.5 7.9.5s6 0 7.9-.5a3 3 0 0 0 2.1-2.1 31 31 0 0 0 .4-3.8 31 31 0 0 0-.4-3.8zM10 15V9l5.2 3z"/></svg></a>
  <a href="#" data-wa aria-label="WhatsApp">{ic("wa", 20)}</a></div>'''

FOOT = f'''<footer class="ft"><div class="wrap">
  <div class="fnews"><div><h2>নতুন collection আর অফার আগে জানুন</h2><p>মাসে ২টা ইমেইল — নতুন collection, অফার আর চামড়ার যত্নের টিপস।</p></div>
    <form class="nf" id="nf" novalidate><label class="sr-only" for="nf-mail">আপনার ইমেইল</label><input id="nf-mail" type="email" autocomplete="email" placeholder="আপনার ইমেইল ঠিকানা"><button class="btn btn-clay" type="submit">Subscribe করুন</button></form></div>
  <div class="fgrid">
    <div><a class="logo" href="index.html"><span class="mk" data-brand-logo>{MARK}</span><span><span data-brand-name>{BRAND}</span><small>LEATHER ATELIER</small></span></a>
      <p style="margin:14px 0 0;max-width:330px">ঢাকার কারিগরের হাতে সেলাই করা full-grain চামড়ার ব্যাগ, ওয়ালেট আর বেল্ট — বছরের পর বছর ব্যবহারের জন্য।</p>
      <p style="margin:8px 0 0">📍 বাড়ি ৮, রোড ২৭ (demo), গুলশান-১, ঢাকা-১২১২</p>
      {SOCIAL}
      <div class="pay" aria-label="Payment মাধ্যম"><span class="cod">Cash on Delivery</span><span class="pl"><img src="img/pay-bkash.webp" alt="bKash" width="158" height="72" loading="lazy"></span><span class="pl"><img src="img/pay-nagad.webp" alt="Nagad" width="164" height="72" loading="lazy"></span><span class="pl"><img src="img/pay-visa.webp" alt="VISA" width="219" height="72" loading="lazy"></span><span class="pl"><img src="img/pay-mastercard.webp" alt="Mastercard" width="115" height="72" loading="lazy"></span></div></div>
    <div><h3>কেনাকাটা</h3><ul><li><a href="shop.html">সব পণ্য</a></li>{"".join(f'<li><a href="shop.html#cat-{c}">{n}</a></li>' for c, n, _ in CATS[:4])}<li><a href="gifts.html">উপহার</a></li></ul></div>
    <div><h3>সহায়তা</h3><ul><li><a href="track.html">অর্ডার ট্র্যাক করুন</a></li><li><a href="shipping.html">Shipping ও Return</a></li><li><a href="faq.html">প্রশ্নোত্তর</a></li><li><a href="care.html">চামড়ার যত্নের নিয়ম</a></li><li><a href="wishlist.html">পছন্দের তালিকা</a></li></ul></div>
    <div><h3>Kaaru</h3><ul><li><a href="about.html">Atelier — আমাদের গল্প</a></li><li><a href="contact.html">যোগাযোগ</a></li><li><a href="privacy.html">গোপনীয়তা নীতি</a></li><li><a href="terms.html">শর্তাবলি</a></li><li><a href="admin.html">Admin panel (demo)</a></li></ul></div>
  </div>
  <div class="copy"><span>© <span id="yr">২০২৬</span> <span data-brand-name>{BRAND}</span>। সর্বস্বত্ব সংরক্ষিত।</span><span>Designed &amp; developed by <a href="https://www.banglaai.io" target="_blank" rel="noopener" style="font-weight:600;text-decoration:underline">www.banglaai.io</a></span></div>
</div></footer>
<a class="fab" href="#" data-wa aria-label="WhatsApp-এ অর্ডার করুন">{ic("wa", 26)}</a>
<div class="drawer" id="drawer" aria-hidden="true" inert><div class="bg" data-close-cart></div>
  <aside class="pn" role="dialog" aria-modal="true" aria-labelledby="dr-t"><div class="dh"><h2 id="dr-t">আপনার Cart</h2><button class="ib" type="button" data-close-cart aria-label="Cart বন্ধ করুন">{ic("x", 20)}</button></div>
    <div class="ship-bar" id="shipbar"></div><div class="dl" id="dlist"></div>
    <div class="df"><div class="tot"><span>মোট</span><span id="dtot">৳০</span></div><a class="btn btn-green" href="checkout.html">Checkout করুন</a><a class="btn btn-line btn-sm" href="cart.html">পুরো Cart দেখুন</a></div></aside></div>
<div class="toast" id="toast" role="status" aria-live="polite"></div>'''

PJS = {p["id"]: {"n": p["n"], "p": p["p"], "o": p["o"], "img": p["img"], "cat": p["cat"], "stock": p["stock"], "colors": p["colors"], "set": p["set"], "sa": p.get("sa", 0)} for p in PRODUCTS}
BASE_JS = "const P=" + json.dumps(PJS, ensure_ascii=False) + ";" + r'''
const LIVE = (function(){ try { return JSON.parse(localStorage.getItem("kaaru-admin:live")) || null; } catch (e) { return null; } })();
if (LIVE) { (LIVE.added || []).forEach(a => { if (!P[a.id]) P[a.id] = { n: a.n, p: a.p, o: null, img: "new", cat: a.cat, stock: a.stock, colors: null, set: null, sa: 0, x: 1, hidden: !!a.hidden }; });
  Object.keys(LIVE.items || {}).forEach(id => { const p = P[id], o = LIVE.items[id]; if (!p) return; p.stock = o.left; if (o.price) p.p = o.price; p.hidden = !!o.hidden; p.vleft = o.vleft || null; }); }
(function(){
  const CONFIG = { phone: "01XXXXXXXXX", phoneShow: "01XXX-XXXXXX", whatsapp: "8801XXXXXXXXX", waText: "আসসালামু আলাইকুম, আমি Kaaru থেকে অর্ডার করতে চাই।" };
  const bn = n => String(n).replace(/\d/g, d => "০১২৩৪৫৬৭৮৯"[d]), tk = n => "৳" + bn(Math.round(n).toLocaleString("en-IN"));
  const get = (k, d) => { try { return JSON.parse(localStorage.getItem(k)) || d; } catch (e) { return d; } }, put = (k, v) => { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} };
  const adminSave = (key, rec) => { const a = get(key, []); a.unshift(Object.assign({ t: Date.now(), status: "new", mine: true }, rec)); put(key, a.slice(0, 200)); };
  const FREE = 5000;
  let tt; const toast = (m, html) => { const t = document.getElementById("toast"); if (html) t.innerHTML = html; else t.textContent = m; t.classList.add("show"); clearTimeout(tt); tt = setTimeout(() => t.classList.remove("show"), 3600); };
  const cart = () => get("kaaru-cart", []), wish = () => get("kaaru-wish", []);
  const vlabel = it => [it.c, it.s].filter(Boolean).join(" · ");
  const price = it => P[it.id].p + (it.s && P[it.id].set && P[it.id].set.indexOf(it.s) > 0 ? (P[it.id].sa || 0) * P[it.id].set.indexOf(it.s) : 0);
  const subtotal = () => cart().reduce((a, it) => a + price(it) * it.q, 0);
  function badges(){ const n = cart().reduce((a, b) => a + b.q, 0), w = wish().length;
    document.querySelectorAll("[data-cart-n]").forEach(e => { e.textContent = n ? bn(n) : ""; e.dataset.z = n ? "0" : "1"; });
    document.querySelectorAll("[data-wish-n]").forEach(e => { e.textContent = w ? bn(w) : ""; e.dataset.z = w ? "0" : "1"; });
    document.querySelectorAll("[data-wish]").forEach(b => { const on = wish().includes(b.dataset.wish); b.setAttribute("aria-pressed", String(on)); b.setAttribute("aria-label", (on ? "পছন্দের তালিকা থেকে সরান: " : "পছন্দের তালিকায় রাখুন: ") + P[b.dataset.wish].n); }); }
  function add(id, q, c, s){ const a = cart(); c = c || (P[id].colors || [])[0] || ""; s = s || (P[id].set || []).find(v => vOK(id, v)) || (P[id].set || [])[0] || "";
    if (P[id].hidden || P[id].stock <= 0 || !vOK(id, s)) { toast("দুঃখিত, এটা এখন স্টকে নেই"); return; }
    const f = a.find(x => x.id === id && x.c === c && x.s === s); if (f) f.q = Math.min(10, f.q + q); else a.push({ id, q, c, s }); put("kaaru-cart", a); badges(); drawer();
    toast("", `<span>✓ Cart-এ যোগ হয়েছে: ${P[id].n.replace(/</g, "&lt;")}</span><a href="#" data-open-cart>Cart দেখুন</a>`); }
  function setQ(i, q){ const a = cart(); if (q < 1) a.splice(i, 1); else a[i].q = Math.min(10, q); put("kaaru-cart", a); badges(); drawer(); document.dispatchEvent(new Event("cart")); }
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
    const w = t.closest("[data-wish]"); if (w) { e.preventDefault(); const a = wish(), id = w.dataset.wish, i = a.indexOf(id); if (i < 0) a.push(id); else a.splice(i, 1); put("kaaru-wish", a); badges(); toast(i < 0 ? "♥ পছন্দের তালিকায় রাখা হলো" : "পছন্দের তালিকা থেকে সরানো হলো"); document.dispatchEvent(new Event("wish")); return; }
    if (t.closest("[data-open-cart]")) { e.preventDefault(); openCart(); return; }
    if (t.closest("[data-close-cart]")) { closeCart(); return; }
    const q = t.closest("[data-q]"); if (q) { const i = +q.dataset.q; setQ(i, cart()[i].q + +q.dataset.d); return; }
    const rm = t.closest("[data-rm]"); if (rm) { setQ(+rm.dataset.rm, 0); return; } });
  document.addEventListener("keydown", e => { if (e.key === "Escape" && dr.classList.contains("open")) closeCart(); });
  document.querySelectorAll("[data-search]").forEach(f => f.addEventListener("submit", e => { e.preventDefault(); const v = f.querySelector("input").value.trim(); try { sessionStorage.setItem("kaaru-q", v); } catch (x) {} location.href = "shop.html"; }));

  // ---- stock v4: admin-এর স্টক website-এ ----
  const vOK = (id, s) => { const p = P[id]; return !(p.vleft && s && p.vleft[s] != null && p.vleft[s] <= 0); };
  function liveSold(a){ try { const L = JSON.parse(localStorage.getItem("kaaru-admin:live")); if (!L) return;
    a.forEach(it => { const o = L.items && L.items[it.id], n = (L.added || []).find(x => x.id === it.id);
      if (o) { o.left = Math.max(0, o.left - it.q); if (o.vleft && it.s && o.vleft[it.s] != null) o.vleft[it.s] = Math.max(0, o.vleft[it.s] - it.q); }
      if (n) n.stock = Math.max(0, n.stock - it.q); });
    localStorage.setItem("kaaru-admin:live", JSON.stringify(L)); } catch (e) {} }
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
    if (!/^\S+@\S+\.\S+$/.test(v)) { toast("সঠিক ইমেইল ঠিকানা দিন"); m.focus(); return; } adminSave("kaaru-admin:subs", { id: "NL-" + String(Date.now()).slice(-5), email: v }); m.value = ""; toast("ধন্যবাদ! Subscribe হয়েছে (demo — কোথাও পাঠানো হয়নি)"); });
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
  <div class="vl reveal"><i>{ic("hand", 24)}</i><b>হাতে সেলাই</b><span>একজন কারিগর, একটা ব্যাগ — শুরু থেকে শেষ</span></div>
  <div class="vl reveal"><i>{ic("shield", 24)}</i><b>১ বছরের warranty</b><span>সেলাই আর hardware-এ (demo)</span></div>
  <div class="vl reveal"><i>{ic("truck", 24)}</i><b>সারাদেশে ডেলিভারি</b><span>ঢাকায় ১–২ দিন, বাইরে ২–৪ দিন</span></div>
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
<meta name="theme-color" content="#1B1917">
<link rel="icon" href="data:,">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;0,600;1,500;1,600&family=Noto+Sans+Bengali:wght@400;500;600;700&family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap" rel="stylesheet">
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
SIG = [PI[i] for i in ["tote", "cross", "laptop", "shoulder"]]
# ---- home ----
PAGES["index.html"] = ("হাতে বানানো চামড়ার ব্যাগ — Leather Shop", "Kaaru — ঢাকার কারিগরের হাতে সেলাই করা full-grain চামড়ার tote, কাঁধের ব্যাগ, ওয়ালেট আর বেল্ট। সারাদেশে ডেলিভারি, Cash on Delivery।", f'''
<section class="hero"><div class="wrap"><span class="wm" aria-hidden="true">KAARU</span>
  <div><span class="eyebrow">হাতে সেলাই · Full-grain চামড়া</span>
    <h1>প্রতিদিনের <em>বিলাসিতা</em></h1>
    <p class="lead">একটা ভালো ব্যাগ বছরের পর বছর সঙ্গী হয়। ঢাকার atelier-এ একজন কারিগরের হাতে শুরু থেকে শেষ পর্যন্ত সেলাই করা — দিনের পর দিন আরও সুন্দর হয়।</p>
    <div class="row"><a class="btn btn-green" href="shop.html">এখনই কিনুন →</a><a class="btn btn-line" href="about.html">Atelier দেখুন</a></div>
    <div class="perks"><span><i>{ic("truck", 18)}</i>৳৫,০০০+ ফ্রি ডেলিভারি</span><span><i>{ic("shield", 18)}</i>১ বছরের warranty</span><span><i>{ic("hand", 18)}</i>হাতে সেলাই</span></div></div>
  <div class="hv">{ph("hero", "Cream লিনেন পোশাকে একজন নারী কাঁধে cognac রঙের চামড়ার tote নিয়ে দাঁড়িয়ে", 1400, 763, lazy=False)}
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
<section class="sec white"><div class="wrap">{head("ক্রেতাদের কথা", "তাঁরা <em>কী বলছেন</em>", "Demo — কাল্পনিক রিভিউ; আসল website-এ ক্রেতাদের আসল রিভিউ বসবে।")}{QUOTES}</div></section>''')

# ---- shop (All Products) ----
SHOP_JS = r'''
(function(){ const $ = id => document.getElementById(id), g = $("pgrid"), cards = [...g.querySelectorAll(".pc")];
  let cat = "all", max = +$("pmax").max, sort = "pop", q = "";
  try { q = sessionStorage.getItem("kaaru-q") || ""; sessionStorage.removeItem("kaaru-q"); } catch (e) {}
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
MAXP = 13000
PAGES["shop.html"] = ("সব পণ্য", "Kaaru-এর সব পণ্য — tote, কাঁধের ব্যাগ, crossbody, clutch, backpack, ওয়ালেট আর বেল্ট। ধরন, দাম আর জনপ্রিয়তা অনুযায়ী খুঁজুন।", f'''
<section class="shop-head"><div class="wrap"><ol class="crumb"><li><a href="index.html">হোম</a></li><li aria-current="page">সব পণ্য</li></ol><h1>সব পণ্য</h1><p>হাতে সেলাই করা full-grain চামড়ার ব্যাগ আর ছোট জিনিস — অফিস, দাওয়াত, ভ্রমণ আর উপহারের জন্য।</p></div></section>
<section style="padding-bottom:70px"><div class="wrap">
  <div class="chips" id="chips" role="group" aria-label="Category"><button class="chip" type="button" data-c="all" aria-pressed="true">সব</button>{"".join(f'<button class="chip" type="button" data-c="{c}" aria-pressed="false">{n}</button>' for c, n, _ in CATS)}</div>
  <h2 class="sr-only">পণ্যের তালিকা</h2><div class="toolbar"><div class="tl"><span class="count" id="pcount" aria-live="polite"></span><label class="range" for="pmax">সর্বোচ্চ দাম <input type="range" id="pmax" min="1000" max="{MAXP}" step="500" value="{MAXP}"> <span id="o-max"></span></label></div>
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
        sw += '<div class="opt"><b>মাপ</b><div class="sw" role="group" aria-label="মাপ">' + "".join(f'<button type="button" data-set="{s}" aria-pressed="{str(i == 0).lower()}">{s}</button>' for i, s in enumerate(p["set"])) + '</div></div>'
    st = p["stock"]
    stock = '<p class="stock" style="color:var(--bad)">স্টক শেষ — শীঘ্রই আসছে। কল করে আগাম বুক করতে পারেন।</p>' if st == 0 else (f'<p class="stock low">মাত্র {bn(st)}টা বাকি — তাড়াতাড়ি করুন</p>' if st < 10 else f'<p class="stock ok">✓ স্টকে আছে</p>')
    buy = f'<div class="buy"><div class="qty" aria-label="পরিমাণ"><button type="button" id="pm" aria-label="কমান">−</button><span id="pq" aria-live="polite">১</span><button type="button" id="pp" aria-label="বাড়ান">+</button></div><button class="btn btn-green" type="button" id="padd"{" disabled" if st == 0 else ""}>Cart-এ যোগ করুন</button><button class="btn btn-clay" type="button" id="pbuy"{" disabled" if st == 0 else ""}>এখনই কিনুন</button><button class="ib" type="button" data-wish="{p["id"]}" aria-pressed="false" aria-label="পছন্দের তালিকায় রাখুন" style="border:1.5px solid var(--line);width:50px;height:50px">{ic("heart", 22)}</button></div>'
    PAGES[f'product-{p["id"]}.html'] = (p["n"], f'{p["n"]} — {p["d"]} দাম {tk(p["p"])}। Kaaru, Cash on Delivery।', f'''
<section><div class="wrap"><ol class="crumb left" style="padding-top:24px"><li><a href="index.html">হোম</a></li><li><a href="shop.html">সব পণ্য</a></li><li><a href="shop.html#cat-{p["cat"]}">{CN[p["cat"]]}</a></li><li aria-current="page">{p["n"]}</li></ol>
<div class="pp">
  <div class="gal">{ph(p["img"], p["n"], lazy=False).replace('class="ph"', 'class="ph main"', 1)}
    <div class="thumbs" role="group" aria-label="ছবি">{"".join(f'<button type="button" data-z="{z}" data-o="{o}" aria-pressed="{str(i == 0).lower()}" aria-label="ছবি {bn(i + 1)}"><div class="ph" style="--z:{z};--o:{o}"><img src="img/{p["img"]}.webp" alt="" width="200" height="200" loading="lazy"></div></button>' for i, (z, o) in enumerate(VIEWS))}</div></div>
  <div class="pinfo"><span class="eyebrow">{CN[p["cat"]]}</span><h1>{p["n"]}</h1>
    <span class="rate"><b>{stars(p["r"])} {bn(p["r"])}</b> · {bn(p["rc"])} রিভিউ (demo)</span>
    <p class="price" id="pprice" style="margin:14px 0 0">{tk(p["p"])}{f"<s>{tk(p['o'])}</s><span class='save'>{bn(save)}% ছাড়</span>" if p["o"] else ""}</p>
    <p class="desc">{p["d"]}</p>{sw}{buy}{stock}
    <div class="fe"><div><i>{ic("truck", 20)}</i>ঢাকায় ১–২ দিন, বাইরে ২–৪ দিন</div><div><i>{ic("shield", 20)}</i>১ বছরের warranty (demo)</div><div><i>{ic("return", 20)}</i>৭ দিনে সহজ ফেরত</div></div>
    <p style="margin:16px 0 0;font-weight:600">অর্ডার করতে কল করুন: <a href="tel:+8801XXXXXXXXX" data-tel data-phone>01XXX-XXXXXX</a></p>
    <div class="details"><details open><summary>বিস্তারিত</summary><ul>{"".join(f"<li>{x}</li>" for x in p["spec"])}</ul></details>
      <details><summary>যত্ন নেওয়ার নিয়ম</summary><p>নরম শুকনো কাপড়ে মুছুন, পানিতে ভেজাবেন না। ৩–৪ মাসে একবার leather conditioner দিন। ব্যবহার না করলে dust bag-এ, কাগজ ভরে রাখুন। <a href="care.html">বিস্তারিত</a></p></details>
      <details><summary>ডেলিভারি ও ফেরত</summary><p>ঢাকার ভেতরে ৳৮০, বাইরে ৳১৫০ — ৳৫,০০০-এর বেশি হলে ফ্রি। ব্যবহার না করা পণ্য ৭ দিনে ফেরত। <a href="shipping.html">বিস্তারিত</a></p></details></div>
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
PAGES["cart.html"] = ("Cart", "আপনার Kaaru Cart — পরিমাণ বদলান, তারপর checkout করুন।",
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
PAGES["wishlist.html"] = ("পছন্দের তালিকা", "আপনার পছন্দের Kaaru পণ্যগুলো এক জায়গায়।",
 phero("পছন্দের তালিকা", "আপনার <em>পছন্দের তালিকা</em>", "♡ চাপলে পণ্য এখানে জমা থাকে — পরে কিনতে পারবেন।") + '''
<section style="padding-bottom:70px"><div class="wrap"><div class="grid" id="wgrid"></div>
  <div class="empty" id="wempty" hidden><p>এখনো কিছু রাখেননি। পণ্যের ছবির কোণের ♡ চাপুন।</p><a class="btn btn-green btn-sm" href="shop.html">পণ্য দেখুন</a></div></div></section>''', WISH_JS)

# ---- checkout ----
CO_JS = r'''
(function(){ const $ = id => document.getElementById(id); let step = 1, coupon = null;
  const CP = { KAARU10: { t: "p", v: 10, min: 0, l: "প্রথম অর্ডারে ১০% ছাড়" }, GIFT500: { t: "f", v: 500, min: 5000, l: "৳৫,০০০+ কেনাকাটায় ৳৫০০ ছাড়" } };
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
    if (!c) { coupon = null; $("cpmsg").textContent = "এই code কাজ করছে না। চেষ্টা করুন: KAARU10"; $("cpmsg").style.color = "var(--bad)"; }
    else if (MR.subtotal() < c.min) { coupon = null; $("cpmsg").textContent = "এই code-এর জন্য কমপক্ষে " + MR.tk(c.min) + " কেনাকাটা লাগবে"; $("cpmsg").style.color = "var(--bad)"; }
    else { coupon = v; $("cpmsg").textContent = "✓ " + c.l; $("cpmsg").style.color = "var(--ok)"; } sum(); });
  $("place").addEventListener("click", () => { const a = MR.cart(); if (!a.length) return; const c = calc(), id = "KR-" + String(Date.now()).slice(-5);
    const items = a.map(it => MR.P[it.id].n + (MR.vlabel(it) ? " (" + MR.vlabel(it) + ")" : "") + " ×" + MR.bn(it.q)).join(", ");
    const pm = { COD: "Cash on Delivery", bKash: "bKash", Nagad: "Nagad", Card: "Card" }[pay()];
    MR.adminSave("kaaru-admin:orders", { id, name: $("c-name").value.trim(), phone: $("c-phone").value.trim(), area: area() === "in" ? "ঢাকার ভেতরে" : "ঢাকার বাইরে", address: $("c-addr").value.trim(), note: $("c-note").value.trim(), items, itemsArr: a.map(it => [MR.P[it.id].n, it.q, it.s || ""]), sub: c.s, disc: c.d, ship: c.sh, total: c.t, pay: pm, coupon: coupon || "—" }); MR.liveSold(a);
    MR.put("kaaru-cart", []); MR.badges(); $("ok-id").textContent = id; $("ok-tot").textContent = MR.tk(c.t) + " · " + pm; $("ok-track").href = "track.html#" + id;
    const d = $("ok"); d.showModal ? d.showModal() : d.setAttribute("open", ""); sum(); });
  document.addEventListener("cart", sum); sum();
})();'''
PAGES["checkout.html"] = ("Checkout", "Kaaru checkout — ঠিকানা দিন, Cash on Delivery / bKash / Nagad বাছাই করুন।",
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
      <div class="fld full"><label for="c-note">বিশেষ নির্দেশনা <span style="font-weight:400;color:var(--muted)">(ঐচ্ছিক)</span></label><input id="c-note" placeholder="যেমন: উপহারের বাক্সে দিন, ওয়ালেটে নাম খোদাই: RAFI"></div>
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
  const ST = [["new", "অর্ডার পেয়েছি", "আমরা আপনার অর্ডার পেয়েছি"], ["confirmed", "নিশ্চিত হয়েছে", "কল করে নিশ্চিত করা হয়েছে"], ["packed", "প্যাক হয়েছে", "dust bag আর উপহারের বাক্সে"], ["shipped", "পথে আছে", "Courier-এর হাতে দেওয়া হয়েছে"], ["done", "ডেলিভারি হয়েছে", "পণ্য পৌঁছে গেছে — ধন্যবাদ!"]];
  function show(id){ id = id.trim().toUpperCase(); if (!id) return; const all = MR.get("kaaru-admin:orders", []);
    let o = all.find(x => String(x.id).toUpperCase() === id); if (!o && id === "KR-DEMO") o = { id: "KR-DEMO", status: "shipped", t: Date.now() - 2 * 864e5, items: "Everyday চামড়ার Tote (Cognac) ×১", total: 8950 };
    $("tres").hidden = false;
    if (!o) { $("tres").innerHTML = '<p class="err">এই নম্বরে কোনো অর্ডার পাওয়া যায়নি। Demo-তে চেষ্টা করুন: KR-DEMO</p>'; return; }
    if (o.status === "cancel") { $("tres").innerHTML = `<div class="box"><h2></h2><p class="err">অর্ডারটা বাতিল করা হয়েছে। প্রশ্ন থাকলে কল করুন।</p></div>`; $("tres").querySelector("h2").textContent = o.id; return; }
    const k = Math.max(0, ST.findIndex(s => s[0] === o.status));
    $("tres").innerHTML = `<div class="box"><h2></h2><p style="margin:0;color:var(--muted)"></p><ol class="tl">${ST.map((s, i) => `<li class="${i < k ? "done" : i === k ? (k === ST.length - 1 ? "done" : "now") : ""}"><em>${i <= k ? "✓" : MR.bn(i + 1)}</em><div><b>${s[1]}</b><small>${s[2]}</small></div></li>`).join("")}</ol><p class="demo-tag">Admin panel-এ status বদলালে এখানে সাথে সাথে বদলায় (demo)।</p></div>`;
    $("tres").querySelector("h2").textContent = o.id + (o.total ? " · " + MR.tk(o.total) : ""); $("tres").querySelector("p").textContent = o.items || ""; }
  $("tf").addEventListener("submit", e => { e.preventDefault(); show($("tid").value); history.replaceState(null, "", "#" + $("tid").value.trim().toUpperCase()); });
  const h = decodeURIComponent(location.hash.slice(1)); if (h) { $("tid").value = h; show(h); }
  window.addEventListener("storage", () => { if ($("tid").value) show($("tid").value); });
})();'''
PAGES["track.html"] = ("অর্ডার ট্র্যাক", "Kaaru অর্ডার ট্র্যাক করুন — অর্ডার নম্বর দিয়ে দেখুন আপনার পণ্য কোথায়।",
 phero("অর্ডার ট্র্যাক", "অর্ডার <em>কোথায় আছে?</em>", "Checkout-এর পরে পাওয়া অর্ডার নম্বর লিখুন। Demo দেখতে লিখুন: KR-DEMO") + '''
<section style="padding-bottom:80px"><div class="wrap track">
  <form class="tform" id="tf"><label class="sr-only" for="tid">অর্ডার নম্বর</label><input id="tid" placeholder="যেমন KR-12345" autocomplete="off"><button class="btn btn-green" type="submit">ট্র্যাক করুন</button></form>
  <div id="tres" hidden style="margin-top:24px" aria-live="polite"></div>
</div></section>''', TRACK_JS)

# ---- gifts ----
GIFT_IDS = ["wallet", "card", "belt", "clutch", "cross", "tote"]
PAGES["gifts.html"] = ("উপহার", "জন্মদিন, বিয়ে, ঈদ বা corporate উপহারের জন্য হাতে বানানো চামড়ার ব্যাগ, ওয়ালেট আর বেল্ট — নাম খোদাইসহ।",
 phero("উপহার", "উপহারে দিন <em>যা টিকে থাকে</em>", "জন্মদিন, বিয়ে, ঈদ বা অফিসের উপহার — উপহারের বাক্সে, হাতে লেখা কার্ড আর নাম খোদাইসহ।") + f'''
<section style="padding-bottom:30px"><div class="wrap split">
  <div class="reveal">{ph("gift", "টিস্যু পেপার আর শুকনো ফুলসহ kraft উপহারের বাক্সে চামড়ার ব্যাগ", 1400, 1050, lazy=False)}</div>
  <div class="reveal"><span class="eyebrow">উপহার সেবা</span><h2 class="h2">বাক্স, কার্ড আর <em>নাম খোদাই</em></h2>
    <ul style="color:var(--muted);padding-left:20px"><li>প্রতিটা অর্ডারে ফ্রি উপহারের বাক্স আর dust bag</li><li>ওয়ালেট, কার্ড হোল্ডার আর বেল্টে নাম খোদাই — ৳৩০০ (demo)</li><li>হাতে লেখা শুভেচ্ছা কার্ড, দামের কাগজ ছাড়া প্রাপকের ঠিকানায়</li><li>Corporate gift (২০+): company logo খোদাই আর বিশেষ দাম</li></ul>
    <a class="btn btn-green" href="tel:+8801XXXXXXXXX" data-tel>Corporate gift-এর জন্য কল করুন</a></div>
</div></section>
<section class="sec"><div class="wrap">{head("উপহারের পছন্দ", "সবচেয়ে বেশি <em>উপহার দেওয়া হয়</em>")}<div class="grid">{"".join(card(PI[i]) for i in GIFT_IDS)}</div>
  <div class="center reveal" style="margin-top:20px"><p style="color:var(--muted)">৳৫,০০০-এর বেশি উপহারে code <b>GIFT500</b> লিখুন — ৳৫০০ ছাড়।</p></div></div></section>''')

# ---- about ----
PAGES["about.html"] = ("Atelier — আমাদের গল্প", "Kaaru-এর গল্প — ঢাকার ছোট atelier, যেখানে একজন কারিগর একটা ব্যাগ শুরু থেকে শেষ পর্যন্ত হাতে সেলাই করেন।",
 phero("Atelier", "চামড়া থেকে <em>আপনার হাতে</em>", "২০১৮ সালে হাজারীবাগের দুইজন কারিগর নিয়ে শুরু (demo) — আজ ২৪ জনের atelier।") + f'''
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
<section class="sec white"><div class="wrap">{head("আমাদের প্রতিশ্রুতি", "যা আমরা <em>কখনো বদলাই না</em>")}{VALS}</div></section>''')

# ---- care ----
PAGES["care.html"] = ("চামড়ার যত্নের নিয়ম", "Kaaru চামড়ার ব্যাগ, ওয়ালেট আর বেল্টের যত্ন — পরিষ্কার, conditioner, বৃষ্টি, রাখার নিয়ম আর মেরামত।",
 phero("যত্নের নিয়ম", "চামড়ার <em>যত্নের নিয়ম</em>", "একটু যত্নে চামড়া বছরের পর বছর নতুনের মতো থাকে — আর সময়ের সাথে আরও সুন্দর হয়।") + f'''
<section style="padding-bottom:30px"><div class="wrap split">
  <div class="reveal">{ph("flat", "লিনেনের উপর চামড়ার ওয়ালেট, কার্ড হোল্ডার, বেল্ট আর চাবি", 1000, 1000, lazy=False)}</div>
  <div class="reveal prose" style="padding:0"><h2>প্রতিদিন</h2><p>নরম শুকনো কাপড়ে ধুলা মুছুন। কলমের দাগ বা তেল লাগলে সাথে সাথে শুকনো কাপড়ে চাপ দিন — ঘষবেন না।</p>
    <h2>প্রতি ৩–৪ মাসে</h2><p>অল্প leather conditioner কাপড়ে নিয়ে গোল করে লাগান, ১ ঘণ্টা শুকাতে দিন, তারপর মুছে পালিশ করুন।</p>
    <h2>বৃষ্টিতে ভিজলে</h2><p>কাপড়ে পানি শুষে নিন, ভেতরে কাগজ ভরে ঘরের বাতাসে শুকান। রোদ, hair dryer বা heater-এ দেবেন না।</p></div>
</div></section>
<section class="sec"><div class="wrap">{head("রাখার নিয়ম", "ব্যবহার না করলে <em>কীভাবে রাখবেন</em>")}
  <div class="vals"><div class="vl reveal"><i>{ic("box", 24)}</i><b>Dust bag-এ</b><span>প্লাস্টিকে নয় — চামড়ার নিঃশ্বাস লাগে</span></div><div class="vl reveal"><i>{ic("leaf", 24)}</i><b>ভেতরে কাগজ</b><span>আকার ঠিক থাকে, ভাঁজ পড়ে না</span></div><div class="vl reveal"><i>{ic("clock", 24)}</i><b>শুকনো জায়গায়</b><span>স্যাঁতসেঁতে আলমারিতে ছাতা পড়ে</span></div><div class="vl reveal"><i>{ic("hand", 24)}</i><b>ঝুলিয়ে নয়</b><span>লম্বা সময় ঝুলালে হাতল টেনে যায়</span></div></div></div></section>
<section class="sec white"><div class="wrap center reveal"><h2 class="h2">মেরামত <em>লাগবে?</em></h2><p class="sub">Kaaru-এর যেকোনো ব্যাগের সেলাই আর hardware ১ বছর বিনা খরচে মেরামত করি (demo)। পরে লাগলেও কম খরচে।</p><a class="btn btn-green" href="contact.html">মেরামতের জন্য যোগাযোগ করুন</a></div></section>''')

# ---- contact ----
CONTACT_JS = r'''
(function(){ const $ = id => document.getElementById(id);
  $("m-send").addEventListener("click", () => { const n = $("m-name").value.trim(), p = $("m-phone").value.trim(), m = $("m-msg").value.trim();
    if (!n || !p || !m) { $("m-err").hidden = false; return; } $("m-err").hidden = true;
    MR.adminSave("kaaru-admin:msgs", { id: "MS-" + String(Date.now()).slice(-5), name: n, phone: p, topic: $("m-topic").value, msg: m });
    ["m-name", "m-phone", "m-msg"].forEach(x => $(x).value = ""); $("m-ok").hidden = false; });
})();'''
PAGES["contact.html"] = ("যোগাযোগ", "Kaaru-এর সাথে যোগাযোগ — ফোন, WhatsApp, ইমেইল বা atelier showroom।",
 phero("যোগাযোগ", "কথা বলুন <em>আমাদের সাথে</em>", "অর্ডার, নাম খোদাই, মেরামত বা corporate gift — আমরা সাধারণত ১ ঘণ্টার মধ্যে উত্তর দিই।") + f'''
<section><div class="wrap cgrid">
  <div class="box reveal"><h2>বার্তা পাঠান</h2><form class="form" onsubmit="return false" novalidate>
    <div class="fld"><label for="m-name">নাম</label><input id="m-name" autocomplete="name"></div>
    <div class="fld"><label for="m-phone">মোবাইল নম্বর</label><input id="m-phone" type="tel" inputmode="tel" autocomplete="tel" placeholder="01XXXXXXXXX"></div>
    <div class="fld full"><label for="m-topic">বিষয়</label><select id="m-topic"><option>অর্ডার নিয়ে প্রশ্ন</option><option>নাম খোদাই / custom</option><option>মেরামত</option><option>Corporate উপহার</option><option>ফেরত বা বদল</option><option>অন্য কিছু</option></select></div>
    <div class="fld full"><label for="m-msg">বার্তা</label><textarea id="m-msg"></textarea></div>
    <p class="err full" id="m-err" hidden>নাম, মোবাইল আর বার্তা লিখুন।</p>
    <button class="btn btn-green full" type="button" id="m-send">বার্তা পাঠান</button>
    <p class="full" id="m-ok" hidden style="margin:0;color:var(--ok);font-weight:700">ধন্যবাদ! শীঘ্রই উত্তর দেব। (demo — কোথাও পাঠানো হয়নি) <a href="admin.html#demo">🔐 Admin panel-এ দেখুন →</a></p></form></div>
  <div class="cinfo reveal">
    <div class="c"><i>{ic("phone", 22)}</i><div><b>অর্ডার করতে কল করুন</b><a href="tel:+8801XXXXXXXXX" data-tel data-phone>01XXX-XXXXXX</a></div></div>
    <div class="c"><i>{ic("wa", 22)}</i><div><b>WhatsApp</b><a href="#" data-wa>WhatsApp-এ মেসেজ দিন</a></div></div>
    <div class="c"><i>{ic("mail", 22)}</i><div><b>ইমেইল</b><a href="mailto:hello@kaaru.shop">hello@kaaru.shop</a></div></div>
    <div class="c"><i>{ic("pin", 22)}</i><div><b>Atelier showroom</b><span>বাড়ি ৮, রোড ২৭ (demo), গুলশান-১, ঢাকা-১২১২</span></div></div>
    <div class="c"><i>{ic("clock", 22)}</i><div><b>খোলা থাকে</b><span>প্রতিদিন সকাল ১০টা – রাত ৮টা</span></div></div>
  </div>
</div></section>''', CONTACT_JS)

# ---- faq / shipping / legal ----
PAGES["faq.html"] = ("প্রশ্নোত্তর", "Kaaru নিয়ে সাধারণ প্রশ্ন — ডেলিভারি, চামড়া, payment, নাম খোদাই, warranty, ফেরত।",
 phero("প্রশ্নোত্তর", "সাধারণ <em>প্রশ্নোত্তর</em>", "উত্তর না পেলে কল করুন বা WhatsApp করুন।") + f'<section style="padding-bottom:80px"><div class="wrap">{faq_html(FAQ)}</div></section>')
NOTE = '<p class="note">Demo template — আসল website-এ দোকানের নিজের নীতি বসবে।</p>'
PAGES["shipping.html"] = ("Shipping ও Return", "Kaaru-এর ডেলিভারি চার্জ, সময়, warranty আর ফেরতের নিয়ম।",
 phero("Shipping ও Return", "ডেলিভারি আর <em>ফেরতের নিয়ম</em>") + f'''
<section style="padding-bottom:80px"><div class="wrap prose">{NOTE}
<h2>ডেলিভারি চার্জ ও সময়</h2><p>ঢাকার ভেতরে ৳৮০ (১–২ দিন), ঢাকার বাইরে ৳১৫০ (২–৪ দিন)। ৳৫,০০০-এর বেশি কেনাকাটায় সারাদেশে ডেলিভারি ফ্রি।</p>
<h2>Packaging</h2><p>প্রতিটা পণ্য কাপড়ের dust bag আর শক্ত উপহারের বাক্সে।</p>
<h2>ত্রুটি বা ভুল পণ্য</h2><p>ডেলিভারির সময় খুলে দেখুন। সেলাই বা hardware-এ ত্রুটি, বা ভুল পণ্য হলে ছবি তুলে ২৪ ঘণ্টার মধ্যে জানান — বিনা খরচে বদলে দেব।</p><h2>Warranty</h2><p>সেলাই আর hardware-এ ১ বছরের warranty (demo) — বিনা খরচে মেরামত।</p>
<h2>ফেরত</h2><p>ব্যবহার না করা, আসল বাক্সে থাকা পণ্য ৭ দিনের মধ্যে ফেরত দেওয়া যায়। টাকা ৩–৫ কর্মদিবসে bKash/Nagad বা ব্যাংকে ফেরত।</p>
<h2>যা ফেরত হয় না</h2><p>নাম খোদাই করা বা অর্ডারে বানানো (custom) পণ্য, আর sale-এ কেনা পণ্য।</p></div></section>''')
PAGES["privacy.html"] = ("গোপনীয়তা নীতি", "Kaaru-এর গোপনীয়তা নীতি — কোন তথ্য নিই, কেন, কীভাবে রাখি।",
 phero("গোপনীয়তা নীতি", "গোপনীয়তা <em>নীতি</em>") + f'''
<section style="padding-bottom:80px"><div class="wrap prose">{NOTE}
<h2>১. কোন তথ্য নিই</h2><p>অর্ডারের জন্য নাম, মোবাইল, ঠিকানা; newsletter-এর জন্য ইমেইল; যোগাযোগ form-এ লেখা বার্তা।</p>
<h2>২. কেন নিই</h2><p>অর্ডার পৌঁছানো, নিশ্চিত করতে কল, আর আপনি চাইলে অফারের খবর পাঠাতে।</p>
<h2>৩. কার সাথে শেয়ার করি</h2><p>শুধু courier-এর সাথে ডেলিভারির জন্য দরকারি তথ্য। কখনো বিক্রি করি না।</p>
<h2>৪. Cart ও পছন্দের তালিকা</h2><p>আপনার browser-এই জমা থাকে, আমাদের server-এ যায় না।</p>
<h2>৫. আপনার অধিকার</h2><p>তথ্য দেখতে, ঠিক করতে বা মুছতে বলতে পারেন — <a href="contact.html">যোগাযোগ করুন</a>।</p></div></section>''')
PAGES["terms.html"] = ("শর্তাবলি", "Kaaru-এ কেনাকাটার শর্তাবলি — দাম, অর্ডার, payment, ডেলিভারি।",
 phero("শর্তাবলি", "কেনাকাটার <em>শর্তাবলি</em>") + f'''
<section style="padding-bottom:80px"><div class="wrap prose">{NOTE}
<h2>১. দাম</h2><p>সব দাম টাকায়, ভ্যাটসহ। অফার আর coupon-এর মেয়াদ সীমিত।</p>
<h2>২. অর্ডার নিশ্চিতকরণ</h2><p>কল বা SMS-এ নিশ্চিত হওয়ার পর অর্ডার প্রক্রিয়া শুরু হয়। স্টক না থাকলে জানিয়ে টাকা ফেরত দিই।</p>
<h2>৩. প্রাকৃতিক চামড়া</h2><p>চামড়ার আঁশ, দাগ আর রঙে সামান্য পার্থক্য স্বাভাবিক — এটা ত্রুটি নয়, আসল চামড়ার চিহ্ন।</p>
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
  [r"^(KR-\S+) · (\S+)$", "$1 · $2"],
  [r"^পছন্দের তালিকায় রাখুন: (.+)$", "Add to wishlist: $1"], [r"^পছন্দের তালিকা থেকে সরান: (.+)$", "Remove from wishlist: $1"],
  [r"^Cart-এ যোগ করুন: (.+)$", "Add to cart: $1"],
  [r"^\((\S+) রিভিউ, demo\)$", "($1 reviews, demo)"], [r"^· (\S+) রিভিউ \(demo\)$", "· $1 reviews (demo)"],
  [r"^(.+) \| Kaaru \(Demo\)$", "$1 | Kaaru (Demo)"],
  [r"^(.+?) — (.+) দাম (\S+)। Kaaru, Cash on Delivery।$", "$1 — $2 Price $3. Kaaru, Cash on Delivery."],
  [r"^মাত্র (\S+)টা বাকি — তাড়াতাড়ি করুন$", "Only $1 left — hurry"], [r"^(\S+)% ছাড়$", "$1% off"], [r"^-(\S+)%$", "-$1%"],
  [r"^(.+) · (.+)$", "$1 · $2"], [r"^(.+) ×(\S+)$", "$1 ×$2"],
  [r"^✓ (.+)$", "✓ $1"],
  [r"^(.+) \((.+)\)$", "$1 ($2)"],
  [r"^ছবি (\S+)$", "Image $1"], [r"^(\S+) তারা$", "$1 stars"],
]
I18N_KIT = (ROOT / "templates" / "i18n" / "i18n.js").read_text(encoding="utf-8")
I18N_JS = "window.I18N = " + json.dumps({"key": "kaaru-lang", "dict": I18N_DICT, "rx": I18N_RX, "blocks": I18N_BLOCKS}, ensure_ascii=False).replace("</", "<\\/") + ";\n" + I18N_KIT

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
