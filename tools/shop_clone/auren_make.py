"""Kaaru shop engine থেকে AUREN বানায় (charcoal header + centered serif logo reference)। repo root থেকে: python3 tools/shop_clone/auren_make.py"""
import pathlib, re
s = pathlib.Path('demos/kaaru-leather/src/build.py').read_text(encoding='utf-8')
def R(old, new, cnt=1):
    global s
    c = s.count(old); assert c == cnt, (c, old[:90]); s = s.replace(old, new)
def cut(a, b, new):
    global s
    i = s.index(a); j = s.index(b, i); s = s[:i] + new + s[j:]
exec(open('tools/shop_clone/auren_data.py', encoding='utf-8').read())
R('"""Kaaru — হাতে বানানো চামড়ার ব্যাগ, e-commerce demo (multi-page). Reference: সাদা/ivory luxury handbag shop (বড় watermark, কালো বোতাম)।\nব্যবহার (repo root থেকে):  python3 demos/kaaru-leather/src/build.py',
  '"""AUREN — প্রিমিয়াম চামড়ার ব্যাগ ও জুতা, e-commerce demo (multi-page). Reference: charcoal header-এ মাঝখানে serif logo, Collections, Featured, Story, Instagram feed।\nব্যবহার (repo root থেকে):  python3 demos/auren-leather/src/build.py')
R('BRAND = "Kaaru"', 'BRAND = "AUREN"')
MARK_NEW = '<path d="M6 19 12 5l6 14"/><path d="M8.6 13.5h6.8"/>'
s = re.sub(r"(MARK = '<svg[^>]*>).*?(</svg>')", lambda m: m.group(1) + MARK_NEW + m.group(2), s, count=1)
cut('# ---------------- data ----------------', '# ---------------- layout ----------------', DATA + '\n')
# global renames
s = s.replace('kaaru-', 'auren-').replace('"KR-"', '"AU-"').replace('KR-DEMO', 'AU-DEMO').replace('যেমন KR-12345', 'যেমন AU-12345').replace('(KR-\\S+)', '(AU-\\S+)')
s = s.replace('Kaaru (Demo)', 'AUREN (Demo)').replace('Kaaru, Cash on Delivery', 'AUREN, Cash on Delivery')
s = s.replace('Kaaru', 'AUREN')
R('KAARU10: { t: "p", v: 10, min: 0, l: "প্রথম অর্ডারে ১০% ছাড়" }, GIFT500: { t: "f", v: 500, min: 5000, l: "৳৫,০০০+ কেনাকাটায় ৳৫০০ ছাড়" }',
  'AUREN15: { t: "p", v: 15, min: 0, l: "Sign up অফার — ১৫% ছাড়" }, SAVE1000: { t: "f", v: 1000, min: 10000, l: "৳১০,০০০+ কেনাকাটায় ৳১,০০০ ছাড়" }')
R('"এই code কাজ করছে না। চেষ্টা করুন: KAARU10"', '"এই code কাজ করছে না। চেষ্টা করুন: AUREN15"')
R('items: "Everyday চামড়ার Tote (Cognac) ×১", total: 8950', 'items: "Classic Briefcase (Cognac) ×১", total: 14500')
# header
NAVNEW = '''NAV = [("shop.html", "Shop"), ("shop.html#cat-men", "পুরুষ"), ("shop.html#cat-women", "নারী"), ("bespoke.html", "Bespoke"), ("journal.html", "Journal"), ("about.html", "About")]

def header(cur):
    def a(h, l): return f'<a href="{h}"{" aria-current=\\"page\\"" if cur == h or (h == "shop.html" and cur.startswith("product-")) or (h == "journal.html" and cur.startswith("journal-")) else ""}>{l}</a>'
    return f\'\'\'<div class="topbar">৳৫,০০০-এর বেশি কেনাকাটায় <b>ডেলিভারি ফ্রি</b> · অর্ডার করতে কল করুন: <a href="tel:+8801XXXXXXXXX" data-tel><b data-phone>01XXX-XXXXXX</b></a></div>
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
</div></header>\'\'\'

'''
cut('NAV = [', 'SOCIAL = ', NAVNEW)
if '"user":' not in s:
    R('\nI = {\n', '\nI = {\n "user": \'<circle cx="12" cy="8" r="4"/><path d="M4 21c1.5-4 4.5-6 8-6s6.5 2 8 6"/>\',')
# footer
FOOTNEW = '''FOOT = f\'\'\'<footer class="ft"><div class="wrap">
  <div class="fgrid">
    <div><h3>Company</h3><ul><li><a href="about.html">About — আমাদের গল্প</a></li><li><a href="journal.html">Journal</a></li><li><a href="bespoke.html">Bespoke</a></li><li><a href="contact.html">যোগাযোগ</a></li></ul></div>
    <div><h3>Support</h3><ul><li><a href="track.html">অর্ডার ট্র্যাক করুন</a></li><li><a href="shipping.html">Shipping ও Return</a></li><li><a href="faq.html">প্রশ্নোত্তর</a></li><li><a href="wishlist.html">পছন্দের তালিকা</a></li></ul></div>
    <div><h3>Legal</h3><ul><li><a href="privacy.html">গোপনীয়তা নীতি</a></li><li><a href="terms.html">শর্তাবলি</a></li><li><a href="admin.html">Admin panel (demo)</a></li></ul></div>
    <div class="fsign"><h3>Sign up করুন, ১৫% ছাড় পান</h3><p>নতুন collection আর অফারের খবর — মাসে ২টা ইমেইল।</p>
      <form class="nf" id="nf" novalidate><label class="sr-only" for="nf-mail">আপনার ইমেইল</label><input id="nf-mail" type="email" autocomplete="email" placeholder="আপনার ইমেইল ঠিকানা"><button class="btn btn-clay" type="submit">Sign up</button></form>
      <p style="margin:12px 0 0">📍 বাড়ি ১৪, রোড ৭ (demo), ধানমন্ডি, ঢাকা-১২০৫</p></div>
  </div>
  <div class="fbar"><span>© <span id="yr">২০২৬</span> <span data-brand-name>{BRAND}</span>। সর্বস্বত্ব সংরক্ষিত। · Designed &amp; developed by <a href="https://www.banglaai.io" target="_blank" rel="noopener" style="font-weight:600;text-decoration:underline">www.banglaai.io</a></span>
    <div class="pay" aria-label="Payment মাধ্যম"><span>COD</span><span>bKash</span><span>Nagad</span><span>VISA</span><span>Mastercard</span></div>{SOCIAL}</div>
</div></footer>
'''
cut('FOOT = f', '<a class="fab"', FOOTNEW)
# card: full-width add button
R('''    add = f'<button class="add" type="button" data-add="{p["id"]}" aria-label="Cart-এ যোগ করুন: {p["n"]}">{ic("plus", 20, 2.4)}</button>' if p["stock"] else '<span class="oos">শীঘ্রই আসছে</span>\'''',
  '''    add = f'<button class="add add-full" type="button" data-add="{p["id"]}" aria-label="Cart-এ যোগ করুন: {p["n"]}">+ Cart-এ যোগ করুন</button>' if p["stock"] else '<span class="oos add-full">শীঘ্রই আসছে</span>\'''')
R('''<div class="pr"><span class="price">{tk(p["p"])}{f"<s>{tk(p['o'])}</s>" if p["o"] else ""}</span>{add}</div></div></article>''',
  '''<div class="pr"><span class="price">{tk(p["p"])}{f"<s>{tk(p['o'])}</s>" if p["o"] else ""}</span><span class="st5" aria-hidden="true">{stars(p["r"])}</span></div>{add}</div></article>''')
# page head fonts unchanged (Noto Sans Bengali / Cormorant / Plus Jakarta)
R('<meta name="theme-color" content="#1B1917">', '<meta name="theme-color" content="#2B2A28">')
# HOME
HOME = r'''PAGES = {}
FEAT = [PI[i] for i in ["briefcase", "luna", "folio", "loafer", "tote", "chelsea", "holdall", "wallet"]]
INSTA = ["insta1", "insta2", "insta3", "insta4", "insta5"]
# ---- home ----
PAGES["index.html"] = ("প্রিমিয়াম চামড়ার ব্যাগ ও জুতা — Leather Shop", "AUREN — ঢাকায় হাতে বানানো full-grain চামড়ার briefcase, tote, crossbody, loafer আর boot। Bespoke অর্ডার, সারাদেশে ডেলিভারি, Cash on Delivery।", f\'\'\'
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
<section class="sec"><div class="wrap">{head("ক্রেতাদের কথা", "তাঁরা <em>কী বলছেন</em>", "Demo — কাল্পনিক রিভিউ; আসল website-এ ক্রেতাদের আসল রিভিউ বসবে।")}{QUOTES}</div></section>\'\'\')

'''
cut('PAGES = {}', '# ---- shop (All Products) ----', HOME)
R('PAGES["shop.html"] = ("সব পণ্য", "AUREN-এর সব পণ্য — tote, কাঁধের ব্যাগ, crossbody, clutch, backpack, ওয়ালেট আর বেল্ট। ধরন, দাম আর জনপ্রিয়তা অনুযায়ী খুঁজুন।"',
  'PAGES["shop.html"] = ("সব পণ্য", "AUREN-এর সব পণ্য — নারী ও পুরুষদের ব্যাগ, accessories আর জুতা। ধরন, দাম আর জনপ্রিয়তা অনুযায়ী খুঁজুন।"')
R('<p>হাতে সেলাই করা full-grain চামড়ার ব্যাগ আর ছোট জিনিস — অফিস, দাওয়াত, ভ্রমণ আর উপহারের জন্য।</p>', '<p>হাতে বানানো full-grain চামড়ার ব্যাগ, accessories আর জুতা — নারী ও পুরুষ দুজনের জন্য।</p>')
R('MAXP = 13000', 'MAXP = 16000')
R('<div class="opt"><b>মাপ</b><div class="sw" role="group" aria-label="মাপ">', '<div class="opt"><b>মাপ / সাইজ</b><div class="sw" role="group" aria-label="মাপ বা সাইজ">')
R('<div><i>{ic("shield", 20)}</i>১ বছরের warranty (demo)</div>', '<div><i>{ic("shield", 20)}</i>১ বছরের warranty (demo)</div>')
# gifts -> bespoke
BESP = '''# ---- bespoke ----
BESP_JS = r\'\'\'
(function(){ const $ = id => document.getElementById(id);
  $("b-send").addEventListener("click", () => { const n = $("b-name").value.trim(), p = $("b-phone").value.trim().replace(/\\D/g, "");
    if (!n || !/^01\\d{9}$/.test(p)) { $("b-err").hidden = false; return; } $("b-err").hidden = true;
    MR.adminSave("auren-admin:bespoke", { id: "BS-" + String(Date.now()).slice(-5), name: n, phone: p, kind: $("b-kind").value, leather: $("b-leather").value, color: $("b-color").value, budget: $("b-budget").value, note: $("b-note").value.trim() || "—" });
    ["b-name", "b-phone", "b-note"].forEach(x => $(x).value = ""); $("b-ok").hidden = false; });
})();\'\'\'
PAGES["bespoke.html"] = ("Bespoke — নিজের মাপে", "AUREN Bespoke — আপনার মাপ, চামড়া, রং আর নামের অক্ষরে বানানো ব্যাগ বা জুতা। ৩–৪ সপ্তাহে তৈরি।",
 phero("Bespoke", "নিজের মাপে, <em>নিজের পছন্দে</em>", "ব্যাগের মাপ আর ভেতরের ঘর, চামড়া আর রং, নামের অক্ষর — অথবা পায়ের মাপে বানানো জুতা।") + f\'\'\'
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
</form></div></div></section>\'\'\', BESP_JS)

'''
cut('# ---- gifts ----', '# ---- about ----', BESP)
# about
cut('# ---- about ----', '# ---- care ----', '''# ---- about ----
PAGES["about.html"] = ("About — আমাদের গল্প", "AUREN-এর গল্প — হাজারীবাগের দুই প্রজন্মের কারিগর আর দেশের full-grain চামড়া।",
 phero("About", "ঢাকায় বানানো, <em>বহু বছর চলে</em>", "২০১৬ সালে একটা ছোট workshop থেকে শুরু (demo) — আজ ৩২ জন কারিগর।") + f\'\'\'
<section style="padding-bottom:40px"><div class="wrap split">
  <div class="reveal">{ph("story", "Workshop-এর টেবিলে চামড়া কাটছেন আর সেলাই করছেন দুইজন কারিগর", 1400, 800, lazy=False)}</div>
  <div class="reveal"><span class="eyebrow">শুরুর কথা</span><h2 class="h2">বাবার workshop থেকে <em>আজকের AUREN</em></h2>
    <p style="color:var(--muted)">আমাদের প্রতিষ্ঠাতার বাবা ৩০ বছর হাজারীবাগে জুতা বানিয়েছেন। সেই হাতের কাজ আর আধুনিক নকশা মিলিয়ে শুরু হয় AUREN।</p>
    <p style="color:var(--muted)">দেশের ট্যানারির full-grain চামড়া, brass hardware আর হাতের সেলাই — সস্তা জিনিস নয়, বহু বছর চলে এমন জিনিস বানাই।</p></div>
</div></section>
<section class="sec white"><div class="wrap">{head("সংখ্যায় AUREN", "আমাদের <em>পথচলা</em>", "(Demo সংখ্যা)")}
  <div class="vals"><div class="vl reveal"><b style="font-size:32px;font-family:var(--serif)">৩২</b><span>কারিগর</span></div><div class="vl reveal"><b style="font-size:32px;font-family:var(--serif)">১৮,০০০+</b><span>পণ্য পৌঁছেছে</span></div><div class="vl reveal"><b style="font-size:32px;font-family:var(--serif)">১,২০০+</b><span>Bespoke অর্ডার</span></div><div class="vl reveal"><b style="font-size:32px;font-family:var(--serif)">৪.৮/৫</b><span>গড় rating</span></div></div></div></section>
<section class="sec"><div class="wrap">{head("আমাদের প্রতিশ্রুতি", "যা আমরা <em>কখনো বদলাই না</em>")}{VALS}</div></section>\'\'\')

''')
# care -> journal
ARTS = [("journal-care", "journal1", "চামড়ার ব্যাগের যত্ন: ৫টা সহজ নিয়ম", "যত্ন", "৫ মিনিট",
         ["নরম শুকনো কাপড়ে প্রতিদিন ধুলা মুছুন — দাগ লাগলে ঘষবেন না, চাপ দিন।", "৩–৪ মাসে একবার leather conditioner দিন, ১ ঘণ্টা শুকিয়ে পালিশ করুন।", "বৃষ্টিতে ভিজলে ভেতরে কাগজ ভরে ঘরের বাতাসে শুকান — রোদ বা hair dryer নয়।", "ব্যবহার না করলে dust bag-এ রাখুন, প্লাস্টিকে নয়।", "ভারী জিনিস দিয়ে লম্বা সময় ঝুলিয়ে রাখবেন না — হাতল টেনে যায়।"]),
        ("journal-leather", "insta2", "Full-grain, top-grain, genuine — পার্থক্য কী?", "চামড়া", "৪ মিনিট",
         ["Full-grain: চামড়ার সবচেয়ে উপরের স্তর পুরোটা রাখা — সবচেয়ে মজবুত, সময়ের সাথে আরও সুন্দর হয়।", "Top-grain: উপরের স্তর একটু চেঁছে মসৃণ করা — দেখতে পরিষ্কার, কিন্তু কম টেকে।", "“Genuine leather”: নামে ভালো শোনালেও সাধারণত নিচের স্তরের, কম দামি চামড়া।", "AUREN-এর সব ব্যাগ আর জুতা full-grain চামড়ায় বানানো (demo)।"]),
        ("journal-commute", "journal2", "অফিসের জন্য সঠিক ব্যাগ বাছাই", "Style", "৩ মিনিট",
         ["ল্যাপটপের মাপ আগে দেখুন — ১৪″ না ১৬″।", "রিকশা-বাসে যাতায়াত হলে কাঁধে আড়াআড়ি messenger সবচেয়ে আরামদায়ক।", "Meeting বেশি হলে structured briefcase — পরিচ্ছন্ন দেখায়।", "রং: প্রথম ব্যাগ হলে cognac বা dark brown — সব পোশাকে মানায়।"])]
JOUR = '''# ---- journal ----
ARTS = ''' + repr(ARTS) + '''
PAGES["journal.html"] = ("Journal", "AUREN Journal — চামড়ার যত্ন, চামড়া চেনা আর style-এর ছোট লেখা।",
 phero("Journal", "AUREN <em>Journal</em>", "চামড়ার যত্ন, চামড়া চেনা আর প্রতিদিনের style — workshop থেকে ছোট লেখা।") + f\'\'\'
<section style="padding-bottom:50px"><div class="wrap"><div class="jgrid">{"".join(f'<article class="jcard reveal"><a href="{fn}.html" tabindex="-1" aria-hidden="true">{ph(img, t, 800, 500)}</a><div class="jb"><span class="cat-l">{tag} · {mins}</span><h2><a href="{fn}.html">{t}</a></h2><p>{pts[0]}</p><a class="more" href="{fn}.html">পড়ুন →</a></div></article>' for fn, img, t, tag, mins, pts in ARTS)}</div></div></section>\'\'\')
for fn, img, t, tag, mins, pts in ARTS:
    PAGES[fn + ".html"] = (t, t + " — AUREN Journal।", f\'\'\'<section class="phero"><div class="wrap"><ol class="crumb" aria-label="আপনি এখানে"><li><a href="index.html">হোম</a></li><li><a href="journal.html">Journal</a></li><li aria-current="page">{tag}</li></ol><h1>{t}</h1><p>{tag} · পড়তে {mins} (demo লেখা)</p></div></section>
<section style="padding-bottom:50px"><div class="wrap" style="max-width:820px">{ph(img, t, 1400, 800, lazy=False)}
  <div class="prose" style="padding:24px 0 0"><ol>{"".join(f"<li>{x}</li>" for x in pts)}</ol>
  <p><a class="btn btn-green" href="shop.html">পণ্য দেখুন →</a> <a class="btn btn-line" href="journal.html">← সব লেখা</a></p></div></div></section>\'\'\')

'''
cut('# ---- care ----', '# ---- contact ----', JOUR)
R('"অর্ডার, নাম খোদাই, মেরামত বা corporate gift — আমরা সাধারণত ১ ঘণ্টার মধ্যে উত্তর দিই।"', '"অর্ডার, bespoke, সাইজ বদল বা মেরামত — আমরা সাধারণত ১ ঘণ্টার মধ্যে উত্তর দিই।"')
R('<option>অর্ডার নিয়ে প্রশ্ন</option><option>নাম খোদাই / custom</option><option>মেরামত</option><option>Corporate উপহার</option><option>ফেরত বা বদল</option><option>অন্য কিছু</option>', '<option>অর্ডার নিয়ে প্রশ্ন</option><option>Bespoke</option><option>জুতার সাইজ বদল</option><option>মেরামত</option><option>ফেরত বা বদল</option><option>অন্য কিছু</option>')
R('<a href="mailto:hello@kaaru.shop">hello@kaaru.shop</a>' if 'kaaru.shop' in s else '<a href="mailto:hello@auren.shop">hello@auren.shop</a>', '<a href="mailto:hello@auren.shop">hello@auren.shop</a>') if True else None
s = s.replace('kaaru.shop', 'auren.shop')
R('<b>Atelier showroom</b><span>বাড়ি ৮, রোড ২৭ (demo), গুলশান-১, ঢাকা-১২১২</span>', '<b>Showroom ও workshop</b><span>বাড়ি ১৪, রোড ৭ (demo), ধানমন্ডি, ঢাকা-১২০৫</span>')
s = s.replace('"AUREN নিয়ে সাধারণ প্রশ্ন — ডেলিভারি, চামড়া, payment, নাম খোদাই, warranty, ফেরত।"', '"AUREN নিয়ে সাধারণ প্রশ্ন — ডেলিভারি, জুতার সাইজ, bespoke, payment, warranty, ফেরত।"')
s = s.replace("\\'\\'\\'", "'''")
out = pathlib.Path('demos/auren-leather/src/build.py'); out.parent.mkdir(parents=True, exist_ok=True); out.write_text(s, encoding='utf-8')
left = [w for w in ["Kaaru", "kaaru", "KAARU", "gifts.html", "care.html", "Atelier", "watermark"] if w in s]
print("written; leftovers:", left)
