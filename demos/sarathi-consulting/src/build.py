"""Sarathi Advisory — multi-page business website builder.
একই header/footer/CSS দিয়ে সব page বানায়। Footer-এর প্রতিটা লিংক = আলাদা page।
ব্যবহার (repo root থেকে):
  python3 demos/sarathi-consulting/src/build.py
  python3 tools/add_themekit.py-এর কাজ build নিজেই করে (সব page-এ)
"""
import pathlib, subprocess, sys, html, json
SRC = pathlib.Path(__file__).resolve().parent
OUT = SRC.parent
ROOT = OUT.parent.parent
CSS = (SRC / "style.css").read_text(encoding="utf-8") + "\n" + (SRC / "extra.css").read_text(encoding="utf-8")
BRAND = "Sarathi Advisory"

MARK = '<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 18l7-12 7 12"/><path d="M8.5 13h7"/></svg>'
I = {  # icons
 "target": '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1"/>',
 "ledger": '<rect x="4" y="3" width="16" height="18" rx="2"/><path d="M8 7h8M8 11h8M8 15h5"/>',
 "people": '<circle cx="9" cy="8" r="3"/><circle cx="17" cy="9" r="2.5"/><path d="M3 20c.5-3.5 3-5.5 6-5.5s5.5 2 6 5.5M14.5 15c3 0 5.2 1.6 6 4.8"/>',
 "screen": '<rect x="3" y="4" width="18" height="12" rx="2"/><path d="M8 20h8M12 16v4"/>',
 "globe": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a14 14 0 0 1 0 18M12 3a14 14 0 0 0 0 18"/>',
 "shield": '<path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/><path d="M8.5 12l2.5 2.5 4.5-5"/>',
 "phone": '<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/>',
 "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>',
 "pin": '<path d="M12 21s-7-5.6-7-11a7 7 0 0 1 14 0c0 5.4-7 11-7 11z"/><circle cx="12" cy="10" r="2.5"/>',
 "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 "wa": '<path d="M3.5 20.5l1.3-4.3A8.3 8.3 0 1 1 8 19.3z"/>',
 "chart": '<path d="M3 20h18M6 16V9M11 16V5M16 16v-4M21 16V8"/>',
 "user": '<circle cx="12" cy="8" r="4"/><path d="M4 21c1-4.5 4.5-7 8-7s7 2.5 8 7"/>',
}
def ic(name, s=24, w=2): return f'<svg width="{s}" height="{s}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{I[name]}</svg>'
def ph(src, alt, w, h, icon="chart", lazy=True, extra=""):
    return f'<div class="ph"{extra}><span class="pi">{ic(icon, 90, 1)}</span><img src="img/{src}.webp" alt="{alt}" width="{w}" height="{h}"{" loading=\"lazy\"" if lazy else ""} onerror="this.remove()"></div>'

# ---------------- services ----------------
SERVICES = [
 dict(slug="strategy", name="Business Strategy", icon="target", short="কোথায় দাঁড়িয়ে আছেন আর কোথায় যেতে চান — পরিষ্কার roadmap।",
      hero="ব্যবসা কোন দিকে যাবে — <em>লিখিত, পরিষ্কার পরিকল্পনা</em>",
      intro="বাজার, প্রতিযোগী আর আপনার নিজের শক্তি-দুর্বলতা দেখে ৩ বছরের growth roadmap বানাই — যেটা টিম বুঝবে আর মেনে চলতে পারবে।",
      who=["নতুন শাখা বা পণ্য আনতে চান", "বিক্রি বাড়ছে কিন্তু লাভ বাড়ছে না", "পারিবারিক ব্যবসায় পরের প্রজন্ম আসছে", "বিনিয়োগকারীর জন্য business plan দরকার"],
      dlv=[("Market ও competitor রিপোর্ট", "কারা প্রতিযোগী, দাম আর অবস্থান কোথায়"), ("৩ বছরের growth plan", "বছর অনুযায়ী লক্ষ্য, খরচ আর দায়িত্ব"), ("KPI dashboard", "প্রতি মাসে কী মাপবেন — সহজ তালিকা")],
      time="৪–৬ সপ্তাহ", price="৳৮০,০০০ থেকে (প্রজেক্ট)",
      faq=[("ছোট ব্যবসার জন্যও কি strategy দরকার?", "হ্যাঁ — ছোট অবস্থাতেই পরিকল্পনা করলে বড় হওয়ার সময় ভুল কম হয়। আমাদের Starter পরিকল্পনা ছোট ব্যবসার মাপেই।"), ("পরিকল্পনা দেওয়ার পরে কি আপনারা থাকেন?", "চাইলে ত্রৈমাসিক review-তে থাকি — Growth প্যাকেজে এটা যুক্ত।")]),
 dict(slug="finance-tax", name="Finance ও Tax Compliance", icon="ledger", short="হিসাব গোছানো, VAT-Tax রিটার্ন আর audit-এর প্রস্তুতি।",
      hero="হিসাব গোছানো, <em>VAT-Tax নিয়ে আর দুশ্চিন্তা নয়</em>",
      intro="মাসিক বুককিপিং থেকে বছর শেষের audit — অভিজ্ঞ accountant টিম আপনার হিসাব সময়মতো, নিয়ম মেনে গুছিয়ে রাখে।",
      who=["হিসাব খাতায় বা ছড়ানো Excel-এ", "VAT/Tax রিটার্নে দেরি বা জরিমানা হয়েছে", "ব্যাংক loan-এর জন্য audited statement লাগবে", "RJSC-র বার্ষিক কাজ বাকি"],
      dlv=[("মাসিক হিসাব রিপোর্ট", "লাভ-ক্ষতি, cash flow, বকেয়া"), ("Compliance calendar", "কোন রিটার্ন কবে — আগেই reminder"), ("Audit-ready ফাইল", "কাগজপত্র গোছানো, auditor-এর প্রশ্নের উত্তর")],
      time="প্রথম মাসে setup, তারপর চলমান", price="৳১৫,০০০/মাস থেকে",
      faq=[("আমাদের software আছে, সেটাতেই কাজ করবেন?", "হ্যাঁ — Tally, QuickBooks বা যেকোনো software-এ কাজ করি; না থাকলে সহজ একটা বাছাই করে দিই।"), ("পুরনো বছরের হিসাবও গোছাবেন?", "করি — আলাদা quotation দিই, পুরনো কাগজ দেখে।")]),
 dict(slug="hr-policy", name="HR ও Policy", icon="people", short="নিয়োগ, বেতন কাঠামো আর শ্রম আইন মেনে policy।",
      hero="সঠিক মানুষ, পরিষ্কার নিয়ম — <em>মজবুত টিম</em>",
      intro="নিয়োগপত্র থেকে employee handbook, বেতন কাঠামো থেকে performance review — শ্রম আইন মেনে আপনার টিমের জন্য পরিষ্কার নিয়ম।",
      who=["টিম ১০ জন পার হয়েছে, নিয়ম লিখিত নেই", "বেতন বা promotion নিয়ে অসন্তোষ", "Buyer audit-এ HR কাগজ চাইছে", "ভালো কর্মী ধরে রাখা কঠিন হচ্ছে"],
      dlv=[("Employee handbook", "ছুটি, সময়, আচরণ — এক জায়গায়"), ("Salary band", "পদ অনুযায়ী বেতনের পরিসর"), ("Performance review", "বছরে ২ বার — সহজ ফরম আর পদ্ধতি")],
      time="৩–৫ সপ্তাহ", price="৳৬০,০০০ থেকে (প্রজেক্ট)",
      faq=[("শ্রম আইন অনুযায়ী হবে তো?", "হ্যাঁ — বাংলাদেশ শ্রম আইন ও প্রযোজ্য বিধি মেনে বানাই; দরকারে আইনজীবীর সাথে মিলিয়ে নিই।"), ("নিয়োগেও সাহায্য করেন?", "করি — job description, interview প্রশ্ন আর বাছাইয়ের পদ্ধতি বানিয়ে দিই।")]),
 dict(slug="digital", name="Digital Transformation", icon="screen", short="খাতা-কলম থেকে software — ERP, POS আর automation।",
      hero="খাতা-কলম থেকে <em>software-এ, ঝামেলা ছাড়া</em>",
      intro="কোন software আসলে দরকার, কোনটা নয় — বাছাই থেকে setup আর টিমকে training, পুরোটা আমরা দেখি।",
      who=["স্টক বা বিক্রির হিসাব মেলে না", "একাধিক শাখার তথ্য এক জায়গায় নেই", "কাগজের কাজে সময় নষ্ট হচ্ছে", "আগে software কিনে কাজে লাগেনি"],
      dlv=[("Software বাছাই রিপোর্ট", "৩টা বিকল্প, খরচ আর সুবিধা পাশাপাশি"), ("Setup ও data migration", "পুরনো তথ্য নতুন system-এ"), ("টিম training", "বাংলায় হাতে-কলমে, ভিডিওসহ")],
      time="৬–১০ সপ্তাহ", price="৳১,০০,০০০ থেকে (প্রজেক্ট)",
      faq=[("Software-এর দাম কি এতে ধরা?", "না — software-এর লাইসেন্স আলাদা; আমরা নিরপেক্ষভাবে বাছাই করে দিই, কোনো কোম্পানির commission নিই না।"), ("পরে সমস্যা হলে?", "৩ মাস ফ্রি support থাকে, তারপর চাইলে মাসিক support।")]),
 dict(slug="export", name="Export Readiness", icon="globe", short="বিদেশি buyer-এর জন্য কাগজপত্র, certificate আর pricing।",
      hero="বিদেশি buyer-এর জন্য <em>পুরোপুরি প্রস্তুত</em>",
      intro="প্রথম export order থেকে নিয়মিত shipment — documentation, buyer compliance আর সঠিক export pricing-এ সাহায্য।",
      who=["প্রথমবার export করতে চান", "Buyer compliance checklist বুঝতে কষ্ট", "Export-এর দাম হিসাব নিয়ে দ্বিধা", "Certificate বা license বাকি"],
      dlv=[("Buyer compliance checklist", "কোন কাগজ লাগবে, কোনটা আছে"), ("Export pricing sheet", "খরচ, শিপিং আর লাভ — FOB/CIF হিসাব"), ("Documentation সাহায্য", "Invoice, packing list, certificate")],
      time="৪–৮ সপ্তাহ", price="৳৭০,০০০ থেকে (প্রজেক্ট)",
      faq=[("Buyer খুঁজে দেন?", "সরাসরি buyer এনে দিই না — তবে buyer-এর সামনে যাওয়ার জন্য পুরো প্রস্তুতি আর কাগজ গুছিয়ে দিই।"), ("কোন পণ্যের জন্য?", "Garments accessories, হস্তশিল্প, খাদ্যপণ্য, চামড়া — পণ্য দেখে নিয়মকানুন মিলিয়ে কাজ করি।")]),
 dict(slug="iso-quality", name="ISO ও Quality System", icon="shield", short="ISO 9001/14001-এর documentation আর internal audit।",
      hero="ISO certification-এর <em>প্রস্তুতি, ধাপে ধাপে</em>",
      intro="Gap analysis থেকে certification audit — ISO 9001 (quality) ও ISO 14001 (environment)-এর documentation, training আর internal audit।",
      who=["Buyer ISO certificate চাইছে", "Tender-এ ISO শর্ত আছে", "Quality নিয়ে বারবার অভিযোগ", "আগে certificate নিয়েছিলেন, এখন renewal"],
      dlv=[("Gap analysis রিপোর্ট", "এখন কী আছে, কী লাগবে"), ("Quality manual ও procedure", "আপনার কাজের মাপে, অপ্রয়োজনীয় কাগজ ছাড়া"), ("Internal audit ও training", "Certification body আসার আগে mock audit")],
      time="৩–৬ মাস", price="৳১,২০,০০০ থেকে (প্রজেক্ট)",
      faq=[("Certificate কি আপনারা দেন?", "না — certificate দেয় স্বীকৃত certification body; আমরা আপনাকে audit পাস করার জন্য প্রস্তুত করি।"), ("কত সময় লাগে?", "প্রতিষ্ঠানের আকার অনুযায়ী সাধারণত ৩–৬ মাস।")]),
]
SV = {s["slug"]: s for s in SERVICES}

# ---------------- nav / layout ----------------
NAV = [("index.html", "হোম"), ("about.html", "আমাদের কথা"), ("services.html", "সেবা"), ("case-studies.html", "Case Study"), ("pricing.html", "প্যাকেজ"), ("contact.html", "যোগাযোগ")]

def header(cur):
    items = []
    for href, label in NAV:
        cur_attr = ' aria-current="page"' if (href == cur or (href == "services.html" and cur.startswith("service-"))) else ""
        if href == "services.html":
            sub = "".join(f'<a href="service-{s["slug"]}.html"{" aria-current=\"page\"" if cur == "service-" + s["slug"] + ".html" else ""}>{s["name"]}</a>' for s in SERVICES)
            items.append(f'<div class="dd"><a href="{href}"{cur_attr}>{label}</a><div class="dd-menu">{sub}</div></div>')
        else:
            items.append(f'<a href="{href}"{cur_attr}>{label}</a>')
    mob = "".join(f'<a href="{h}"{" aria-current=\"page\"" if h == cur else ""}>{l}</a>' for h, l in NAV + [("health-check.html", "Business Health Check"), ("faq.html", "প্রশ্নোত্তর")])
    return f'''<header id="top"><div class="wrap nav">
  <a class="logo" href="index.html"><span class="mk" data-brand-logo>{MARK}</span><span><span data-brand-name>{BRAND}</span><small>BUSINESS CONSULTING</small></span></a>
  <nav class="menu" aria-label="মেনু">{"".join(items)}</nav>
  <div class="nr">
    <button class="langbtn" type="button" data-i18n-toggle data-i18n-skip lang="en" aria-label="View in English">EN</button>
    <a class="btn btn-wine" href="contact.html">ফ্রি Consultation</a>
    <button class="burger" type="button" id="burger" aria-expanded="false" aria-controls="mnav" aria-label="মেনু খুলুন"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg></button>
  </div>
  <nav class="mnav" id="mnav" aria-label="মোবাইল মেনু">{mob}</nav>
</div></header>'''

FOOT = f'''<footer><div class="wrap">
  <div class="fgrid">
    <div><a class="logo" href="index.html"><span class="mk" data-brand-logo>{MARK}</span><span><span data-brand-name>{BRAND}</span><small>BUSINESS CONSULTING</small></span></a>
      <p style="margin:12px 0 0;max-width:340px">ছোট ও মাঝারি ব্যবসার strategy, finance, HR আর compliance-এর বিশ্বস্ত সারথি।</p>
      <div class="social" aria-label="Social media">
        <a class="s-fb" href="#" aria-label="Facebook"><svg width="20" height="20" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M13.5 21v-7.5h2.5l.4-3h-2.9V8.6c0-.9.3-1.5 1.5-1.5h1.5V4.4c-.3 0-1.2-.1-2.3-.1-2.3 0-3.8 1.4-3.8 3.9v2.3H7.9v3h2.5V21z"/></svg></a>
        <a class="s-in" href="#" aria-label="LinkedIn"><svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M4.5 3.5a2 2 0 1 1 0 4 2 2 0 0 1 0-4zM3 9h3v12H3zM9 9h2.9v1.7h.1c.4-.8 1.4-1.9 3.1-1.9 3.3 0 3.9 2.2 3.9 5V21h-3v-6.4c0-1.5 0-3.5-2.1-3.5S11.6 12.8 11.6 14.5V21H9z"/></svg></a>
        <a class="s-wa" href="#" data-wa aria-label="WhatsApp">{ic("wa", 20)}</a>
      </div>
    </div>
    <div><h3>কোম্পানি</h3><ul><li><a href="about.html">আমাদের কথা</a></li><li><a href="team.html">আমাদের টিম</a></li><li><a href="case-studies.html">Case Study</a></li><li><a href="pricing.html">প্যাকেজ ও দাম</a></li><li><a href="contact.html">যোগাযোগ</a></li></ul></div>
    <div><h3>সেবা</h3><ul>{"".join(f'<li><a href="service-{s["slug"]}.html">{s["name"]}</a></li>' for s in SERVICES)}</ul></div>
    <div><h3>সহায়তা</h3><ul><li><a href="health-check.html">Business Health Check</a></li><li><a href="faq.html">প্রশ্নোত্তর</a></li><li><a href="privacy.html">গোপনীয়তা নীতি</a></li><li><a href="terms.html">শর্তাবলি</a></li><li><a href="admin.html">Owner panel (demo)</a></li></ul></div>
  </div>
  <div class="copy"><span>© <span id="yr">২০২৬</span> <span data-brand-name>{BRAND}</span>। সর্বস্বত্ব সংরক্ষিত।</span><span>Designed &amp; developed by <a href="https://www.banglaai.io" target="_blank" rel="noopener" style="color:#fff;font-weight:600;text-decoration:underline">www.banglaai.io</a></span></div>
</div></footer>
<a class="fab call" href="tel:+8801XXXXXXXXX" data-tel aria-label="কল করুন">{ic("phone", 24)}</a>
<a class="fab wa" href="#" data-wa aria-label="WhatsApp-এ মেসেজ দিন">{ic("wa", 26)}</a>
<div class="mbar" id="mbar"><a class="btn btn-line" href="tel:+8801XXXXXXXXX" data-tel>কল করুন</a><a class="btn btn-wine" href="contact.html">ফ্রি Consultation</a></div>'''

BASE_JS = r'''
(function(){
  const CONFIG = { phone: "01XXXXXXXXX", phoneShow: "01XXX-XXXXXX", whatsapp: "8801XXXXXXXXX", waText: "আসসালামু আলাইকুম, আমি একটা consultation নিতে চাই।" };
  const bn = n => String(n).replace(/\d/g, d => "০১২৩৪৫৬৭৮৯"[d]);
  // demo owner panel (admin.html) — শুধু এই browser-এর localStorage-এ জমা, কোথাও পাঠানো হয় না
  const adminSave = (key, rec) => { try { const a = JSON.parse(localStorage.getItem(key) || "[]"); a.unshift(Object.assign({ t: Date.now(), status: "new", mine: true }, rec)); localStorage.setItem(key, JSON.stringify(a.slice(0, 200))); } catch (e) {} };
  window.SA = { bn, tk: n => "৳" + bn(n.toLocaleString("en-IN")), adminSave };
  document.querySelectorAll("[data-phone]").forEach(e => e.textContent = bn(CONFIG.phoneShow));
  document.querySelectorAll("[data-tel]").forEach(a => a.href = "tel:+88" + CONFIG.phone);
  document.querySelectorAll("[data-wa]").forEach(a => { a.href = "https://wa.me/" + CONFIG.whatsapp + "?text=" + encodeURIComponent(CONFIG.waText); a.target = "_blank"; a.rel = "noopener"; });
  const mn = document.getElementById("mnav"), bg = document.getElementById("burger");
  bg.addEventListener("click", () => { const o = mn.classList.toggle("open"); bg.setAttribute("aria-expanded", String(o)); });
  const yr = document.getElementById("yr"); if (yr) yr.textContent = bn(new Date().getFullYear());
  const header = document.getElementById("top"), mbar = document.getElementById("mbar");
  const onScroll = () => { const y = window.scrollY; header.classList.toggle("scrolled", y > 10); mbar.classList.toggle("show", y > 500); };
  window.addEventListener("scroll", onScroll, { passive: true }); onScroll();
  const ds = document.querySelectorAll(".faq details");
  ds.forEach(d => d.addEventListener("toggle", () => { if (d.open) ds.forEach(o => o !== d && (o.open = false)); }));
  if ("IntersectionObserver" in window) {
    const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); } }), { threshold: 0.1 });
    document.querySelectorAll(".reveal").forEach(el => io.observe(el));
  } else document.querySelectorAll(".reveal").forEach(el => el.classList.add("in"));
})();
'''

I18N_DICT = json.loads((SRC / "i18n.en.json").read_text(encoding="utf-8"))
I18N_RX = [
  [r"^(\S+)/(\S+)টা উত্তর দিয়েছেন — বাকিগুলোও দিন।$", "$1/$2 answered — please answer the rest."],
  [r'^"(.+)" নিয়ে আপনার রিকোয়েস্ট পেয়েছি। এক কর্মদিবসের মধ্যে কল করে সময় ঠিক করব। \(demo — কোথাও পাঠানো হয়নি\)$', 'We have received your request about "$1". We will call within one working day to set a time. (demo — nothing was sent)'],
  [r"^স্কোর (.+)$", "Score $1"],
]
I18N_BLOCKS = {
  "ফ্রি <em>Consultation বুক করুন</em>": "Book a <em>free consultation</em>",
  "কেমন সমস্যায় <em>কীভাবে কাজ করি</em>": "Real problems, <em>how we solved them</em>",
  "তিনটা <em>প্যাকেজ</em>": "Three <em>packages</em>",
  "কোন প্যাকেজে <em>কী আছে</em>": "What each <em>package includes</em>",
  "গোপনীয়তা <em>নীতি</em>": "Privacy <em>policy</em>",
  "সেবার <em>শর্তাবলি</em>": "Terms of <em>service</em>",
  "সময় আর <em>শুরুর খরচ</em>": "Time and <em>starting cost</em>",
  "হাতে-কলমে <em>যা দিয়ে যাই</em>": "What we <em>hand over</em>",
  "সাথে <em>দরকার হতে পারে</em>": "You may <em>also need</em>",
  "প্যাকেজ নিয়ে <em>জিজ্ঞাসা</em>": "Questions about <em>packages</em>",
}
for _s in SERVICES:
    I18N_BLOCKS[f"{_s['name']} নিয়ে <em>জিজ্ঞাসা</em>"] = f"Questions about <em>{I18N_DICT.get(_s['name'], _s['name'])}</em>"
I18N_KIT = (ROOT / "templates" / "i18n" / "i18n.js").read_text(encoding="utf-8")
I18N_JS = "window.I18N = " + json.dumps({"key": "sarathi-lang", "dict": I18N_DICT, "rx": I18N_RX, "blocks": I18N_BLOCKS}, ensure_ascii=False).replace("</", "<\\/") + ";\n" + I18N_KIT

def page(fname, title, desc, body, js=""):
    return f'''<!doctype html>
<html lang="bn">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} | {BRAND} (Demo)</title>
<meta name="description" content="{html.escape(desc)}">
<meta name="theme-color" content="#4A1426">
<link rel="icon" href="data:,">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Noto+Serif+Bengali:wght@500;600;700&family=Hind+Siliguri:wght@400;500;600;700&display=swap" rel="stylesheet">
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

def phero(crumbs, h1, p, buttons=""):
    cr = '<li><a href="index.html">হোম</a></li>' + "".join(f'<li><a href="{h}">{l}</a></li>' if h else f'<li aria-current="page">{l}</li>' for h, l in crumbs)
    return f'<section class="phero"><div class="wrap"><ol class="crumb">{cr}</ol><h1>{h1}</h1><p>{p}</p>{f"<div class=row>{buttons}</div>" if buttons else ""}</div></section>'

def cta(title="আপনার ব্যবসা নিয়ে কথা বলতে চান?", sub="প্রথম ৩০ মিনিটের আলোচনা একদম ফ্রি — কোনো বাধ্যবাধকতা নেই।", href="contact.html"):
    return f'<section class="sec" style="padding-top:0"><div class="wrap"><div class="ctab reveal"><div><h2>{title}</h2><p>{sub}</p></div><a class="btn btn-gold" href="{href}">ফ্রি Consultation বুক করুন</a></div></div></section>'

def svc_cards(cls="svc"):
    return f'<div class="{cls}">' + "".join(f'<a class="sv reveal" href="service-{s["slug"]}.html"><i>{ic(s["icon"], 26)}</i><h3>{s["name"]}</h3><p>{s["short"]}</p><span class="more">বিস্তারিত দেখুন →</span></a>' for s in SERVICES) + '</div>'

STEPS = '''<div class="steps">
    <div class="st reveal"><em>১</em><b>আলোচনা</b><span>ফ্রি ৩০ মিনিটে আপনার ব্যবসা আর সমস্যা শুনি।</span></div>
    <div class="st reveal"><em>২</em><b>Diagnosis</b><span>হিসাব, process আর টিম দেখে ৭ দিনে রিপোর্ট।</span></div>
    <div class="st reveal"><em>৩</em><b>পরিকল্পনা</b><span>খরচ, সময় আর দায়িত্বসহ ধাপে ধাপে action plan।</span></div>
    <div class="st reveal"><em>৪</em><b>বাস্তবায়ন</b><span>আপনার টিমের সাথে কাজ, প্রতি মাসে অগ্রগতি review।</span></div>
  </div>'''

CASES = [
 ("mfg", "Manufacturing", "case-factory", "গোছানো garment factory-র production line", "Garment accessories কারখানা", "Buyer audit-এর আগে compliance গোছানো", "কাগজপত্র ছড়ানো, buyer audit-এ বারবার আপত্তি।", "Gap analysis, HR ও safety policy, document system।", "iso-quality"),
 ("retail", "Retail", "case-retail", "ঢাকার একটা গোছানো retail দোকান", "৩ শাখার retail চেইন", "খাতা থেকে POS — stock-এর হিসাব হাতের মুঠোয়", "শাখাগুলোর stock আর বিক্রির হিসাব মিলত না।", "POS বাছাই, stock process, staff training।", "digital"),
 ("it", "IT", "case-it", "IT অফিসে software টিম একসাথে কাজ করছে", "২৫ জনের software firm", "দ্রুত বাড়তে থাকা টিমের জন্য HR system", "বেতন কাঠামো আর promotion-এর নিয়ম পরিষ্কার না।", "Salary band, review cycle, employee handbook।", "hr-policy"),
]
def case_cards(lazy=True):
    return "".join(f'''<article class="cs reveal" data-c="{c}"><div class="ph"><span class="pi">{ic("chart", 80, 1)}</span><img src="img/{img}.webp" alt="{alt}" width="1000" height="700"{" loading=\"lazy\"" if lazy else ""} onerror="this.remove()"><span class="tag">{tag}</span></div>
      <div class="cb"><small>উদাহরণ · {who}</small><h3>{h}</h3><dl><dt>সমস্যা</dt><dd>{prob}</dd><dt>আমরা যা করেছি</dt><dd>{did}</dd></dl><a class="more" style="font-weight:700;text-decoration:none" href="service-{svc}.html">সংশ্লিষ্ট সেবা: {SV[svc]["name"]} →</a></div></article>''' for c, tag, img, alt, who, h, prob, did, svc in CASES)

TEAM = [("team1", "আরিফুর রহমানের ছবি", "Managing Partner · Strategy", "আরিফুর রহমান"), ("team2", "নুসরাত জাহানের ছবি", "Head of Finance &amp; Tax", "নুসরাত জাহান, FCA"), ("team3", "তানভীর হাসানের ছবি", "Digital Transformation Lead", "তানভীর হাসান"), ("team4", "সাবরিনা আক্তারের ছবি", "HR &amp; Compliance Lead", "সাবরিনা আক্তার")]
def team_cards():
    return '<div class="team">' + "".join(f'<div class="tm reveal">{ph(i, a, 800, 1000, "user")}<b>{nm}</b><span>{r}</span></div>' for i, a, r, nm in TEAM) + '</div>'

FAQ_ALL = [
 ("প্রথম consultation কি সত্যিই ফ্রি?", "হ্যাঁ। প্রথম ৩০ মিনিটের আলোচনা একদম ফ্রি, কোনো বাধ্যবাধকতা নেই। আপনার সমস্যা শুনে আমরা বলব কোথা থেকে শুরু করা ভালো।"),
 ("আমাদের ব্যবসার তথ্য কি গোপন থাকবে?", "প্রথম মিটিংয়েই আমরা NDA (গোপনীয়তা চুক্তি) সই করি। আপনার হিসাব বা তথ্য অন্য কারো সাথে শেয়ার হয় না।"),
 ("শুধু একটা কাজের জন্য নেওয়া যায়?", "যায়। যেমন শুধু ISO documentation বা শুধু HR policy — প্রজেক্ট ভিত্তিতে আলাদা quotation দিই।"),
 ("ঢাকার বাইরে কাজ করেন?", "করি। প্রথম মিটিং online-এ, দরকার হলে কারখানা বা অফিসে সরাসরি যাই।"),
 ("Payment কীভাবে করতে হয়?", "প্রজেক্টে সাধারণত ৪০% শুরুতে, বাকিটা ধাপ শেষ হলে। মাসিক প্যাকেজে মাসের শুরুতে। ব্যাংক ট্রান্সফার বা চেক — দুটোই চলে।"),
 ("চুক্তি বাতিল করা যায়?", "মাসিক প্যাকেজ ১ মাসের নোটিশে বাতিল করা যায়। প্রজেক্টে যতটুকু কাজ হয়েছে, ততটুকুর খরচ।"),
 ("আপনারা কি software বিক্রি করেন?", "না। আমরা নিরপেক্ষ — কোনো software কোম্পানির commission নিই না, আপনার জন্য যেটা ভালো সেটাই সাজেস্ট করি।"),
 ("রিপোর্ট কোন ভাষায় পাব?", "বাংলা বা ইংরেজি — আপনি যেটা চান। ব্যাংক বা buyer-এর জন্য দরকার হলে দুই ভাষাতেই।"),
]
def faq_html(items, cls="faq"):
    return f'<div class="{cls}">' + "".join(f'<details class="reveal"{" open" if i == 0 else ""}><summary>{q}</summary><p>{a}</p></details>' for i, (q, a) in enumerate(items)) + '</div>'

PLANS = '''<div class="plans">
    <div class="pl reveal"><h3>Starter</h3><p>নতুন বা ছোট ব্যবসার জন্য</p><div class="amt" data-m="15000">৳১৫,০০০ <small>/মাস</small></div><ul><li>মাসিক বুককিপিং</li><li>VAT ও Tax রিটার্ন</li><li>মাসে ১টা পরামর্শ মিটিং</li></ul><a class="btn btn-line" href="contact.html?plan=Starter">এই প্যাকেজ নিন</a></div>
    <div class="pl pop reveal"><span class="badge">সবচেয়ে জনপ্রিয়</span><h3>Growth</h3><p>বাড়তে থাকা ব্যবসার জন্য</p><div class="amt" data-m="35000">৳৩৫,০০০ <small>/মাস</small></div><ul><li>Starter-এর সব কিছু</li><li>HR policy ও payroll সহায়তা</li><li>ত্রৈমাসিক strategy review</li><li>মাসে ৩টা পরামর্শ মিটিং</li></ul><a class="btn btn-wine" href="contact.html?plan=Growth">এই প্যাকেজ নিন</a></div>
    <div class="pl reveal"><h3>Enterprise</h3><p>একাধিক শাখা বা কারখানার জন্য</p><div class="amt" data-m="75000">৳৭৫,০০০ <small>/মাস</small></div><ul><li>Growth-এর সব কিছু</li><li>ISO / buyer compliance</li><li>Digital system বাস্তবায়ন</li><li>নির্দিষ্ট relationship manager</li></ul><a class="btn btn-line" href="contact.html?plan=Enterprise">এই প্যাকেজ নিন</a></div>
  </div>'''
PRICING_JS = r'''
(function(){ const tk = SA.tk;
  function bill(mode){
    document.querySelectorAll("[data-bill]").forEach(b => b.setAttribute("aria-pressed", String(b.dataset.bill === mode)));
    document.querySelectorAll(".amt").forEach(a => { const m = +a.dataset.m; a.innerHTML = mode === "m" ? `${tk(m)} <small>/মাস</small>` : `${tk(m * 10)} <small>/বছর</small>`; });
  }
  document.querySelectorAll("[data-bill]").forEach(b => b.addEventListener("click", () => bill(b.dataset.bill)));
  bill("m");
})();'''

HC_QS = '''[
    ["প্রতি মাসের লাভ-ক্ষতির হিসাব আপনি জানেন?", "Finance ও Tax Compliance — মাসিক রিপোর্ট", "finance-tax"],
    ["VAT ও Tax রিটার্ন সময়মতো জমা হয়?", "Finance ও Tax Compliance — compliance calendar", "finance-tax"],
    ["লিখিত HR policy আর নিয়োগপত্র আছে?", "HR ও Policy — handbook ও নিয়োগপত্র", "hr-policy"],
    ["স্টক / বিক্রির হিসাব software-এ রাখেন?", "Digital Transformation — POS / ERP", "digital"],
    ["আগামী ১–২ বছরের লিখিত পরিকল্পনা আছে?", "Business Strategy — growth roadmap", "strategy"],
    ["বড় buyer বা audit-এর জন্য কাগজপত্র গোছানো?", "ISO ও Quality System — gap analysis", "iso-quality"]
  ]'''
HC_JS = r'''
(function(){ const bn = SA.bn, $ = id => document.getElementById(id);
  const QS = ''' + HC_QS + r''';
  const ans = QS.map(() => null); let lastSaved = "";
  $("qs").innerHTML = QS.map((q, i) => `<div class="q"><span>${bn(i + 1)}. ${q[0]}</span><div class="yn" role="group" aria-label="প্রশ্ন ${bn(i + 1)}"><button type="button" data-q="${i}" data-v="1" aria-pressed="false">হ্যাঁ</button><button type="button" data-q="${i}" data-v="0" aria-pressed="false">না</button></div></div>`).join("");
  function render(){
    const done = ans.filter(a => a !== null).length, yes = ans.filter(a => a === 1).length;
    const pct = done ? Math.round(yes / QS.length * 100) : 0;
    $("ring").style.setProperty("--p", pct); $("score").textContent = bn(pct) + "%";
    $("verdict").textContent = !done ? "প্রশ্নগুলোর উত্তর দিন — ফলাফল এখানে দেখাবে।"
      : done < QS.length ? `${bn(done)}/${bn(QS.length)}টা উত্তর দিয়েছেন — বাকিগুলোও দিন।`
      : pct >= 80 ? "চমৎকার! ভিত্তি মজবুত — এখন বড় হওয়ার পরিকল্পনা করার সময়।"
      : pct >= 50 ? "ভালো অবস্থা, তবে কয়েকটা জায়গায় নজর দরকার।"
      : "বেশ কিছু জায়গায় গোছানো দরকার — শুরু করার এখনই সময়।";
    const seen = new Set(), recs = [];
    QS.forEach((q, i) => { if (ans[i] === 0 && !seen.has(q[1])) { seen.add(q[1]); recs.push(q); } });
    $("recs").innerHTML = recs.map(r => `<li><a href="service-${r[2]}.html">${r[1]}</a></li>`).join("") || (done === QS.length ? '<li><a href="service-strategy.html">Business Strategy — পরের ধাপের growth plan</a></li>' : "");
    document.querySelectorAll(".yn button").forEach(b => b.setAttribute("aria-pressed", String(ans[+b.dataset.q] === +b.dataset.v)));
    const msg = done ? "Business Health Check score: " + bn(pct) + "%। " + recs.map(r => r[1]).join(", ") : "";
    $("hcBtn").href = "contact.html" + (msg ? "?msg=" + encodeURIComponent(msg) : "");
    const sig = ans.join("");
    if (done === QS.length && sig !== lastSaved) { lastSaved = sig; SA.adminSave("sarathi-admin:checks", { id: "HC-" + String(Date.now()).slice(-5), label: "স্কোর " + bn(pct) + "%", recs: recs.map(r => r[1].split(" — ")[0]).join(", ") || "—" }); }
  }
  document.addEventListener("click", e => { const b = e.target.closest(".yn button"); if (b) { ans[+b.dataset.q] = +b.dataset.v; render(); } });
  render();
})();'''

CONTACT_JS = r'''
(function(){ const $ = id => document.getElementById(id);
  const q = new URLSearchParams(location.search);
  const svc = q.get("svc"), plan = q.get("plan"), msg = q.get("msg");
  if (svc) [...$("f-svc").options].forEach(o => { if (o.dataset.slug === svc) o.selected = true; });
  if (plan) $("f-msg").value = plan + " প্যাকেজ নিয়ে জানতে চাই।";
  if (msg) $("f-msg").value = msg;
  const dlg = $("ok");
  dlg.addEventListener("click", e => { if (e.target === dlg || e.target.closest("[data-close]")) dlg.close(); });
  $("f-submit").addEventListener("click", () => {
    const name = $("f-name").value.trim(), ph = $("f-phone").value.trim();
    if (!name || !ph) { $("f-err").hidden = false; return; }
    $("f-err").hidden = true;
    $("ok-name").textContent = ", " + name;
    $("ok-txt").textContent = `"${$("f-svc").value}" নিয়ে আপনার রিকোয়েস্ট পেয়েছি। এক কর্মদিবসের মধ্যে কল করে সময় ঠিক করব। (demo — কোথাও পাঠানো হয়নি)`;
    const sv = $("f-svc").value;
    SA.adminSave("sarathi-admin:leads", { id: "LD-" + String(Date.now()).slice(-5), name, company: $("f-co").value.trim(), phone: ph, service: sv, svcArr: [[sv, 1]], msg: $("f-msg").value.trim(), source: svc ? "সেবার page" : plan ? "প্যাকেজ: " + plan : msg ? "Health Check" : "Contact page" });
    dlg.showModal ? dlg.showModal() : dlg.setAttribute("open", "");
    ["f-name", "f-co", "f-phone", "f-msg"].forEach(x => $(x).value = "");
  });
})();'''

CASE_JS = r'''
(function(){
  document.querySelectorAll("#ctabs .tab").forEach(t => t.addEventListener("click", () => {
    const f = t.dataset.f;
    document.querySelectorAll("#ctabs .tab").forEach(x => x.setAttribute("aria-pressed", String(x === t)));
    document.querySelectorAll("#cases-grid .cs").forEach(c => c.hidden = !(f === "all" || c.dataset.c === f));
  }));
})();'''

PAGES = {}

# ---- home ----
PAGES["index.html"] = ("ব্যবসার পরামর্শ, strategy আর compliance — Business Consulting",
 "Sarathi Advisory — ছোট ও মাঝারি ব্যবসার জন্য strategy, finance ও tax compliance, HR policy, digital transformation আর export readiness পরামর্শ।",
 f'''<section class="hero"><div class="wrap">
  <div class="reveal in">
    <span class="eyebrow">ছোট ও মাঝারি ব্যবসার পরামর্শক</span>
    <h1>আপনার ব্যবসার পথের <em>বিশ্বস্ত সারথি</em></h1>
    <p class="lead">Strategy থেকে tax compliance, HR policy থেকে digital system — ব্যবসা বড় করার প্রতিটা ধাপে পাশে থাকে অভিজ্ঞ টিম। আগে সমস্যা বুঝি, তারপর বাস্তবসম্মত পরিকল্পনা দিই।</p>
    <div class="row"><a class="btn btn-gold" href="contact.html">ফ্রি ৩০ মিনিটের Consultation</a><a class="btn btn-ghost" href="health-check.html">Business Health Check দিন</a></div>
    <div class="hpts"><div><b>৬টা</b><span>বিশেষায়িত সেবা</span></div><div><b>৭ দিনে</b><span>প্রথম diagnosis রিপোর্ট</span></div><div><b>বাংলায়</b><span>সহজ ভাষায় পরামর্শ</span></div></div>
  </div>
  <div class="hero-img reveal in">
    {ph("hero", "অফিসে consultant টিম চার্ট নিয়ে আলোচনা করছে", 1400, 1000, lazy=False)}
    <div class="card"><i>{ic("shield", 22)}</i><span><b>তথ্য সম্পূর্ণ গোপন</b><span>প্রথম মিটিংয়েই NDA সই</span></span></div>
  </div>
</div></section>
<section class="logos" aria-label="আমাদের client"><div class="wrap"><p>যাদের সাথে কাজ করি (demo):</p><span class="lg">Kashful Textiles</span><span class="lg">Jhinuk Foods</span><span class="lg">Dheu Retail</span><span class="lg">Shalik IT</span><span class="lg">Nokshi Exports</span></div></section>
<section class="sec"><div class="wrap">
  <div class="center reveal"><span class="eyebrow">আমাদের সেবা</span><h2 class="h2">ব্যবসার যেখানে আটকে আছেন, <em>সেখান থেকেই শুরু</em></h2><p class="sub">প্রতিটা সেবার আলাদা page-এ দেখুন — কাদের জন্য, কী পাবেন, কত সময় আর খরচ।</p></div>
  {svc_cards()}
  <div class="center" style="margin-top:30px"><a class="btn btn-line" href="services.html">সব সেবা এক নজরে</a></div>
</div></section>
<section class="sec dark"><div class="wrap">
  <div class="center reveal"><span class="eyebrow">কাজের ধাপ</span><h2 class="h2">৪ ধাপে <em>পরিষ্কার পরিকল্পনা</em></h2><p class="sub">প্রতিটা ধাপ শেষে লিখিত রিপোর্ট — কী হলো, পরের ধাপে কী হবে।</p></div>
  {STEPS}
</div></section>
<section class="sec soft"><div class="wrap two">
  <div class="reveal"><span class="eyebrow">Business Health Check</span><h2 class="h2">২ মিনিটে দেখুন — <em>ব্যবসা কতটা সুস্থ?</em></h2><p class="lead2">৬টা হ্যাঁ/না প্রশ্নের উত্তর দিন — score আর কোন সেবা দরকার, সাথে সাথে দেখাবে।</p><div style="margin-top:24px"><a class="btn btn-wine" href="health-check.html">Health Check শুরু করুন</a></div></div>
  <div class="panel reveal"><h3>যা যাচাই হয়</h3><ul class="ticks" style="margin:0"><li>মাসিক লাভ-ক্ষতির হিসাব</li><li>VAT ও Tax রিটার্ন</li><li>লিখিত HR policy</li><li>Software-এ stock/বিক্রি</li><li>লিখিত পরিকল্পনা</li><li>Audit-এর কাগজপত্র</li></ul></div>
</div></section>
<section class="sec"><div class="wrap">
  <div class="center reveal"><span class="eyebrow">Case Study (উদাহরণ)</span><h2 class="h2">কেমন সমস্যায় <em>কীভাবে কাজ করি</em></h2></div>
  <div class="cases" style="margin-top:40px">{case_cards()}</div>
  <div class="center" style="margin-top:30px"><a class="btn btn-line" href="case-studies.html">সব Case Study</a></div>
</div></section>
{cta()}''')

# ---- about ----
PAGES["about.html"] = ("আমাদের কথা", "Sarathi Advisory সম্পর্কে — আমাদের লক্ষ্য, মূল্যবোধ আর টিম।",
 phero([(None, "আমাদের কথা")], "বড় কোম্পানির অভিজ্ঞতা, <em>ছোট ব্যবসার বাজেটে</em>", "বাংলাদেশের ছোট ও মাঝারি ব্যবসাই অর্থনীতির মেরুদণ্ড — তাদের দরকার সহজ ভাষায়, সাধ্যের মধ্যে ভালো পরামর্শ। সেই কাজটাই আমরা করি।") + f'''
<section class="sec"><div class="wrap about">
  <div class="about-img reveal">{ph("about", "ব্যবসায়ীদের সামনে growth strategy উপস্থাপন করছেন একজন consultant", 900, 1100, "user", lazy=False)}<div class="q2">"ভালো পরামর্শ মানে শুধু রিপোর্ট নয় — যেটা আপনার টিম কাল থেকেই করতে পারবে।"</div></div>
  <div class="reveal"><span class="eyebrow">আমাদের গল্প</span><h2 class="h2">কেন <em>Sarathi</em>?</h2>
    <p class="lead2">সারথি মানে যিনি পথ দেখান, কিন্তু চালকের আসনে থাকেন আপনি। আমাদের টিমে আছেন chartered accountant, HR specialist, IT consultant আর export বিশেষজ্ঞ — বড় প্রতিষ্ঠানে কাজের অভিজ্ঞতা নিয়ে এখন ছোট ব্যবসার পাশে।</p>
    <div class="vals"><div class="val"><b>লক্ষ্য</b><span>প্রতিটা ছোট ব্যবসা যেন গোছানো, নিয়ম মেনে বড় হতে পারে।</span></div><div class="val"><b>দৃষ্টিভঙ্গি</b><span>বাংলাদেশের SME-দের সবচেয়ে বিশ্বস্ত পরামর্শক হওয়া।</span></div></div>
  </div>
</div></section>
<section class="sec soft"><div class="wrap">
  <div class="center reveal"><span class="eyebrow">মূল্যবোধ</span><h2 class="h2">যে নিয়মে <em>কাজ করি</em></h2></div>
  <div class="dlv"><div class="reveal"><b>স্বচ্ছ খরচ</b><span>কাজ শুরুর আগেই লিখিত quotation, পরে লুকানো খরচ নেই।</span></div><div class="reveal"><b>গোপনীয়তা</b><span>প্রথম মিটিংয়েই NDA সই, তথ্য শুধু আপনার।</span></div><div class="reveal"><b>বাস্তব পরিকল্পনা</b><span>যা আপনার টিম করতে পারবে, শুধু সেটাই।</span></div><div class="reveal"><b>সহজ ভাষা</b><span>জটিল শব্দ নয় — বাংলায় বোঝাই।</span></div><div class="reveal"><b>নিরপেক্ষতা</b><span>কোনো software বা vendor-এর commission নিই না।</span></div><div class="reveal"><b>মাপা ফলাফল</b><span>প্রতি মাসে অগ্রগতি রিপোর্ট।</span></div></div>
</div></section>
<section class="sec"><div class="wrap">
  <div class="center reveal"><span class="eyebrow">আমাদের টিম</span><h2 class="h2">যাদের হাতে <em>আপনার ব্যবসা</em></h2></div>
  {team_cards()}
  <div class="center" style="margin-top:30px"><a class="btn btn-line" href="team.html">টিম সম্পর্কে বিস্তারিত</a></div>
</div></section>
{cta()}''')

# ---- team ----
TEAM_BIO = ["Strategy আর ব্যবসা বড় করার পরিকল্পনা দেখেন। Corporate strategy-তে ১৫ বছরের অভিজ্ঞতা, MBA।", "হিসাব, VAT-Tax আর audit-এর দায়িত্বে। Chartered Accountant, ১২ বছর audit ও tax-এ।", "Software বাছাই, setup আর training দেখেন। ERP ও POS বাস্তবায়নে ৮ বছর।", "HR policy, শ্রম আইন আর ISO compliance দেখেন। HR ও ISO lead auditor হিসেবে ১৪ বছর।"]
PAGES["team.html"] = ("আমাদের টিম", "Sarathi Advisory-র অভিজ্ঞ consultant টিম — strategy, finance, digital আর HR বিশেষজ্ঞ।",
 phero([("about.html", "আমাদের কথা"), (None, "টিম")], "যাদের হাতে <em>আপনার ব্যবসা</em>", "প্রতিটা প্রজেক্টে একজন নির্দিষ্ট lead থাকেন — আপনি সবসময় জানবেন কার সাথে কথা বলবেন।") + f'''
<section class="sec"><div class="wrap">
  <div class="team">{"".join(f'<div class="tm reveal">{ph(i, a, 800, 1000, "user", lazy=(n > 1))}<b>{nm}</b><span>{r}</span><p style="margin:8px 0 0;font-size:15px;color:var(--muted)">{TEAM_BIO[n]}</p></div>' for n, (i, a, r, nm) in enumerate(TEAM))}</div>
  <p class="center" style="margin-top:30px;color:var(--muted);font-size:14px">Demo — নাম, ছবি ও যোগ্যতা কাল্পনিক।</p>
</div></section>
<section class="sec soft"><div class="wrap two">
  <div class="reveal"><span class="eyebrow">আমাদের সাথে কাজ করুন</span><h2 class="h2">অভিজ্ঞ consultant <em>খুঁজছি</em></h2><p class="lead2">Finance, HR বা IT-তে অভিজ্ঞতা আছে, আর ছোট ব্যবসার পাশে দাঁড়াতে চান? আপনার CV পাঠান।</p></div>
  <div class="panel reveal"><h3>যোগাযোগ</h3><p style="margin:0;color:var(--muted)">careers@sarathiadvisory.com — বিষয়ে লিখুন "Consultant CV"।</p></div>
</div></section>
{cta()}''')

# ---- services overview ----
PAGES["services.html"] = ("আমাদের সেবা", "Business Strategy, Finance ও Tax, HR ও Policy, Digital Transformation, Export Readiness আর ISO ও Quality — Sarathi Advisory-র ৬টা সেবা।",
 phero([(None, "সেবা")], "ব্যবসার যেখানে আটকে আছেন, <em>সেখান থেকেই শুরু</em>", "একটা সেবা নিন বা পুরো প্যাকেজ — প্রতিটা সেবার page-এ দেখুন কাদের জন্য, কী পাবেন, কত সময় আর খরচ।") + f'''
<section class="sec"><div class="wrap"><div class="center reveal"><span class="eyebrow">৬টা সেবা</span><h2 class="h2">কোনটা <em>আপনার দরকার?</em></h2></div>{svc_cards()}</div></section>
<section class="sec dark"><div class="wrap">
  <div class="center reveal"><span class="eyebrow">সব সেবায় একই পদ্ধতি</span><h2 class="h2">৪ ধাপে <em>পরিষ্কার পরিকল্পনা</em></h2></div>
  {STEPS}
</div></section>
<section class="sec"><div class="wrap">
  <div class="center reveal"><span class="eyebrow">এক নজরে তুলনা</span><h2 class="h2">সময় আর <em>শুরুর খরচ</em></h2><p class="sub">দাম উদাহরণ হিসেবে — আসল quotation কাজের পরিমাণ দেখে।</p></div>
  <div class="tbl-wrap reveal"><table class="cmp"><thead><tr><th>সেবা</th><th>সময়</th><th>শুরুর খরচ</th></tr></thead><tbody>
  {"".join(f'<tr><td><a href="service-{s["slug"]}.html">{s["name"]}</a></td><td>{s["time"]}</td><td>{s["price"]}</td></tr>' for s in SERVICES)}
  </tbody></table></div>
</div></section>
{cta()}''')

# ---- each service ----
for s in SERVICES:
    rel = [x for x in SERVICES if x is not s][:3]
    opts = "".join(f'<option data-slug="{x["slug"]}">{x["name"]}</option>' for x in SERVICES)
    PAGES[f'service-{s["slug"]}.html'] = (s["name"], f'{s["name"]} — {s["short"]} Sarathi Advisory।',
     phero([("services.html", "সেবা"), (None, s["name"])], s["hero"], s["intro"], f'<a class="btn btn-gold" href="contact.html?svc={s["slug"]}">এই সেবা নিয়ে কথা বলুন</a><a class="btn btn-ghost" href="pricing.html">প্যাকেজ দেখুন</a>') + f'''
<section class="sec"><div class="wrap two">
  <div class="reveal"><span class="eyebrow">কাদের জন্য</span><h2 class="h2">এই সেবা আপনার জন্য, <em>যদি…</em></h2><ul class="ticks">{"".join(f"<li>{w}</li>" for w in s["who"])}</ul></div>
  <aside class="panel reveal"><h3>এক নজরে</h3><ul class="facts-list"><li><span>সময়</span><b>{s["time"]}</b></li><li><span>শুরুর খরচ</span><b>{s["price"]}</b></li><li><span>প্রথম আলোচনা</span><b>ফ্রি (৩০ মিনিট)</b></li><li><span>রিপোর্টের ভাষা</span><b>বাংলা / ইংরেজি</b></li></ul><a class="btn btn-wine" style="width:100%;margin-top:16px" href="contact.html?svc={s["slug"]}">Consultation বুক করুন</a><p style="margin:10px 0 0;font-size:13px;color:var(--muted)">দাম উদাহরণ হিসেবে।</p></aside>
</div></section>
<section class="sec soft"><div class="wrap">
  <div class="center reveal"><span class="eyebrow">কী কী পাবেন</span><h2 class="h2">হাতে-কলমে <em>যা দিয়ে যাই</em></h2></div>
  <div class="dlv">{"".join(f'<div class="reveal"><b>{a}</b><span>{b}</span></div>' for a, b in s["dlv"])}</div>
</div></section>
<section class="sec dark"><div class="wrap">
  <div class="center reveal"><span class="eyebrow">কাজের ধাপ</span><h2 class="h2">যেভাবে <em>এগোই</em></h2></div>
  {STEPS}
</div></section>
<section class="sec"><div class="wrap">
  <div class="center reveal"><span class="eyebrow">প্রশ্নোত্তর</span><h2 class="h2">{s["name"]} নিয়ে <em>জিজ্ঞাসা</em></h2></div>
  {faq_html(s["faq"])}
</div></section>
<section class="sec soft"><div class="wrap">
  <div class="center reveal"><span class="eyebrow">আরও সেবা</span><h2 class="h2">সাথে <em>দরকার হতে পারে</em></h2></div>
  <div class="svc">{"".join(f'<a class="sv reveal" href="service-{x["slug"]}.html"><i>{ic(x["icon"], 26)}</i><h3>{x["name"]}</h3><p>{x["short"]}</p><span class="more">বিস্তারিত দেখুন →</span></a>' for x in rel)}</div>
</div></section>
{cta(href=f"contact.html?svc={s['slug']}")}''')

# ---- health check ----
PAGES["health-check.html"] = ("Business Health Check", "২ মিনিটের Business Health Check — ৬টা প্রশ্নে দেখুন আপনার ব্যবসা কতটা গোছানো, আর কোন সেবা দরকার।",
 phero([(None, "Business Health Check")], "২ মিনিটে দেখুন — <em>ব্যবসা কতটা সুস্থ?</em>", "৬টা প্রশ্নের হ্যাঁ/না উত্তর দিন। কোন জায়গায় নজর দরকার, সাথে সাথে দেখাবে — সাথে সংশ্লিষ্ট সেবার লিংক।") + f'''
<section class="sec"><div class="wrap">
  <div class="hc" style="margin-top:0">
    <div class="qs" id="qs"></div>
    <aside class="res reveal" aria-live="polite">
      <h2>আপনার ফলাফল</h2>
      <div class="gauge"><div class="ring" id="ring"><b id="score">০%</b></div><p id="verdict">প্রশ্নগুলোর উত্তর দিন — ফলাফল এখানে দেখাবে।</p></div>
      <ul class="recs" id="recs"></ul>
      <a class="btn btn-wine" href="contact.html" id="hcBtn">ফলাফল নিয়ে ফ্রি আলোচনা বুক করুন</a>
      <p class="note">এটা একটা প্রাথমিক ধারণা — আসল diagnosis-এর জন্য ফ্রি consultation নিন। আপনার উত্তর কোথাও পাঠানো হয় না।</p>
    </aside>
  </div>
</div></section>''', HC_JS)

# ---- case studies ----
PAGES["case-studies.html"] = ("Case Study", "Sarathi Advisory কীভাবে manufacturing, retail আর IT ব্যবসার সমস্যা সমাধান করে — উদাহরণ।",
 phero([(None, "Case Study")], "কেমন সমস্যায় <em>কীভাবে কাজ করি</em>", "Demo-র জন্য উদাহরণ — আসল website-এ client-এর অনুমতি নিয়ে আসল case study বসবে।") + f'''
<section class="sec"><div class="wrap">
  <h2 class="sr-only">Case study তালিকা</h2>
  <div class="tabs reveal" id="ctabs" role="group" aria-label="Industry filter" style="margin-top:0"><button class="tab" type="button" data-f="all" aria-pressed="true">সব</button><button class="tab" type="button" data-f="mfg" aria-pressed="false">Manufacturing</button><button class="tab" type="button" data-f="retail" aria-pressed="false">Retail</button><button class="tab" type="button" data-f="it" aria-pressed="false">IT</button></div>
  <div class="cases" id="cases-grid">{case_cards(lazy=False)}</div>
</div></section>
{cta("আপনার ব্যবসার গল্পও এখানে থাকতে পারে")}''', CASE_JS)

# ---- pricing ----
PAGES["pricing.html"] = ("প্যাকেজ ও দাম", "Sarathi Advisory-র মাসিক প্যাকেজ — Starter, Growth, Enterprise। বাৎসরিক নিলে ২ মাস ফ্রি।",
 phero([(None, "প্যাকেজ ও দাম")], "যেমন দরকার, <em>তেমন প্যাকেজ</em>", "মাসিক retainer প্যাকেজ — বাৎসরিক নিলে ২ মাস ফ্রি। দাম উদাহরণ হিসেবে; আসল quotation কাজের পরিমাণ দেখে।") + f'''
<section class="sec soft"><div class="wrap">
  <div class="center reveal"><span class="eyebrow">মাসিক retainer</span><h2 class="h2">তিনটা <em>প্যাকেজ</em></h2></div>
  <div class="center"><div class="toggle" role="group" aria-label="বিল করার ধরন" style="margin-top:0"><button type="button" data-bill="m" aria-pressed="true">মাসিক</button><button type="button" data-bill="y" aria-pressed="false">বাৎসরিক <small>(২ মাস ফ্রি)</small></button></div></div>
  {PLANS}
</div></section>
<section class="sec"><div class="wrap">
  <div class="center reveal"><span class="eyebrow">বিস্তারিত তুলনা</span><h2 class="h2">কোন প্যাকেজে <em>কী আছে</em></h2></div>
  <div class="tbl-wrap reveal"><table class="cmp"><thead><tr><th>সুবিধা</th><th>Starter</th><th>Growth</th><th>Enterprise</th></tr></thead><tbody>
  <tr><td>মাসিক বুককিপিং</td><td class="y">✓</td><td class="y">✓</td><td class="y">✓</td></tr>
  <tr><td>VAT ও Tax রিটার্ন</td><td class="y">✓</td><td class="y">✓</td><td class="y">✓</td></tr>
  <tr><td>পরামর্শ মিটিং (মাসে)</td><td>১টা</td><td>৩টা</td><td>যত দরকার</td></tr>
  <tr><td>HR policy ও payroll সহায়তা</td><td class="n">—</td><td class="y">✓</td><td class="y">✓</td></tr>
  <tr><td>ত্রৈমাসিক strategy review</td><td class="n">—</td><td class="y">✓</td><td class="y">✓</td></tr>
  <tr><td>ISO / buyer compliance</td><td class="n">—</td><td class="n">—</td><td class="y">✓</td></tr>
  <tr><td>Digital system বাস্তবায়ন</td><td class="n">—</td><td class="n">—</td><td class="y">✓</td></tr>
  <tr><td>নির্দিষ্ট relationship manager</td><td class="n">—</td><td class="n">—</td><td class="y">✓</td></tr>
  </tbody></table></div>
  <p class="center" style="margin-top:22px;color:var(--muted)">শুধু একটা কাজ দরকার? <a href="services.html">প্রজেক্ট ভিত্তিক সেবা দেখুন</a></p>
</div></section>
<section class="sec soft"><div class="wrap"><div class="center reveal"><span class="eyebrow">প্রশ্নোত্তর</span><h2 class="h2">প্যাকেজ নিয়ে <em>জিজ্ঞাসা</em></h2></div>{faq_html([FAQ_ALL[4], FAQ_ALL[5], FAQ_ALL[2]])}</div></section>
{cta()}''', PRICING_JS)

# ---- faq ----
PAGES["faq.html"] = ("প্রশ্নোত্তর", "Sarathi Advisory সম্পর্কে সাধারণ জিজ্ঞাসা — ফ্রি consultation, গোপনীয়তা, payment, চুক্তি।",
 phero([(None, "প্রশ্নোত্তর")], "সাধারণ <em>জিজ্ঞাসা</em>", "উত্তর না পেলে সরাসরি জিজ্ঞেস করুন — কল বা WhatsApp-এ।") + f'''
<section class="sec"><div class="wrap">{faq_html(FAQ_ALL).replace('class="faq"', 'class="faq" style="margin-top:0"', 1)}</div></section>
{cta("আরও কিছু জানতে চান?", "কল করুন বা form পূরণ করুন — এক কর্মদিবসের মধ্যে উত্তর দিই।")}''')

# ---- contact ----
SVC_OPTS = "".join(f'<option data-slug="{s["slug"]}">{s["name"]}</option>' for s in SERVICES) + '<option data-slug="none">এখনো নিশ্চিত না</option>'
PAGES["contact.html"] = ("যোগাযোগ — ফ্রি Consultation বুক করুন", "Sarathi Advisory-র সাথে যোগাযোগ — ফ্রি ৩০ মিনিটের consultation বুক করুন, কল বা WhatsApp করুন।",
 phero([(None, "যোগাযোগ")], "ফ্রি <em>Consultation বুক করুন</em>", "ফর্ম পূরণ করুন — এক কর্মদিবসের মধ্যে কল করে সময় ঠিক করব।") + f'''
<section class="sec"><div class="wrap">
  <div class="ct" style="margin-top:0">
    <div class="cinfo reveal">
      <h2>সরাসরি কথা বলুন</h2>
      <div class="it"><i>{ic("phone", 20)}</i><div><b>কল করুন</b><a href="tel:+8801XXXXXXXXX" data-tel><span data-phone>01XXX-XXXXXX</span></a></div></div>
      <div class="it"><i>{ic("mail", 20)}</i><div><b>Email</b><span>info@sarathiadvisory.com</span></div></div>
      <div class="it"><i>{ic("pin", 20)}</i><div><b>অফিস</b><span>লেভেল ৫, বাড়ি ১২, রোড ৭, ধানমন্ডি, ঢাকা-১২০৫</span></div></div>
      <div class="it"><i>{ic("clock", 20)}</i><div><b>সময়</b><span>রবি – বৃহস্পতি, সকাল ১০টা – সন্ধ্যা ৬টা</span></div></div>
    </div>
    <form class="form reveal" onsubmit="return false" aria-label="Consultation বুকিং">
      <h2>আপনার তথ্য দিন</h2>
      <div class="fld"><label for="f-name">আপনার নাম</label><input id="f-name" autocomplete="name" placeholder="পূর্ণ নাম"></div>
      <div class="fld"><label for="f-co">প্রতিষ্ঠানের নাম</label><input id="f-co" autocomplete="organization" placeholder="কোম্পানি / দোকান"></div>
      <div class="fld"><label for="f-phone">মোবাইল নম্বর</label><input id="f-phone" type="tel" inputmode="tel" autocomplete="tel" placeholder="01XXXXXXXXX"></div>
      <div class="fld"><label for="f-svc">কোন বিষয়ে পরামর্শ চান?</label><select id="f-svc">{SVC_OPTS}</select></div>
      <div class="fld full"><label for="f-msg">সংক্ষেপে আপনার সমস্যা <span style="font-weight:400;color:var(--muted)">(ঐচ্ছিক)</span></label><textarea id="f-msg" placeholder="যেমন: হিসাব গোছানো নেই, buyer audit সামনে…"></textarea></div>
      <p class="err full" id="f-err" hidden>নাম আর মোবাইল নম্বর দিন।</p>
      <button class="btn btn-wine full" type="button" id="f-submit">ফ্রি Consultation বুক করুন</button>
    </form>
  </div>
  <div class="map reveal" role="img" aria-label="অফিসের map-এর জায়গা">📍 Sarathi Advisory — লেভেল ৫, বাড়ি ১২, রোড ৭, ধানমন্ডি, ঢাকা-১২০৫<br><small>(Demo map — আসল website-এ Google Map বসবে)</small></div>
</div></section>
<dialog class="mod" id="ok" aria-labelledby="ok-title"><div class="ok"><div class="okc">{ic("shield", 36)}</div><h3 id="ok-title">ধন্যবাদ<span id="ok-name"></span>!</h3><p id="ok-txt">আপনার রিকোয়েস্ট পেয়েছি।</p><a class="btn btn-gold" href="admin.html#demo">🔐 এই রিকোয়েস্ট মালিক কোথায় দেখবেন? →</a><button class="btn btn-wine" type="button" data-close>ঠিক আছে</button></div></dialog>''', CONTACT_JS)

# ---- legal ----
LEGAL_NOTE = '<p class="note">Demo template — আসল website-এ client-এর আইনজীবীর দেখে নেওয়া নীতি বসবে।</p>'
PAGES["privacy.html"] = ("গোপনীয়তা নীতি", "Sarathi Advisory-র গোপনীয়তা নীতি — কোন তথ্য নিই, কীভাবে রাখি।",
 phero([(None, "গোপনীয়তা নীতি")], "গোপনীয়তা <em>নীতি</em>", "আপনার তথ্য কীভাবে নিই, রাখি আর ব্যবহার করি।") + f'''
<section class="sec"><div class="wrap prose">{LEGAL_NOTE}
<h2>১. কোন তথ্য নিই</h2><p>Consultation form-এ দেওয়া নাম, প্রতিষ্ঠানের নাম, মোবাইল নম্বর আর আপনার লেখা বার্তা। কাজ শুরু হলে চুক্তি অনুযায়ী ব্যবসার হিসাব ও কাগজপত্র।</p>
<h2>২. কেন নিই</h2><p>শুধু আপনার সাথে যোগাযোগ, consultation-এর সময় ঠিক করা আর চুক্তিবদ্ধ কাজ করার জন্য।</p>
<h2>৩. কার সাথে শেয়ার করি</h2><p>কারো সাথে নয় — আইনগত বাধ্যবাধকতা ছাড়া। প্রথম মিটিংয়েই NDA সই করা হয়।</p>
<h2>৪. কতদিন রাখি</h2><p>চুক্তি শেষ হওয়ার পর আইন অনুযায়ী প্রয়োজনীয় সময় পর্যন্ত; তারপর নিরাপদে মুছে ফেলা হয়।</p>
<h2>৫. আপনার অধিকার</h2><p>আপনার তথ্য দেখতে, ঠিক করতে বা মুছে ফেলতে বলতে পারেন — <a href="contact.html">যোগাযোগ করুন</a>।</p>
</div></section>''')
PAGES["terms.html"] = ("শর্তাবলি", "Sarathi Advisory-র সেবার শর্তাবলি — quotation, payment, বাতিল আর দায়।",
 phero([(None, "শর্তাবলি")], "সেবার <em>শর্তাবলি</em>", "কাজ শুরুর আগে যে নিয়মগুলো দুই পক্ষ মেনে নিই।") + f'''
<section class="sec"><div class="wrap prose">{LEGAL_NOTE}
<h2>১. Quotation ও চুক্তি</h2><p>প্রতিটা কাজের আগে লিখিত quotation ও কাজের পরিধি (scope) দেওয়া হয়; দুই পক্ষের সই হলে কাজ শুরু।</p>
<h2>২. Payment</h2><p>প্রজেক্টে সাধারণত ৪০% শুরুতে, বাকিটা ধাপ অনুযায়ী। মাসিক প্যাকেজে মাসের শুরুতে।</p>
<h2>৩. বাতিল</h2><p>মাসিক প্যাকেজ ১ মাসের নোটিশে বাতিল করা যায়। প্রজেক্টে যতটুকু কাজ হয়েছে, ততটুকুর খরচ প্রযোজ্য।</p>
<h2>৪. দায়</h2><p>পরামর্শ দেওয়া হয় পাওয়া তথ্যের ভিত্তিতে; চূড়ান্ত ব্যবসায়িক সিদ্ধান্ত প্রতিষ্ঠানের নিজের। Certificate বা license দেয় সংশ্লিষ্ট কর্তৃপক্ষ।</p>
<h2>৫. গোপনীয়তা</h2><p>দেখুন আমাদের <a href="privacy.html">গোপনীয়তা নীতি</a>।</p>
</div></section>''')

# ---------------- write ----------------
cfg = OUT / "themekit.config.js"
for fname, val in PAGES.items():
    title, desc, body = val[0], val[1], val[2]
    js = val[3] if len(val) > 3 else ""
    (OUT / fname).write_text(page(fname, title, desc, body, js), encoding="utf-8")
    subprocess.run([sys.executable, str(ROOT / "tools" / "add_themekit.py"), str(OUT / fname), str(cfg)], check=True, stdout=subprocess.DEVNULL)
print("built", len(PAGES), "pages:", ", ".join(PAGES))
