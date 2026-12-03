"""AUREN — প্রিমিয়াম চামড়ার ব্যাগ ও জুতা, e-commerce demo (multi-page). Reference: charcoal header-এ মাঝখানে serif logo, Collections, Featured, Story, Instagram feed।
ব্যবহার (repo root থেকে):  python3 demos/auren-leather/src/build.py
প্রতিটা পণ্যের আলাদা page (product-<id>.html); cart/wishlist/checkout localStorage-এ (demo)।
"""
import pathlib, subprocess, sys, html, json
SRC = pathlib.Path(__file__).resolve().parent
OUT = SRC.parent
ROOT = OUT.parent.parent
CSS = (SRC / "style.css").read_text(encoding="utf-8")
BRAND = "AUREN"
BN = str.maketrans("0123456789", "০১২৩৪৫৬৭৮৯")
def bn(x): return str(x).translate(BN)
def tk(n): return "৳" + bn(f"{n:,}")

MARK = '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 19 12 5l6 14"/><path d="M8.6 13.5h6.8"/></svg>'
I = {
 "user": '<circle cx="12" cy="8" r="4"/><path d="M4 21c1.5-4 4.5-6 8-6s6.5 2 8 6"/>', "bag": '<path d="M5 8h14l-1 12H6z"/><path d="M9 8a3 3 0 0 1 6 0"/>',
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
CATS = [("women", "নারীদের ব্যাগ", "tote"), ("men", "পুরুষদের ব্যাগ", "briefcase"), ("acc", "Accessories", "folio"), ("shoes", "জুতা", "chelsea")]
CN = {c: n for c, n, _ in CATS}
COLORS = {"Cognac": "#9A5B2E", "Black": "#1B1917", "Tan": "#C08A55", "Dark Brown": "#4A2E1D", "Olive": "#5E6241", "Brown": "#6B3F24", "Navy": "#1F2A44"}
SHOE = ["৪০", "৪১", "৪২", "৪৩", "৪৪"]
PRODUCTS = [
 dict(id="briefcase", img="briefcase", cat="men", n="Classic Briefcase", p=14500, o=16500, r=4.9, rc=118, stock=9, badge="বেস্ট সেলার", colors=["Cognac", "Black"], set=["১৪ ইঞ্চি", "১৬ ইঞ্চি"], sa=1500,
      d="Meeting থেকে বিদেশ সফর — ল্যাপটপ, ফাইল আর charger আলাদা ঘরে। শক্ত গড়ন, full-grain চামড়া, খুলে ফেলা যায় এমন কাঁধের strap।",
      spec=["মাপ: ৪০ × ২৯ × ১০ সেমি", "উপাদান: full-grain গরুর চামড়া, cotton twill lining", "১৪″ বা ১৬″ ল্যাপটপ sleeve", "brass hardware, YKK zip"]),
 dict(id="luna", img="luna", cat="women", n="Luna Crossbody", p=8900, o=None, r=4.8, rc=96, stock=14, badge="নতুন", colors=["Black", "Cognac", "Tan"], set=None,
      d="Saddle আকারের ছোট crossbody — brass clasp, ফোন-কার্ড-চাবি সবই ধরে। অফিস থেকে দাওয়াত, সব জায়গায় মানায়।",
      spec=["মাপ: ২২ × ১৭ × ৭ সেমি", "উপাদান: মসৃণ full-grain চামড়া", "লম্বা করা যায় এমন strap (১০৫–১২৫ সেমি)", "ভেতরে zip পকেট"]),
 dict(id="folio", img="folio", cat="acc", n="চামড়ার Folio", p=3500, o=None, r=4.7, rc=64, stock=22, badge=None, colors=["Olive", "Black", "Brown"], set=None,
      d="A5 notebook, কলম, কার্ড আর passport — meeting আর ভ্রমণের গোছানো সঙ্গী।",
      spec=["মাপ: ২৪ × ১৮ সেমি", "A5 notebook আর কলমের loop", "৪টা কার্ড slot, passport পকেট", "উপাদান: veg-tan চামড়া"]),
 dict(id="loafer", img="loafer", cat="shoes", n="Signature Loafer", p=7800, o=8900, r=4.8, rc=152, stock=18, badge="-১২%", colors=["Brown", "Black"], set=SHOE,
      d="হাতে সেলাই করা penny loafer — নরম চামড়ার ভেতর, প্রথম দিন থেকেই আরাম।",
      spec=["সাইজ: ৪০–৪৪ (EU)", "উপাদান: full-grain চামড়া, চামড়ার lining", "চামড়া + রাবারের sole", "Blake stitch — sole বদলানো যায়"]),
 dict(id="tote", img="tote", cat="women", n="City Tote", p=9800, o=None, r=4.9, rc=131, stock=11, badge="বেস্ট সেলার", colors=["Cognac", "Black"], set=None,
      d="পুরো দিনের একটা ব্যাগ — ল্যাপটপ, পানির বোতল আর দিনের সব জিনিস। হাতে বা কাঁধে।",
      spec=["মাপ: ৪০ × ৩০ × ১৪ সেমি", "উপাদান: full-grain চামড়া", "ভেতরে zip পকেট আর ল্যাপটপ sleeve (১৪″)", "হাতে সেলাই করা হাতল"]),
 dict(id="chelsea", img="chelsea", cat="shoes", n="Chelsea Boot", p=11500, o=None, r=4.8, rc=73, stock=7, badge=None, colors=["Dark Brown", "Black"], set=SHOE,
      d="পাশে elastic, পেছনে টানার loop — শীতে আর বর্ষায় সারাদিনের boot।",
      spec=["সাইজ: ৪০–৪৪ (EU)", "উপাদান: waxed চামড়া", "Goodyear welt — বছরের পর বছর চলে", "রাবারের grip sole"]),
 dict(id="holdall", img="holdall", cat="men", n="Weekender Holdall", p=15800, o=17800, r=4.9, rc=41, stock=5, badge="-১১%", colors=["Tan", "Dark Brown"], set=None,
      d="২–৩ দিনের ভ্রমণের holdall — জুতার আলাদা ঘর, padded কাঁধের strap।",
      spec=["মাপ: ৫০ × ২৮ × ২৫ সেমি (৪০ লিটার)", "উপাদান: waxed চামড়া, canvas lining", "আলাদা জুতার ঘর", "brass-এর পা তলায়"]),
 dict(id="satchel", img="satchel", cat="women", n="Mini Satchel", p=7200, o=None, r=4.7, rc=58, stock=12, badge=None, colors=["Tan", "Black"], set=None,
      d="ছোট structured satchel — হাতে ধরুন বা কাঁধে নিন, দুই রকম strap।",
      spec=["মাপ: ২৪ × ১৮ × ৯ সেমি", "উপাদান: full-grain চামড়া", "উপরের হাতল + লম্বা strap", "চুম্বকের flap"]),
 dict(id="messenger", img="messenger", cat="men", n="Messenger ব্যাগ", p=10500, o=None, r=4.8, rc=67, stock=8, badge=None, colors=["Dark Brown", "Black"], set=None,
      d="রিকশা, বাস বা মোটরসাইকেল — কাঁধে আড়াআড়ি, হাত খালি। ১৩″ ল্যাপটপ ধরে।",
      spec=["মাপ: ৩৬ × ২৮ × ১০ সেমি", "উপাদান: waxed চামড়া", "১৩″ ল্যাপটপ sleeve", "চওড়া padded strap"]),
 dict(id="wallet", img="wallet", cat="acc", n="Bifold ওয়ালেট", p=2800, o=None, r=4.8, rc=210, stock=40, badge="উপহারের জন্য", colors=["Black", "Brown", "Tan"], set=None,
      d="পাতলা bifold — ৮টা কার্ড আর নোট, পেছনের পকেটেও উঁচু হয় না।",
      spec=["মাপ: ১১.৫ × ৯ সেমি", "৮টা কার্ড slot, ২টা নোটের ঘর", "RFID-blocking lining", "নাম খোদাই করা যায় (৳৩০০, demo)"]),
 dict(id="derby", img="derby", cat="shoes", n="Derby জুতা", p=9200, o=None, r=4.7, rc=49, stock=0, badge=None, colors=["Black"], set=SHOE,
      d="অফিস আর অনুষ্ঠানের classic derby — মসৃণ কালো চামড়া, আরামদায়ক গড়ন।",
      spec=["সাইজ: ৪০–৪৪ (EU)", "উপাদান: box-calf চামড়া", "চামড়ার sole", "Goodyear welt"]),
 dict(id="pouch", img="pouch", cat="acc", n="Travel Pouch", p=2400, o=2900, r=4.6, rc=37, stock=26, badge="-১৭%", colors=["Cognac", "Navy"], set=None,
      d="Toiletries বা charger-cable — ভ্রমণে সব ছোট জিনিস এক জায়গায়, ভেতরে পানি-প্রতিরোধী lining।",
      spec=["মাপ: ২৬ × ১৫ × ১০ সেমি", "উপাদান: full-grain চামড়া", "পানি-প্রতিরোধী lining", "পাশে বহনের loop"]),
]
PI = {p["id"]: p for p in PRODUCTS}
ORDER_POP = ["briefcase", "tote", "loafer", "wallet", "luna", "messenger", "chelsea", "satchel", "folio", "holdall", "pouch", "derby"]
ORDER_NEW = ["luna", "holdall", "pouch", "chelsea", "satchel", "folio", "messenger", "briefcase", "derby", "loafer", "wallet", "tote"]

REVIEWS = [("Briefcase-টা দুই বছর ধরে প্রতিদিন অফিসে নিচ্ছি — রং আরও সুন্দর হয়েছে, সেলাই একটুও ঢিলা হয়নি।", "ইমরান, মতিঝিল", 5),
           ("Bespoke loafer বানিয়েছি — পায়ের মাপ নিয়ে ৩ সপ্তাহে দিল, একদম মাপমতো।", "সামিয়া, বনানী", 5),
           ("Tote-এর মান চমৎকার, ডেলিভারি দ্রুত। ভেতরের পকেট আরেকটা থাকলে ভালো হতো।", "নুসরাত, চট্টগ্রাম", 4)]

FAQ = [("ডেলিভারি কত দিনে পাব?", "ঢাকার ভেতরে ১–২ দিন, ঢাকার বাইরে ২–৪ দিন। Bespoke অর্ডার ৩–৪ সপ্তাহ।"),
       ("ডেলিভারি চার্জ কত?", "ঢাকার ভেতরে ৳৮০, বাইরে ৳১৫০। ৳৫,০০০-এর বেশি কেনাকাটায় ডেলিভারি ফ্রি।"),
       ("জুতার সাইজ মিলবে কীভাবে?", "সাইজ EU ৪০–৪৪। না মিললে ৭ দিনের মধ্যে বিনা খরচে বদলে দিই (ব্যবহার না করা থাকলে)।"),
       ("Bespoke কী?", "আপনার মাপ আর পছন্দের চামড়া/রঙে বানানো ব্যাগ বা জুতা। Bespoke page-এ request দিন, আমরা কল করে মাপ নেব।"),
       ("কীভাবে payment করব?", "Cash on Delivery, bKash, Nagad বা কার্ড (demo)।"),
       ("Warranty আছে?", "সেলাই আর hardware-এ ১ বছর, জুতার sole-এ ৬ মাস (demo)।"),
       ("ফেরত দেওয়া যায়?", "ব্যবহার না করা পণ্য ৭ দিনের মধ্যে। Bespoke আর নাম খোদাই করা পণ্য ফেরত হয় না।")]

# ---------------- layout ----------------
NAV = [("shop.html", "Shop"), ("shop.html#cat-men", "পুরুষ"), ("shop.html#cat-women", "নারী"), ("bespoke.html", "Bespoke"), ("journal.html", "Journal"), ("about.html", "About")]

def header(cur):
    def a(h, l): return f'<a href="{h}"{" aria-current=\"page\"" if cur == h or (h == "shop.html" and cur.startswith("product-")) or (h == "journal.html" and cur.startswith("journal-")) else ""}>{l}</a>'
    return f'''<div class="topbar">৳৫,০০০-এর বেশি কেনাকাটায় <b>ডেলিভারি ফ্রি</b> · অর্ডার করতে কল করুন: <a href="tel:+8801XXXXXXXXX" data-tel><b data-phone>01XXX-XXXXXX</b></a></div>
<header id="top"><div class="wrap nav">
  <form class="search" role="search" data-search><label class="sr-only" for="q-top">পণ্য খুঁজুন</label>{ic("search", 18)}<input id="q-top" type="search" placeholder="Briefcase, loafer…" autocomplete="off"></form>
  <a class="logo" href="index.html" aria-label="{BRAND} — হোম"><span class="mk" data-brand-logo>{MARK}</span><span data-brand-name>{BRAND}</span></a>
  <div class="icons">
    <button class="langbtn" type="button" data-i18n-toggle data-i18n-skip lang="en" aria-label="View in English">EN</button>
    <a class="ib hide-xs" href="track.html" aria-label="অর্ডার ট্র্যাক">{ic("user", 22)}</a>
    <a class="ib hide-xs" href="wishlist.html" aria-label="পছন্দের তালিকা">{ic("heart", 22)}<span class="n" data-wish-n></span></a>
    <button class="ib" type="button" data-open-cart aria-label="Cart খুলুন">{ic("bag", 22)}<span class="n" data-cart-n></span></button>
    <button class="ib burger" type="button" id="burger" aria-expanded="false" aria-controls="mnav" aria-label="মেনু খুলুন"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg></button>
  </div>
  <nav class="menu" aria-label="প্রধান মেনু">{"".join(a(h, l) for h, l in NAV)}</nav>
  <nav class="mnav" id="mnav" aria-label="মোবাইল মেনু"><form class="search" role="search" data-search><label class="sr-only" for="q-m">পণ্য খুঁজুন</label>{ic("search", 18)}<input id="q-m" type="search" placeholder="পণ্য খুঁজুন…" autocomplete="off"></form>{"".join(a(h, l) for h, l in NAV)}<a href="wishlist.html">পছন্দের তালিকা</a><a href="track.html">অর্ডার ট্র্যাক</a><a href="cart.html">Cart</a></nav>
</div></header>'''

SOCIAL = f'''<div class="social" aria-label="Social media">
  <a href="#" aria-label="Facebook"><svg width="20" height="20" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M13.5 21v-7.5h2.5l.4-3h-2.9V8.6c0-.9.3-1.5 1.5-1.5h1.5V4.4c-.3 0-1.2-.1-2.3-.1-2.3 0-3.8 1.4-3.8 3.9v2.3H7.9v3h2.5V21z"/></svg></a>
  <a href="#" aria-label="Instagram"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="currentColor"/></svg></a>
  <a href="#" aria-label="YouTube"><svg width="20" height="20" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M22 8.2a3 3 0 0 0-2.1-2.1C18 5.6 12 5.6 12 5.6s-6 0-7.9.5A3 3 0 0 0 2 8.2 31 31 0 0 0 1.6 12 31 31 0 0 0 2 15.8a3 3 0 0 0 2.1 2.1c1.9.5 7.9.5 7.9.5s6 0 7.9-.5a3 3 0 0 0 2.1-2.1 31 31 0 0 0 .4-3.8 31 31 0 0 0-.4-3.8zM10 15V9l5.2 3z"/></svg></a>
  <a href="#" data-wa aria-label="WhatsApp">{ic("wa", 20)}</a></div>'''

FOOT = f'''<footer class="ft"><div class="wrap">
  <div class="fgrid">
    <div><h3>Company</h3><ul><li><a href="about.html">About — আমাদের গল্প</a></li><li><a href="journal.html">Journal</a></li><li><a href="bespoke.html">Bespoke</a></li><li><a href="contact.html">যোগাযোগ</a></li></ul></div>
    <div><h3>Support</h3><ul><li><a href="track.html">অর্ডার ট্র্যাক করুন</a></li><li><a href="shipping.html">Shipping ও Return</a></li><li><a href="faq.html">প্রশ্নোত্তর</a></li><li><a href="wishlist.html">পছন্দের তালিকা</a></li></ul></div>
    <div><h3>Legal</h3><ul><li><a href="privacy.html">গোপনীয়তা নীতি</a></li><li><a href="terms.html">শর্তাবলি</a></li><li><a href="admin.html">Admin panel (demo)</a></li></ul></div>
    <div class="fsign"><h3>Sign up করুন, ১৫% ছাড় পান</h3><p>নতুন collection আর অফারের খবর — মাসে ২টা ইমেইল।</p>
      <form class="nf" id="nf" novalidate><label class="sr-only" for="nf-mail">আপনার ইমেইল</label><input id="nf-mail" type="email" autocomplete="email" placeholder="আপনার ইমেইল ঠিকানা"><button class="btn btn-clay" type="submit">Sign up</button></form>
      <p style="margin:12px 0 0">📍 বাড়ি ১৪, রোড ৭ (demo), ধানমন্ডি, ঢাকা-১২০৫</p></div>
  </div>
  <div class="fbar"><span>© <span id="yr">২০২৬</span> <span data-brand-name>{BRAND}</span>। সর্বস্বত্ব সংরক্ষিত। · Designed &amp; developed by <a href="https://www.banglaai.io" target="_blank" rel="noopener" style="font-weight:600;text-decoration:underline">www.banglaai.io</a></span>
    <div class="pay" aria-label="Payment মাধ্যম"><span class="cod">Cash on Delivery</span><span class="pl"><img src="img/pay-bkash.webp" alt="bKash" width="158" height="72" loading="lazy"></span><span class="pl"><img src="img/pay-nagad.webp" alt="Nagad" width="164" height="72" loading="lazy"></span><span class="pl"><img src="img/pay-visa.webp" alt="VISA" width="219" height="72" loading="lazy"></span><span class="pl"><img src="img/pay-mastercard.webp" alt="Mastercard" width="115" height="72" loading="lazy"></span></div>{SOCIAL}</div>
</div></footer>
<a class="fab" href="#" data-wa aria-label="WhatsApp-এ অর্ডার করুন">{ic("wa", 26)}</a>
<div class="drawer" id="drawer" aria-hidden="true" inert><div class="bg" data-close-cart></div>
  <aside class="pn" role="dialog" aria-modal="true" aria-labelledby="dr-t"><div class="dh"><h2 id="dr-t">আপনার Cart</h2><button class="ib" type="button" data-close-cart aria-label="Cart বন্ধ করুন">{ic("x", 20)}</button></div>
    <div class="ship-bar" id="shipbar"></div><div class="dl" id="dlist"></div>
    <div class="df"><div class="tot"><span>মোট</span><span id="dtot">৳০</span></div><a class="btn btn-green" href="checkout.html">Checkout করুন</a><a class="btn btn-line btn-sm" href="cart.html">পুরো Cart দেখুন</a></div></aside></div>
<div class="toast" id="toast" role="status" aria-live="polite"></div>'''

PJS = {p["id"]: {"n": p["n"], "p": p["p"], "o": p["o"], "img": p["img"], "cat": p["cat"], "stock": p["stock"], "colors": p["colors"], "set": p["set"], "sa": p.get("sa", 0)} for p in PRODUCTS}
BASE_JS = "const P=" + json.dumps(PJS, ensure_ascii=False) + ";" + r'''
const LIVE = (function(){ try { return JSON.parse(localStorage.getItem("auren-admin:live")) || null; } catch (e) { return null; } })();
if (LIVE) { (LIVE.added || []).forEach(a => { if (!P[a.id]) P[a.id] = { n: a.n, p: a.p, o: null, img: "new", cat: a.cat, stock: a.stock, colors: null, set: null, sa: 0, x: 1, hidden: !!a.hidden }; });
  Object.keys(LIVE.items || {}).forEach(id => { const p = P[id], o = LIVE.items[id]; if (!p) return; p.stock = o.left; if (o.price) p.p = o.price; p.hidden = !!o.hidden; p.vleft = o.vleft || null; }); }
(function(){
  const CONFIG = { phone: "01XXXXXXXXX", phoneShow: "01XXX-XXXXXX", whatsapp: "8801XXXXXXXXX", waText: "আসসালামু আলাইকুম, আমি AUREN থেকে অর্ডার করতে চাই।" };
  const bn = n => String(n).replace(/\d/g, d => "০১২৩৪৫৬৭৮৯"[d]), tk = n => "৳" + bn(Math.round(n).toLocaleString("en-IN"));
  const get = (k, d) => { try { return JSON.parse(localStorage.getItem(k)) || d; } catch (e) { return d; } }, put = (k, v) => { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} };
  const adminSave = (key, rec) => { const a = get(key, []); a.unshift(Object.assign({ t: Date.now(), status: "new", mine: true }, rec)); put(key, a.slice(0, 200)); };
  const FREE = 5000;
  let tt; const toast = (m, html) => { const t = document.getElementById("toast"); if (html) t.innerHTML = html; else t.textContent = m; t.classList.add("show"); clearTimeout(tt); tt = setTimeout(() => t.classList.remove("show"), 3600); };
  const cart = () => get("auren-cart", []), wish = () => get("auren-wish", []);
  const vlabel = it => [it.c, it.s].filter(Boolean).join(" · ");
  const price = it => P[it.id].p + (it.s && P[it.id].set && P[it.id].set.indexOf(it.s) > 0 ? (P[it.id].sa || 0) * P[it.id].set.indexOf(it.s) : 0);
  const subtotal = () => cart().reduce((a, it) => a + price(it) * it.q, 0);
  function badges(){ const n = cart().reduce((a, b) => a + b.q, 0), w = wish().length;
    document.querySelectorAll("[data-cart-n]").forEach(e => { e.textContent = n ? bn(n) : ""; e.dataset.z = n ? "0" : "1"; });
    document.querySelectorAll("[data-wish-n]").forEach(e => { e.textContent = w ? bn(w) : ""; e.dataset.z = w ? "0" : "1"; });
    document.querySelectorAll("[data-wish]").forEach(b => { const on = wish().includes(b.dataset.wish); b.setAttribute("aria-pressed", String(on)); b.setAttribute("aria-label", (on ? "পছন্দের তালিকা থেকে সরান: " : "পছন্দের তালিকায় রাখুন: ") + P[b.dataset.wish].n); }); }
  function add(id, q, c, s){ const a = cart(); c = c || (P[id].colors || [])[0] || ""; s = s || (P[id].set || []).find(v => vOK(id, v)) || (P[id].set || [])[0] || "";
    if (P[id].hidden || P[id].stock <= 0 || !vOK(id, s)) { toast("দুঃখিত, এটা এখন স্টকে নেই"); return; }
    const f = a.find(x => x.id === id && x.c === c && x.s === s); if (f) f.q = Math.min(10, f.q + q); else a.push({ id, q, c, s }); put("auren-cart", a); badges(); drawer();
    toast("", `<span>✓ Cart-এ যোগ হয়েছে: ${P[id].n.replace(/</g, "&lt;")}</span><a href="#" data-open-cart>Cart দেখুন</a>`); }
  function setQ(i, q){ const a = cart(); if (q < 1) a.splice(i, 1); else a[i].q = Math.min(10, q); put("auren-cart", a); badges(); drawer(); document.dispatchEvent(new Event("cart")); }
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
    const w = t.closest("[data-wish]"); if (w) { e.preventDefault(); const a = wish(), id = w.dataset.wish, i = a.indexOf(id); if (i < 0) a.push(id); else a.splice(i, 1); put("auren-wish", a); badges(); toast(i < 0 ? "♥ পছন্দের তালিকায় রাখা হলো" : "পছন্দের তালিকা থেকে সরানো হলো"); document.dispatchEvent(new Event("wish")); return; }
    if (t.closest("[data-open-cart]")) { e.preventDefault(); openCart(); return; }
    if (t.closest("[data-close-cart]")) { closeCart(); return; }
    const q = t.closest("[data-q]"); if (q) { const i = +q.dataset.q; setQ(i, cart()[i].q + +q.dataset.d); return; }
    const rm = t.closest("[data-rm]"); if (rm) { setQ(+rm.dataset.rm, 0); return; } });
  document.addEventListener("keydown", e => { if (e.key === "Escape" && dr.classList.contains("open")) closeCart(); });
  document.querySelectorAll("[data-search]").forEach(f => f.addEventListener("submit", e => { e.preventDefault(); const v = f.querySelector("input").value.trim(); try { sessionStorage.setItem("auren-q", v); } catch (x) {} location.href = "shop.html"; }));

  // ---- stock v4: admin-এর স্টক website-এ ----
  const vOK = (id, s) => { const p = P[id]; return !(p.vleft && s && p.vleft[s] != null && p.vleft[s] <= 0); };
  function liveSold(a){ try { const L = JSON.parse(localStorage.getItem("auren-admin:live")); if (!L) return;
    a.forEach(it => { const o = L.items && L.items[it.id], n = (L.added || []).find(x => x.id === it.id);
      if (o) { o.left = Math.max(0, o.left - it.q); if (o.vleft && it.s && o.vleft[it.s] != null) o.vleft[it.s] = Math.max(0, o.vleft[it.s] - it.q); }
      if (n) n.stock = Math.max(0, n.stock - it.q); });
    localStorage.setItem("auren-admin:live", JSON.stringify(L)); } catch (e) {} }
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
    if (!/^\S+@\S+\.\S+$/.test(v)) { toast("সঠিক ইমেইল ঠিকানা দিন"); m.focus(); return; } adminSave("auren-admin:subs", { id: "NL-" + String(Date.now()).slice(-5), email: v }); m.value = ""; toast("ধন্যবাদ! Subscribe হয়েছে (demo — কোথাও পাঠানো হয়নি)"); });
  document.querySelectorAll("dialog.mod").forEach(d => d.addEventListener("click", e => { if (e.target === d || e.target.closest("[data-close]")) d.close(); }));
  badges(); drawer();
})();
'''

def stars(r): return "★" * round(r) + "☆" * (5 - round(r))
def card(p, lazy=True):
    b = f'<span class="badge{" sale" if p["badge"] and p["badge"].startswith("-") else ""}">{p["badge"]}</span>' if p["badge"] else ""
    if p["stock"] == 0: b = '<span class="badge" style="background:#6B6B6B">স্টক শেষ</span>'
    add = f'<button class="add add-full" type="button" data-add="{p["id"]}" aria-label="Cart-এ যোগ করুন: {p["n"]}">+ Cart-এ যোগ করুন</button>' if p["stock"] else '<span class="oos add-full">শীঘ্রই আসছে</span>'
    return f'''<article class="pc reveal" data-id="{p["id"]}" data-cat="{p["cat"]}" data-price="{p["p"]}" data-pop="{ORDER_POP.index(p["id"])}" data-new="{ORDER_NEW.index(p["id"])}" data-name="{html.escape(p["n"].lower())}">
  {b}<button class="wish" type="button" data-wish="{p["id"]}" aria-pressed="false" aria-label="পছন্দের তালিকায় রাখুন">{ic("heart", 20)}</button>
  <a href="product-{p["id"]}.html" tabindex="-1" aria-hidden="true">{ph(p["img"], p["n"], lazy=lazy)}</a>
  <div class="pb"><span class="cat-l">{CN[p["cat"]]}</span><h3><a href="product-{p["id"]}.html">{p["n"]}</a></h3><span class="rate"><b>★ {bn(p["r"])}</b> ({bn(p["rc"])} রিভিউ, demo)</span>
  <div class="pr"><span class="price">{tk(p["p"])}{f"<s>{tk(p['o'])}</s>" if p["o"] else ""}</span></div>{add}</div></article>'''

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
<meta name="theme-color" content="#2B2A28">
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
FEAT = [PI[i] for i in ["briefcase", "luna", "folio", "loafer", "tote", "chelsea", "holdall", "wallet"]]
INSTA = ["insta1", "insta2", "insta3", "insta4", "insta5"]
# ---- home ----
PAGES["index.html"] = ("প্রিমিয়াম চামড়ার ব্যাগ ও জুতা — Leather Shop", "AUREN — ঢাকায় হাতে বানানো full-grain চামড়ার briefcase, tote, crossbody, loafer আর boot। Bespoke অর্ডার, সারাদেশে ডেলিভারি, Cash on Delivery।", f'''
<section class="hero hx"><div class="hbg">{ph("hero", "শহরের রাস্তায় কাঁধে cognac রঙের চামড়ার tote নিয়ে হাঁটছেন একজন নারী", 1600, 900, lazy=False)}</div>
  <div class="wrap"><div class="htx">
    <span class="eyebrow">শীত ২০২৬ Collection</span>
    <h1>চিরকালের রুচি: <em>AUREN চামড়া</em></h1>
    <p class="lead">আধুনিক পথচলার জন্য হাতে বানানো চামড়ার ব্যাগ আর জুতা। দেখুন আমাদের নতুন শীত collection।</p>
    <div class="row"><a class="btn btn-green" href="shop.html">নতুন collection দেখুন</a><a class="btn btn-line" href="bespoke.html">Bespoke অর্ডার</a></div>
  </div></div>
</section>
<section class="sec"><div class="wrap">
  {head("Collections", "আমাদের <em>Collection</em>")}
  <div class="cols4">{"".join(f'<a class="ctile reveal" href="shop.html#cat-{c}">{ph(img, "", 800, 600)}<span>{n}</span></a>' for c, n, img in CATS)}</div>
</div></section>
<section class="sec white"><div class="wrap">
  {head("Featured", "বাছাই করা <em>পণ্য</em>", center=True)}
  <div class="grid">{"".join(card(p) for p in FEAT)}</div>
  <div class="center reveal" style="margin-top:26px"><a class="btn btn-line" href="shop.html">সব পণ্য দেখুন →</a></div>
</div></section>
<section class="sec"><div class="wrap">
  <span class="eyebrow reveal">Story</span>
  <div class="story reveal">{ph("story", "Workshop-এর টেবিলে চামড়া কাটছেন আর সেলাই করছেন দুইজন কারিগর", 1400, 800)}
    <div class="tx"><h2>ঢাকায় বানানো। <em>বহু বছর চলে।</em></h2><p>হাজারীবাগের দুই প্রজন্মের কারিগর, দেশের ট্যানারির full-grain চামড়া আর হাতের সেলাই — প্রতিটা AUREN পণ্য বছরের পর বছর ব্যবহারের জন্য।</p><a class="btn btn-green" href="about.html">আমাদের গল্প পড়ুন</a></div></div>
</div></section>
<section class="sec white"><div class="wrap">
  {head("Bespoke", "নিজের মাপে, <em>নিজের পছন্দে</em>", "ব্যাগের মাপ, চামড়া, রং, নামের অক্ষর — অথবা পায়ের মাপে বানানো জুতা। ৩–৪ সপ্তাহে তৈরি।")}
  <div class="center reveal"><a class="btn btn-green" href="bespoke.html">Bespoke request দিন</a></div>
</div></section>
<section class="sec"><div class="wrap">
  {head("Instagram", "Instagram <em>Feed</em>", "@auren.leather (demo) — workshop-এর প্রতিদিনের গল্প", center=False)}
  <div class="insta">{"".join(f'<a class="reveal" href="#" aria-label="Instagram post {bn(i + 1)} (demo)">{ph(n, "", 600, 600)}<span class="ig" aria-hidden="true"><svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="currentColor"/></svg></span></a>' for i, n in enumerate(INSTA))}</div>
</div></section>
<section class="sec white"><div class="wrap">{head("কেন AUREN", "যে কারণে <em>ক্রেতারা ফিরে আসেন</em>")}{VALS}</div></section>
<section class="sec"><div class="wrap">{head("ক্রেতাদের কথা", "তাঁরা <em>কী বলছেন</em>", "Demo — কাল্পনিক রিভিউ; আসল website-এ ক্রেতাদের আসল রিভিউ বসবে।")}{QUOTES}</div></section>''')

# ---- shop (All Products) ----
SHOP_JS = r'''
(function(){ const $ = id => document.getElementById(id), g = $("pgrid"), cards = [...g.querySelectorAll(".pc")];
  let cat = "all", max = +$("pmax").max, sort = "pop", q = "";
  try { q = sessionStorage.getItem("auren-q") || ""; sessionStorage.removeItem("auren-q"); } catch (e) {}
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
MAXP = 16000
PAGES["shop.html"] = ("সব পণ্য", "AUREN-এর সব পণ্য — নারী ও পুরুষদের ব্যাগ, accessories আর জুতা। ধরন, দাম আর জনপ্রিয়তা অনুযায়ী খুঁজুন।", f'''
<section class="shop-head"><div class="wrap"><ol class="crumb"><li><a href="index.html">হোম</a></li><li aria-current="page">সব পণ্য</li></ol><h1>সব পণ্য</h1><p>হাতে বানানো full-grain চামড়ার ব্যাগ, accessories আর জুতা — নারী ও পুরুষ দুজনের জন্য।</p></div></section>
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
        sw += '<div class="opt"><b>মাপ / সাইজ</b><div class="sw" role="group" aria-label="মাপ বা সাইজ">' + "".join(f'<button type="button" data-set="{s}" aria-pressed="{str(i == 0).lower()}">{s}</button>' for i, s in enumerate(p["set"])) + '</div></div>'
    st = p["stock"]
    stock = '<p class="stock" style="color:var(--bad)">স্টক শেষ — শীঘ্রই আসছে। কল করে আগাম বুক করতে পারেন।</p>' if st == 0 else (f'<p class="stock low">মাত্র {bn(st)}টা বাকি — তাড়াতাড়ি করুন</p>' if st < 10 else f'<p class="stock ok">✓ স্টকে আছে</p>')
    buy = f'<div class="buy"><div class="qty" aria-label="পরিমাণ"><button type="button" id="pm" aria-label="কমান">−</button><span id="pq" aria-live="polite">১</span><button type="button" id="pp" aria-label="বাড়ান">+</button></div><button class="btn btn-green" type="button" id="padd"{" disabled" if st == 0 else ""}>Cart-এ যোগ করুন</button><button class="btn btn-clay" type="button" id="pbuy"{" disabled" if st == 0 else ""}>এখনই কিনুন</button><button class="ib" type="button" data-wish="{p["id"]}" aria-pressed="false" aria-label="পছন্দের তালিকায় রাখুন" style="border:1.5px solid var(--line);width:50px;height:50px">{ic("heart", 22)}</button></div>'
    PAGES[f'product-{p["id"]}.html'] = (p["n"], f'{p["n"]} — {p["d"]} দাম {tk(p["p"])}। AUREN, Cash on Delivery।', f'''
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
      <details><summary>যত্ন নেওয়ার নিয়ম</summary><p>নরম শুকনো কাপড়ে মুছুন, পানিতে ভেজাবেন না। ৩–৪ মাসে একবার leather conditioner দিন। ব্যবহার না করলে dust bag-এ, কাগজ ভরে রাখুন। <a href="journal-care.html">বিস্তারিত</a></p></details>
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
PAGES["cart.html"] = ("Cart", "আপনার AUREN Cart — পরিমাণ বদলান, তারপর checkout করুন।",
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
PAGES["wishlist.html"] = ("পছন্দের তালিকা", "আপনার পছন্দের AUREN পণ্যগুলো এক জায়গায়।",
 phero("পছন্দের তালিকা", "আপনার <em>পছন্দের তালিকা</em>", "♡ চাপলে পণ্য এখানে জমা থাকে — পরে কিনতে পারবেন।") + '''
<section style="padding-bottom:70px"><div class="wrap"><div class="grid" id="wgrid"></div>
  <div class="empty" id="wempty" hidden><p>এখনো কিছু রাখেননি। পণ্যের ছবির কোণের ♡ চাপুন।</p><a class="btn btn-green btn-sm" href="shop.html">পণ্য দেখুন</a></div></div></section>''', WISH_JS)

# ---- checkout ----
CO_JS = r'''
(function(){ const $ = id => document.getElementById(id); let step = 1, coupon = null;
  const CP = { AUREN15: { t: "p", v: 15, min: 0, l: "Sign up অফার — ১৫% ছাড়" }, SAVE1000: { t: "f", v: 1000, min: 10000, l: "৳১০,০০০+ কেনাকাটায় ৳১,০০০ ছাড়" } };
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
    if (!c) { coupon = null; $("cpmsg").textContent = "এই code কাজ করছে না। চেষ্টা করুন: AUREN15"; $("cpmsg").style.color = "var(--bad)"; }
    else if (MR.subtotal() < c.min) { coupon = null; $("cpmsg").textContent = "এই code-এর জন্য কমপক্ষে " + MR.tk(c.min) + " কেনাকাটা লাগবে"; $("cpmsg").style.color = "var(--bad)"; }
    else { coupon = v; $("cpmsg").textContent = "✓ " + c.l; $("cpmsg").style.color = "var(--ok)"; } sum(); });
  $("place").addEventListener("click", () => { const a = MR.cart(); if (!a.length) return; const c = calc(), id = "AU-" + String(Date.now()).slice(-5);
    const items = a.map(it => MR.P[it.id].n + (MR.vlabel(it) ? " (" + MR.vlabel(it) + ")" : "") + " ×" + MR.bn(it.q)).join(", ");
    const pm = { COD: "Cash on Delivery", bKash: "bKash", Nagad: "Nagad", Card: "Card" }[pay()];
    MR.adminSave("auren-admin:orders", { id, name: $("c-name").value.trim(), phone: $("c-phone").value.trim(), area: area() === "in" ? "ঢাকার ভেতরে" : "ঢাকার বাইরে", address: $("c-addr").value.trim(), note: $("c-note").value.trim(), items, itemsArr: a.map(it => [MR.P[it.id].n, it.q, it.s || ""]), sub: c.s, disc: c.d, ship: c.sh, total: c.t, pay: pm, coupon: coupon || "—" }); MR.liveSold(a);
    MR.put("auren-cart", []); MR.badges(); $("ok-id").textContent = id; $("ok-tot").textContent = MR.tk(c.t) + " · " + pm; $("ok-track").href = "track.html#" + id;
    const d = $("ok"); d.showModal ? d.showModal() : d.setAttribute("open", ""); sum(); });
  document.addEventListener("cart", sum); sum();
})();'''
PAGES["checkout.html"] = ("Checkout", "AUREN checkout — ঠিকানা দিন, Cash on Delivery / bKash / Nagad বাছাই করুন।",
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
  function show(id){ id = id.trim().toUpperCase(); if (!id) return; const all = MR.get("auren-admin:orders", []);
    let o = all.find(x => String(x.id).toUpperCase() === id); if (!o && id === "AU-DEMO") o = { id: "AU-DEMO", status: "shipped", t: Date.now() - 2 * 864e5, items: "Classic Briefcase (Cognac) ×১", total: 14500 };
    $("tres").hidden = false;
    if (!o) { $("tres").innerHTML = '<p class="err">এই নম্বরে কোনো অর্ডার পাওয়া যায়নি। Demo-তে চেষ্টা করুন: AU-DEMO</p>'; return; }
    if (o.status === "cancel") { $("tres").innerHTML = `<div class="box"><h2></h2><p class="err">অর্ডারটা বাতিল করা হয়েছে। প্রশ্ন থাকলে কল করুন।</p></div>`; $("tres").querySelector("h2").textContent = o.id; return; }
    const k = Math.max(0, ST.findIndex(s => s[0] === o.status));
    $("tres").innerHTML = `<div class="box"><h2></h2><p style="margin:0;color:var(--muted)"></p><ol class="tl">${ST.map((s, i) => `<li class="${i < k ? "done" : i === k ? (k === ST.length - 1 ? "done" : "now") : ""}"><em>${i <= k ? "✓" : MR.bn(i + 1)}</em><div><b>${s[1]}</b><small>${s[2]}</small></div></li>`).join("")}</ol><p class="demo-tag">Admin panel-এ status বদলালে এখানে সাথে সাথে বদলায় (demo)।</p></div>`;
    $("tres").querySelector("h2").textContent = o.id + (o.total ? " · " + MR.tk(o.total) : ""); $("tres").querySelector("p").textContent = o.items || ""; }
  $("tf").addEventListener("submit", e => { e.preventDefault(); show($("tid").value); history.replaceState(null, "", "#" + $("tid").value.trim().toUpperCase()); });
  const h = decodeURIComponent(location.hash.slice(1)); if (h) { $("tid").value = h; show(h); }
  window.addEventListener("storage", () => { if ($("tid").value) show($("tid").value); });
})();'''
PAGES["track.html"] = ("অর্ডার ট্র্যাক", "AUREN অর্ডার ট্র্যাক করুন — অর্ডার নম্বর দিয়ে দেখুন আপনার পণ্য কোথায়।",
 phero("অর্ডার ট্র্যাক", "অর্ডার <em>কোথায় আছে?</em>", "Checkout-এর পরে পাওয়া অর্ডার নম্বর লিখুন। Demo দেখতে লিখুন: AU-DEMO") + '''
<section style="padding-bottom:80px"><div class="wrap track">
  <form class="tform" id="tf"><label class="sr-only" for="tid">অর্ডার নম্বর</label><input id="tid" placeholder="যেমন AU-12345" autocomplete="off"><button class="btn btn-green" type="submit">ট্র্যাক করুন</button></form>
  <div id="tres" hidden style="margin-top:24px" aria-live="polite"></div>
</div></section>''', TRACK_JS)

# ---- bespoke ----
BESP_JS = r'''
(function(){ const $ = id => document.getElementById(id);
  $("b-send").addEventListener("click", () => { const n = $("b-name").value.trim(), p = $("b-phone").value.trim().replace(/\D/g, "");
    if (!n || !/^01\d{9}$/.test(p)) { $("b-err").hidden = false; return; } $("b-err").hidden = true;
    MR.adminSave("auren-admin:bespoke", { id: "BS-" + String(Date.now()).slice(-5), name: n, phone: p, kind: $("b-kind").value, leather: $("b-leather").value, color: $("b-color").value, budget: $("b-budget").value, note: $("b-note").value.trim() || "—" });
    ["b-name", "b-phone", "b-note"].forEach(x => $(x).value = ""); $("b-ok").hidden = false; });
})();'''
PAGES["bespoke.html"] = ("Bespoke — নিজের মাপে", "AUREN Bespoke — আপনার মাপ, চামড়া, রং আর নামের অক্ষরে বানানো ব্যাগ বা জুতা। ৩–৪ সপ্তাহে তৈরি।",
 phero("Bespoke", "নিজের মাপে, <em>নিজের পছন্দে</em>", "ব্যাগের মাপ আর ভেতরের ঘর, চামড়া আর রং, নামের অক্ষর — অথবা পায়ের মাপে বানানো জুতা।") + f'''
<section style="padding-bottom:30px"><div class="wrap split">
  <div class="reveal">{ph("bespoke", "Workshop-এ একজন জুতা-কারিগর ক্রেতার পায়ের মাপ নিচ্ছেন", 1400, 800, lazy=False)}</div>
  <div class="reveal"><span class="eyebrow">কীভাবে হয়</span><h2 class="h2">৪ ধাপে <em>আপনার পণ্য</em></h2>
    <ol style="color:var(--muted);padding-left:20px;display:grid;gap:8px"><li>নিচের form-এ request দিন</li><li>আমরা কল করে মাপ নিই (showroom-এ বা ভিডিও কলে)</li><li>চামড়ার নমুনা আর নকশা ঠিক করে ৫০% অগ্রিম (demo)</li><li>৩–৪ সপ্তাহে তৈরি, বাড়িতে ডেলিভারি</li></ol>
    <p style="color:var(--muted)">দাম শুরু ব্যাগ ৳১২,০০০ আর জুতা ৳১০,০০০ থেকে (demo)।</p></div>
</div></section>
<section class="sec white"><div class="wrap" style="max-width:820px"><div class="box reveal"><h2>Bespoke request</h2><form class="form" onsubmit="return false" novalidate>
  <div class="fld"><label for="b-name">নাম</label><input id="b-name" autocomplete="name"></div>
  <div class="fld"><label for="b-phone">মোবাইল নম্বর</label><input id="b-phone" type="tel" inputmode="tel" autocomplete="tel" placeholder="01XXXXXXXXX"></div>
  <div class="fld"><label for="b-kind">কী বানাতে চান</label><select id="b-kind"><option>Briefcase / অফিস ব্যাগ</option><option>Tote / নারীদের ব্যাগ</option><option>ভ্রমণের ব্যাগ</option><option>জুতা (মাপে)</option><option>ওয়ালেট / ছোট জিনিস</option></select></div>
  <div class="fld"><label for="b-leather">চামড়া</label><select id="b-leather"><option>Full-grain (মসৃণ)</option><option>Waxed (রুক্ষ, পুরনো ধাঁচ)</option><option>Pebble grain (দানাদার)</option><option>Suede</option></select></div>
  <div class="fld"><label for="b-color">রং</label><select id="b-color"><option>Cognac</option><option>Dark Brown</option><option>Black</option><option>Tan</option><option>Olive</option><option>Navy</option></select></div>
  <div class="fld"><label for="b-budget">বাজেট</label><select id="b-budget"><option>৳১০,০০০ – ১৫,০০০</option><option>৳১৫,০০০ – ২৫,০০০</option><option>৳২৫,০০০+</option></select></div>
  <div class="fld full"><label for="b-note">বিস্তারিত (মাপ, নামের অক্ষর, কবে লাগবে)</label><textarea id="b-note" placeholder="যেমন: ১৬″ ল্যাপটপের briefcase, ভেতরে ২টা ফাইলের ঘর, অক্ষর: R.A."></textarea></div>
  <p class="err full" id="b-err" hidden>নাম আর সঠিক মোবাইল নম্বর (01XXXXXXXXX) দিন।</p>
  <button class="btn btn-green full" type="button" id="b-send">Request পাঠান</button>
  <p class="full" id="b-ok" hidden style="margin:0;color:var(--ok);font-weight:700">ধন্যবাদ! ২৪ ঘণ্টার মধ্যে কল করে মাপ নেব। (demo — কোথাও পাঠানো হয়নি) <a href="admin.html#demo">🔐 Admin panel-এ দেখুন →</a></p>
</form></div></div></section>''', BESP_JS)

# ---- about ----
PAGES["about.html"] = ("About — আমাদের গল্প", "AUREN-এর গল্প — হাজারীবাগের দুই প্রজন্মের কারিগর আর দেশের full-grain চামড়া।",
 phero("About", "ঢাকায় বানানো, <em>বহু বছর চলে</em>", "২০১৬ সালে একটা ছোট workshop থেকে শুরু (demo) — আজ ৩২ জন কারিগর।") + f'''
<section style="padding-bottom:40px"><div class="wrap split">
  <div class="reveal">{ph("story", "Workshop-এর টেবিলে চামড়া কাটছেন আর সেলাই করছেন দুইজন কারিগর", 1400, 800, lazy=False)}</div>
  <div class="reveal"><span class="eyebrow">শুরুর কথা</span><h2 class="h2">বাবার workshop থেকে <em>আজকের AUREN</em></h2>
    <p style="color:var(--muted)">আমাদের প্রতিষ্ঠাতার বাবা ৩০ বছর হাজারীবাগে জুতা বানিয়েছেন। সেই হাতের কাজ আর আধুনিক নকশা মিলিয়ে শুরু হয় AUREN।</p>
    <p style="color:var(--muted)">দেশের ট্যানারির full-grain চামড়া, brass hardware আর হাতের সেলাই — সস্তা জিনিস নয়, বহু বছর চলে এমন জিনিস বানাই।</p></div>
</div></section>
<section class="sec white"><div class="wrap">{head("সংখ্যায় AUREN", "আমাদের <em>পথচলা</em>", "(Demo সংখ্যা)")}
  <div class="vals"><div class="vl reveal"><b style="font-size:32px;font-family:var(--serif)">৩২</b><span>কারিগর</span></div><div class="vl reveal"><b style="font-size:32px;font-family:var(--serif)">১৮,০০০+</b><span>পণ্য পৌঁছেছে</span></div><div class="vl reveal"><b style="font-size:32px;font-family:var(--serif)">১,২০০+</b><span>Bespoke অর্ডার</span></div><div class="vl reveal"><b style="font-size:32px;font-family:var(--serif)">৪.৮/৫</b><span>গড় rating</span></div></div></div></section>
<section class="sec"><div class="wrap">{head("আমাদের প্রতিশ্রুতি", "যা আমরা <em>কখনো বদলাই না</em>")}{VALS}</div></section>''')

# ---- journal ----
ARTS = [('journal-care', 'journal1', 'চামড়ার ব্যাগের যত্ন: ৫টা সহজ নিয়ম', 'যত্ন', '৫ মিনিট', ['নরম শুকনো কাপড়ে প্রতিদিন ধুলা মুছুন — দাগ লাগলে ঘষবেন না, চাপ দিন।', '৩–৪ মাসে একবার leather conditioner দিন, ১ ঘণ্টা শুকিয়ে পালিশ করুন।', 'বৃষ্টিতে ভিজলে ভেতরে কাগজ ভরে ঘরের বাতাসে শুকান — রোদ বা hair dryer নয়।', 'ব্যবহার না করলে dust bag-এ রাখুন, প্লাস্টিকে নয়।', 'ভারী জিনিস দিয়ে লম্বা সময় ঝুলিয়ে রাখবেন না — হাতল টেনে যায়।']), ('journal-leather', 'insta2', 'Full-grain, top-grain, genuine — পার্থক্য কী?', 'চামড়া', '৪ মিনিট', ['Full-grain: চামড়ার সবচেয়ে উপরের স্তর পুরোটা রাখা — সবচেয়ে মজবুত, সময়ের সাথে আরও সুন্দর হয়।', 'Top-grain: উপরের স্তর একটু চেঁছে মসৃণ করা — দেখতে পরিষ্কার, কিন্তু কম টেকে।', '“Genuine leather”: নামে ভালো শোনালেও সাধারণত নিচের স্তরের, কম দামি চামড়া।', 'AUREN-এর সব ব্যাগ আর জুতা full-grain চামড়ায় বানানো (demo)।']), ('journal-commute', 'journal2', 'অফিসের জন্য সঠিক ব্যাগ বাছাই', 'Style', '৩ মিনিট', ['ল্যাপটপের মাপ আগে দেখুন — ১৪″ না ১৬″।', 'রিকশা-বাসে যাতায়াত হলে কাঁধে আড়াআড়ি messenger সবচেয়ে আরামদায়ক।', 'Meeting বেশি হলে structured briefcase — পরিচ্ছন্ন দেখায়।', 'রং: প্রথম ব্যাগ হলে cognac বা dark brown — সব পোশাকে মানায়।'])]
PAGES["journal.html"] = ("Journal", "AUREN Journal — চামড়ার যত্ন, চামড়া চেনা আর style-এর ছোট লেখা।",
 phero("Journal", "AUREN <em>Journal</em>", "চামড়ার যত্ন, চামড়া চেনা আর প্রতিদিনের style — workshop থেকে ছোট লেখা।") + f'''
<section style="padding-bottom:50px"><div class="wrap"><div class="jgrid">{"".join(f'<article class="jcard reveal"><a href="{fn}.html" tabindex="-1" aria-hidden="true">{ph(img, t, 800, 500)}</a><div class="jb"><span class="cat-l">{tag} · {mins}</span><h2><a href="{fn}.html">{t}</a></h2><p>{pts[0]}</p><a class="more" href="{fn}.html">পড়ুন →</a></div></article>' for fn, img, t, tag, mins, pts in ARTS)}</div></div></section>''')
for fn, img, t, tag, mins, pts in ARTS:
    PAGES[fn + ".html"] = (t, t + " — AUREN Journal।", f'''<section class="phero"><div class="wrap"><ol class="crumb" aria-label="আপনি এখানে"><li><a href="index.html">হোম</a></li><li><a href="journal.html">Journal</a></li><li aria-current="page">{tag}</li></ol><h1>{t}</h1><p>{tag} · পড়তে {mins} (demo লেখা)</p></div></section>
<section style="padding-bottom:50px"><div class="wrap" style="max-width:820px">{ph(img, t, 1400, 800, lazy=False)}
  <div class="prose" style="padding:24px 0 0"><ol>{"".join(f"<li>{x}</li>" for x in pts)}</ol>
  <p><a class="btn btn-green" href="shop.html">পণ্য দেখুন →</a> <a class="btn btn-line" href="journal.html">← সব লেখা</a></p></div></div></section>''')

# ---- contact ----
CONTACT_JS = r'''
(function(){ const $ = id => document.getElementById(id);
  $("m-send").addEventListener("click", () => { const n = $("m-name").value.trim(), p = $("m-phone").value.trim(), m = $("m-msg").value.trim();
    if (!n || !p || !m) { $("m-err").hidden = false; return; } $("m-err").hidden = true;
    MR.adminSave("auren-admin:msgs", { id: "MS-" + String(Date.now()).slice(-5), name: n, phone: p, topic: $("m-topic").value, msg: m });
    ["m-name", "m-phone", "m-msg"].forEach(x => $(x).value = ""); $("m-ok").hidden = false; });
})();'''
PAGES["contact.html"] = ("যোগাযোগ", "AUREN-এর সাথে যোগাযোগ — ফোন, WhatsApp, ইমেইল বা atelier showroom।",
 phero("যোগাযোগ", "কথা বলুন <em>আমাদের সাথে</em>", "অর্ডার, bespoke, সাইজ বদল বা মেরামত — আমরা সাধারণত ১ ঘণ্টার মধ্যে উত্তর দিই।") + f'''
<section><div class="wrap cgrid">
  <div class="box reveal"><h2>বার্তা পাঠান</h2><form class="form" onsubmit="return false" novalidate>
    <div class="fld"><label for="m-name">নাম</label><input id="m-name" autocomplete="name"></div>
    <div class="fld"><label for="m-phone">মোবাইল নম্বর</label><input id="m-phone" type="tel" inputmode="tel" autocomplete="tel" placeholder="01XXXXXXXXX"></div>
    <div class="fld full"><label for="m-topic">বিষয়</label><select id="m-topic"><option>অর্ডার নিয়ে প্রশ্ন</option><option>Bespoke</option><option>জুতার সাইজ বদল</option><option>মেরামত</option><option>ফেরত বা বদল</option><option>অন্য কিছু</option></select></div>
    <div class="fld full"><label for="m-msg">বার্তা</label><textarea id="m-msg"></textarea></div>
    <p class="err full" id="m-err" hidden>নাম, মোবাইল আর বার্তা লিখুন।</p>
    <button class="btn btn-green full" type="button" id="m-send">বার্তা পাঠান</button>
    <p class="full" id="m-ok" hidden style="margin:0;color:var(--ok);font-weight:700">ধন্যবাদ! শীঘ্রই উত্তর দেব। (demo — কোথাও পাঠানো হয়নি) <a href="admin.html#demo">🔐 Admin panel-এ দেখুন →</a></p></form></div>
  <div class="cinfo reveal">
    <div class="c"><i>{ic("phone", 22)}</i><div><b>অর্ডার করতে কল করুন</b><a href="tel:+8801XXXXXXXXX" data-tel data-phone>01XXX-XXXXXX</a></div></div>
    <div class="c"><i>{ic("wa", 22)}</i><div><b>WhatsApp</b><a href="#" data-wa>WhatsApp-এ মেসেজ দিন</a></div></div>
    <div class="c"><i>{ic("mail", 22)}</i><div><b>ইমেইল</b><a href="mailto:hello@auren.shop">hello@auren.shop</a></div></div>
    <div class="c"><i>{ic("pin", 22)}</i><div><b>Showroom ও workshop</b><span>বাড়ি ১৪, রোড ৭ (demo), ধানমন্ডি, ঢাকা-১২০৫</span></div></div>
    <div class="c"><i>{ic("clock", 22)}</i><div><b>খোলা থাকে</b><span>প্রতিদিন সকাল ১০টা – রাত ৮টা</span></div></div>
  </div>
</div></section>''', CONTACT_JS)

# ---- faq / shipping / legal ----
PAGES["faq.html"] = ("প্রশ্নোত্তর", "AUREN নিয়ে সাধারণ প্রশ্ন — ডেলিভারি, জুতার সাইজ, bespoke, payment, warranty, ফেরত।",
 phero("প্রশ্নোত্তর", "সাধারণ <em>প্রশ্নোত্তর</em>", "উত্তর না পেলে কল করুন বা WhatsApp করুন।") + f'<section style="padding-bottom:80px"><div class="wrap">{faq_html(FAQ)}</div></section>')
NOTE = '<p class="note">Demo template — আসল website-এ দোকানের নিজের নীতি বসবে।</p>'
PAGES["shipping.html"] = ("Shipping ও Return", "AUREN-এর ডেলিভারি চার্জ, সময়, warranty আর ফেরতের নিয়ম।",
 phero("Shipping ও Return", "ডেলিভারি আর <em>ফেরতের নিয়ম</em>") + f'''
<section style="padding-bottom:80px"><div class="wrap prose">{NOTE}
<h2>ডেলিভারি চার্জ ও সময়</h2><p>ঢাকার ভেতরে ৳৮০ (১–২ দিন), ঢাকার বাইরে ৳১৫০ (২–৪ দিন)। ৳৫,০০০-এর বেশি কেনাকাটায় সারাদেশে ডেলিভারি ফ্রি।</p>
<h2>Packaging</h2><p>প্রতিটা পণ্য কাপড়ের dust bag আর শক্ত উপহারের বাক্সে।</p>
<h2>ত্রুটি বা ভুল পণ্য</h2><p>ডেলিভারির সময় খুলে দেখুন। সেলাই বা hardware-এ ত্রুটি, বা ভুল পণ্য হলে ছবি তুলে ২৪ ঘণ্টার মধ্যে জানান — বিনা খরচে বদলে দেব।</p><h2>Warranty</h2><p>সেলাই আর hardware-এ ১ বছরের warranty (demo) — বিনা খরচে মেরামত।</p>
<h2>ফেরত</h2><p>ব্যবহার না করা, আসল বাক্সে থাকা পণ্য ৭ দিনের মধ্যে ফেরত দেওয়া যায়। টাকা ৩–৫ কর্মদিবসে bKash/Nagad বা ব্যাংকে ফেরত।</p>
<h2>যা ফেরত হয় না</h2><p>নাম খোদাই করা বা অর্ডারে বানানো (custom) পণ্য, আর sale-এ কেনা পণ্য।</p></div></section>''')
PAGES["privacy.html"] = ("গোপনীয়তা নীতি", "AUREN-এর গোপনীয়তা নীতি — কোন তথ্য নিই, কেন, কীভাবে রাখি।",
 phero("গোপনীয়তা নীতি", "গোপনীয়তা <em>নীতি</em>") + f'''
<section style="padding-bottom:80px"><div class="wrap prose">{NOTE}
<h2>১. কোন তথ্য নিই</h2><p>অর্ডারের জন্য নাম, মোবাইল, ঠিকানা; newsletter-এর জন্য ইমেইল; যোগাযোগ form-এ লেখা বার্তা।</p>
<h2>২. কেন নিই</h2><p>অর্ডার পৌঁছানো, নিশ্চিত করতে কল, আর আপনি চাইলে অফারের খবর পাঠাতে।</p>
<h2>৩. কার সাথে শেয়ার করি</h2><p>শুধু courier-এর সাথে ডেলিভারির জন্য দরকারি তথ্য। কখনো বিক্রি করি না।</p>
<h2>৪. Cart ও পছন্দের তালিকা</h2><p>আপনার browser-এই জমা থাকে, আমাদের server-এ যায় না।</p>
<h2>৫. আপনার অধিকার</h2><p>তথ্য দেখতে, ঠিক করতে বা মুছতে বলতে পারেন — <a href="contact.html">যোগাযোগ করুন</a>।</p></div></section>''')
PAGES["terms.html"] = ("শর্তাবলি", "AUREN-এ কেনাকাটার শর্তাবলি — দাম, অর্ডার, payment, ডেলিভারি।",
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
  [r"^(AU-\S+) · (\S+)$", "$1 · $2"],
  [r"^পছন্দের তালিকায় রাখুন: (.+)$", "Add to wishlist: $1"], [r"^পছন্দের তালিকা থেকে সরান: (.+)$", "Remove from wishlist: $1"],
  [r"^Cart-এ যোগ করুন: (.+)$", "Add to cart: $1"],
  [r"^\((\S+) রিভিউ, demo\)$", "($1 reviews, demo)"], [r"^· (\S+) রিভিউ \(demo\)$", "· $1 reviews (demo)"],
  [r"^(.+) \| AUREN \(Demo\)$", "$1 | AUREN (Demo)"],
  [r"^(.+?) — (.+) দাম (\S+)। AUREN, Cash on Delivery।$", "$1 — $2 Price $3. AUREN, Cash on Delivery."],
  [r"^মাত্র (\S+)টা বাকি — তাড়াতাড়ি করুন$", "Only $1 left — hurry"], [r"^(\S+)% ছাড়$", "$1% off"], [r"^-(\S+)%$", "-$1%"],
  [r"^(.+) · (.+)$", "$1 · $2"], [r"^(.+) ×(\S+)$", "$1 ×$2"],
  [r"^✓ (.+)$", "✓ $1"],
  [r"^(.+) \((.+)\)$", "$1 ($2)"],
  [r"^Instagram post (\S+) \(demo\)$", "Instagram post $1 (demo)"], [r"^(.+) — AUREN Journal।$", "$1 — AUREN Journal."],
  [r"^(.+) · পড়তে (\S+) মিনিট \(demo লেখা\)$", "$1 · $2 min read (demo article)"], [r"^(\S+) মিনিট$", "$1 min"],
  [r"^ছবি (\S+)$", "Image $1"], [r"^(\S+) তারা$", "$1 stars"],
]
I18N_KIT = (ROOT / "templates" / "i18n" / "i18n.js").read_text(encoding="utf-8")
I18N_JS = "window.I18N = " + json.dumps({"key": "auren-lang", "dict": I18N_DICT, "rx": I18N_RX, "blocks": I18N_BLOCKS}, ensure_ascii=False).replace("</", "<\\/") + ";\n" + I18N_KIT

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
