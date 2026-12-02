"""Prosar Consulting — multi-page corporate business website builder (reference: blue consulting template).
একই header/footer/CSS দিয়ে সব page বানায়। Footer-এর প্রতিটা লিংক = আলাদা page।
ব্যবহার (repo root থেকে):  python3 demos/prosar-consulting/src/build.py
ThemeKit + বাংলা/English toggle build নিজেই বসায়।
"""
import pathlib, subprocess, sys, html, json
SRC = pathlib.Path(__file__).resolve().parent
OUT = SRC.parent
ROOT = OUT.parent.parent
CSS = (SRC / "style.css").read_text(encoding="utf-8")
BRAND = "Prosar Consulting"
LS = "prosar"  # localStorage prefix

MARK = '<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 18l5-5 4 3 7-8"/><path d="M15 8h5v5"/></svg>'
I = {
 "target": '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1"/>',
 "gear": '<circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.7 1.7 0 0 0 .3 1.8l.1.1a2 2 0 1 1-2.8 2.8l-.1-.1a1.7 1.7 0 0 0-1.8-.3 1.7 1.7 0 0 0-1 1.5V21a2 2 0 1 1-4 0v-.1a1.7 1.7 0 0 0-1.1-1.5 1.7 1.7 0 0 0-1.8.3l-.1.1a2 2 0 1 1-2.8-2.8l.1-.1a1.7 1.7 0 0 0 .3-1.8 1.7 1.7 0 0 0-1.5-1H3a2 2 0 1 1 0-4h.1a1.7 1.7 0 0 0 1.5-1.1 1.7 1.7 0 0 0-.3-1.8l-.1-.1a2 2 0 1 1 2.8-2.8l.1.1a1.7 1.7 0 0 0 1.8.3H9a1.7 1.7 0 0 0 1-1.5V3a2 2 0 1 1 4 0v.1a1.7 1.7 0 0 0 1 1.5 1.7 1.7 0 0 0 1.8-.3l.1-.1a2 2 0 1 1 2.8 2.8l-.1.1a1.7 1.7 0 0 0-.3 1.8V9a1.7 1.7 0 0 0 1.5 1H21a2 2 0 1 1 0 4h-.1a1.7 1.7 0 0 0-1.5 1z"/>',
 "coin": '<circle cx="12" cy="12" r="9"/><path d="M15 9.5c-.5-1-1.6-1.5-3-1.5-1.7 0-3 .9-3 2.2 0 3 6 1.6 6 4.6 0 1.3-1.3 2.2-3 2.2-1.4 0-2.6-.6-3-1.6M12 6v2M12 16v2"/>',
 "chip": '<rect x="6" y="6" width="12" height="12" rx="2"/><path d="M9 2v4M15 2v4M9 18v4M15 18v4M2 9h4M2 15h4M18 9h4M18 15h4"/><rect x="10" y="10" width="4" height="4"/>',
 "globe": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a14 14 0 0 1 0 18M12 3a14 14 0 0 0 0 18"/>',
 "people": '<circle cx="9" cy="8" r="3"/><circle cx="17" cy="9" r="2.5"/><path d="M3 20c.5-3.5 3-5.5 6-5.5s5.5 2 6 5.5M14.5 15c3 0 5.2 1.6 6 4.8"/>',
 "phone": '<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/>',
 "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>',
 "pin": '<path d="M12 21s-7-5.6-7-11a7 7 0 0 1 14 0c0 5.4-7 11-7 11z"/><circle cx="12" cy="10" r="2.5"/>',
 "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 "wa": '<path d="M3.5 20.5l1.3-4.3A8.3 8.3 0 1 1 8 19.3z"/>',
 "chart": '<path d="M3 20h18M6 16V9M11 16V5M16 16v-4M21 16V8"/>',
 "up": '<path d="M4 18l5-5 4 3 7-8"/><path d="M15 8h5v5"/>',
 "user": '<circle cx="12" cy="8" r="4"/><path d="M4 21c1-4.5 4.5-7 8-7s7 2.5 8 7"/>',
 "shield": '<path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/><path d="M8.5 12l2.5 2.5 4.5-5"/>',
 "bolt": '<path d="M13 2L4 14h7l-1 8 9-12h-7z"/>',
 "eye": '<path d="M2 12s3.5-7 10-7 10 7 10 7-3.5 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',
 "heart": '<path d="M20.8 4.6a5.5 5.5 0 0 0-7.8 0L12 5.7l-1-1.1a5.5 5.5 0 0 0-7.8 7.8L12 21l8.8-8.6a5.5 5.5 0 0 0 0-7.8z"/>',
 "factory": '<path d="M2 20h20M4 20V10l5 3V10l5 3V6h4l2 14"/>',
 "pill": '<rect x="3" y="9" width="18" height="6" rx="3" transform="rotate(-35 12 12)"/><path d="M9.5 7.5l6 7"/>',
 "cart": '<circle cx="9" cy="20" r="1.5"/><circle cx="18" cy="20" r="1.5"/><path d="M2 3h3l2.5 12h12l2-8H6"/>',
 "wheat": '<path d="M12 22V8M12 8c-3 0-5-2-5-5 3 0 5 2 5 5zM12 8c3 0 5-2 5-5-3 0-5 2-5 5zM12 14c-3 0-5-2-5-5 3 0 5 2 5 5zM12 14c3 0 5-2 5-5-3 0-5 2-5 5z"/>',
 "truck": '<path d="M2 6h12v10H2zM14 10h4l3 3v3h-7"/><circle cx="6" cy="18" r="2"/><circle cx="17" cy="18" r="2"/>',
 "building": '<rect x="5" y="3" width="14" height="18" rx="1"/><path d="M9 7h2M13 7h2M9 11h2M13 11h2M9 15h2M13 15h2M11 21v-3h2v3"/>',
 "book": '<path d="M4 4h6a3 3 0 0 1 3 3v13a2 2 0 0 0-2-2H4zM20 4h-6a3 3 0 0 0-3 3v13a2 2 0 0 1 2-2h7z"/>',
 "cal": '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/>',
 "star": '<path d="M12 3l2.8 5.7 6.2.9-4.5 4.4 1 6.2L12 17.3 6.5 20.2l1-6.2L3 9.6l6.2-.9z"/>',
 "check": '<path d="M5 12l5 5 9-10"/>',
 "brief": '<rect x="3" y="7" width="18" height="13" rx="2"/><path d="M9 7V5a2 2 0 0 1 2-2h2a2 2 0 0 1 2 2v2M3 13h18"/>',
}
def ic(name, s=24, w=2): return f'<svg width="{s}" height="{s}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{I[name]}</svg>'
def ph(src, alt, w, h, icon="chart", lazy=True, extra=""):
    return f'<div class="ph"{extra}><span class="pi">{ic(icon, 90, 1)}</span><img src="img/{src}.webp" alt="{alt}" width="{w}" height="{h}"{" loading=\"lazy\"" if lazy else ""} onerror="this.remove()"></div>'

# ---------------- data ----------------
SERVICES = [
 dict(slug="strategy", name="Strategy ও Growth", icon="target", short="বাজার, প্রতিযোগী আর আপনার শক্তি মিলিয়ে ৩–৫ বছরের growth roadmap।",
      hero="পরের ৫ বছর কোথায় যাবেন — <em>পরিষ্কার growth roadmap</em>",
      intro="Board আর management-কে এক পাতায় আনি: কোন বাজারে বাড়বেন, কোন পণ্যে বিনিয়োগ করবেন, কোনটা বন্ধ করবেন — সংখ্যা আর যুক্তি দিয়ে।",
      who=["বিক্রি বাড়ছে, কিন্তু লাভের হার কমছে", "নতুন পণ্য বা শাখা নিয়ে সিদ্ধান্ত নিতে পারছেন না", "Board-এর জন্য ৫ বছরের plan দরকার", "প্রতিযোগী দ্রুত market share নিচ্ছে"],
      dlv=[("Market ও competitor scan", "বাজারের আকার, প্রবৃদ্ধি আর প্রতিযোগীদের অবস্থান"), ("Growth roadmap", "বছর অনুযায়ী লক্ষ্য, বিনিয়োগ আর দায়িত্ব"), ("Board-ready deck", "সিদ্ধান্তের জন্য পরিষ্কার উপস্থাপনা")],
      out=[("২৮%", "গড় আয় প্রবৃদ্ধি (demo)"), ("১২ সপ্তাহ", "roadmap থেকে বাস্তবায়ন শুরু"), ("৩×", "সিদ্ধান্তের গতি")],
      time="৬–৮ সপ্তাহ", price="৳৩,৫০,০০০ থেকে",
      faq=[("Roadmap দেওয়ার পরে কি আপনারা থাকেন?", "চাইলে ত্রৈমাসিক review-তে থাকি — অগ্রগতি মাপি আর দরকারে plan বদলাই।"), ("কোন তথ্য লাগবে?", "শেষ ৩ বছরের হিসাব, বিক্রির তথ্য আর management-এর সাথে কয়েকটা interview।")]),
 dict(slug="operations", name="Operations Excellence", icon="gear", short="Process, supply chain আর খরচ — অপচয় কমিয়ে দক্ষতা বাড়ানো।",
      hero="একই টিমে <em>বেশি কাজ, কম খরচে</em>",
      intro="কারখানা, গুদাম বা অফিস — কোথায় সময় আর টাকা নষ্ট হচ্ছে খুঁজে বের করি, Lean পদ্ধতিতে process নতুন করে সাজাই।",
      who=["উৎপাদন খরচ প্রতিবছর বাড়ছে", "Delivery-তে দেরি, গ্রাহকের অভিযোগ", "Inventory বেশি, তবু দরকারি মাল নেই", "কোন বিভাগ কতটা দক্ষ, বোঝা যায় না"],
      dlv=[("Process map ও অপচয় বিশ্লেষণ", "কোথায় সময় আর খরচ নষ্ট হচ্ছে"), ("নতুন operating model", "দায়িত্ব, ধাপ আর KPI"), ("৯০ দিনের quick-win plan", "দ্রুত ফল দেয় এমন পরিবর্তন")],
      out=[("১৮%", "খরচ কমেছে (demo)"), ("৩৫%", "দ্রুত delivery"), ("৯০ দিন", "প্রথম ফল")],
      time="৮–১২ সপ্তাহ", price="৳৪,০০,০০০ থেকে",
      faq=[("কারখানায় এসে কাজ করেন?", "হ্যাঁ — process বোঝার জন্য আমাদের টিম সরাসরি floor-এ থাকে।"), ("উৎপাদন বন্ধ রাখতে হবে?", "না — পরিবর্তন ধাপে ধাপে, চলমান কাজের মাঝেই।")]),
 dict(slug="finance", name="Finance ও Fundraising", icon="coin", short="Financial model, valuation, বিনিয়োগ আর ব্যাংক loan-এর প্রস্তুতি।",
      hero="বিনিয়োগকারীর সামনে <em>প্রস্তুত সংখ্যা নিয়ে</em>",
      intro="Financial model, valuation আর investor deck — fundraising বা ব্যাংক financing-এর জন্য পুরো প্রস্তুতি, due diligence পর্যন্ত।",
      who=["বিনিয়োগ বা partner খুঁজছেন", "ব্যাংক loan-এর জন্য project প্রস্তাব লাগবে", "Cash flow নিয়ে প্রতি মাসে চাপ", "কোম্পানির ন্যায্য মূল্য জানতে চান"],
      dlv=[("৫ বছরের financial model", "আয়, খরচ, cash flow আর বিভিন্ন scenario"), ("Valuation রিপোর্ট", "বাজারের পদ্ধতি মেনে ন্যায্য মূল্য"), ("Investor deck ও data room", "Due diligence-এর জন্য গোছানো কাগজ")],
      out=[("৳১২০ কোটি+", "সাহায্য করা financing (demo)"), ("৮ সপ্তাহ", "deck থেকে term sheet"), ("১০০%", "audit-ready model")],
      time="৬–১০ সপ্তাহ", price="৳৩,০০,০০০ থেকে",
      faq=[("আপনারা কি বিনিয়োগকারী এনে দেন?", "আমাদের network-এ পরিচয় করিয়ে দিই, তবে বিনিয়োগের সিদ্ধান্ত তাদের নিজের।"), ("Success fee আছে?", "চাইলে fixed fee + ছোট success fee — চুক্তিতে পরিষ্কার লেখা থাকে।")]),
 dict(slug="digital", name="Digital ও AI Transformation", icon="chip", short="ERP, data dashboard আর AI দিয়ে কাজ দ্রুত ও নির্ভুল করা।",
      hero="Data দিয়ে সিদ্ধান্ত, <em>AI দিয়ে গতি</em>",
      intro="কোন কাজ automation করা যায়, কোন সিদ্ধান্তে data লাগে — সেখান থেকে শুরু করে ERP, dashboard আর AI tool বাস্তবায়ন, টিমের training-সহ।",
      who=["তথ্য Excel-এ ছড়ানো, report বানাতে দিন লাগে", "ERP কিনেছেন, কিন্তু ঠিকমতো ব্যবহার হয় না", "AI কোথায় কাজে লাগবে বুঝতে চান", "গ্রাহকের অভিজ্ঞতা digital করতে চান"],
      dlv=[("Digital maturity মূল্যায়ন", "এখন কোথায় আছেন, কোথায় যাওয়া উচিত"), ("Data dashboard", "Management-এর জন্য live KPI"), ("AI use-case pilot", "১টা কাজে AI চালু করে ফল মাপা")],
      out=[("৬০%", "রিপোর্টের সময় কমেছে (demo)"), ("২৪/৭", "live dashboard"), ("৪ সপ্তাহ", "প্রথম AI pilot")],
      time="৮–১৬ সপ্তাহ", price="৳৫,০০,০০০ থেকে",
      faq=[("কোনো software কোম্পানির সাথে যুক্ত?", "না — আমরা নিরপেক্ষ, আপনার জন্য যেটা ভালো সেটাই সাজেস্ট করি।"), ("Data কি নিরাপদ থাকবে?", "NDA আর access নিয়ম মেনে কাজ; data আপনার server বা cloud-এই থাকে।")]),
 dict(slug="market", name="Market Entry ও Expansion", icon="globe", short="নতুন জেলা, নতুন দেশ বা নতুন segment-এ ঢোকার পরিকল্পনা।",
      hero="নতুন বাজারে <em>ঝুঁকি কমিয়ে প্রবেশ</em>",
      intro="কোন বাজারে চাহিদা আছে, কোন channel-এ পৌঁছাবেন, কত বিনিয়োগ লাগবে — feasibility থেকে launch plan পর্যন্ত।",
      who=["ঢাকার বাইরে শাখা খুলতে চান", "Export বা বিদেশি বাজারে যেতে চান", "নতুন পণ্যের চাহিদা যাচাই করতে চান", "Distributor বা partner বাছাই করবেন"],
      dlv=[("Feasibility study", "চাহিদা, প্রতিযোগিতা আর ঝুঁকি"), ("Go-to-market plan", "দাম, channel আর প্রচার"), ("Partner shortlisting", "Distributor ও partner বাছাই")],
      out=[("১৪টা", "নতুন বাজারে launch (demo)"), ("৪০%", "কম launch খরচ"), ("৬ মাস", "break-even লক্ষ্য")],
      time="৬–১০ সপ্তাহ", price="৳৩,০০,০০০ থেকে",
      faq=[("কোন কোন দেশ নিয়ে কাজ করেন?", "দক্ষিণ ও দক্ষিণ-পূর্ব এশিয়া আর মধ্যপ্রাচ্যের বাজার নিয়ে বেশি কাজ করি।"), ("Field survey করেন?", "হ্যাঁ — দরকার হলে গ্রাহক ও দোকানে সরাসরি survey।")]),
 dict(slug="people", name="Leadership ও Organization", icon="people", short="সঠিক কাঠামো, নেতৃত্ব আর performance culture।",
      hero="সঠিক মানুষ, সঠিক জায়গায় — <em>বড় হওয়ার মতো প্রতিষ্ঠান</em>",
      intro="প্রতিষ্ঠান বড় হলে পুরনো কাঠামো কাজ করে না। Org design, নেতৃত্বের উন্নয়ন আর KPI-ভিত্তিক performance system বানাই।",
      who=["কে কী সিদ্ধান্ত নেবে পরিষ্কার না", "ভালো কর্মী ধরে রাখা কঠিন", "পরের প্রজন্মের হাতে দায়িত্ব দিতে হবে", "Performance মাপার নিয়ম নেই"],
      dlv=[("Org design", "বিভাগ, পদ আর সিদ্ধান্তের দায়িত্ব"), ("Leadership program", "মধ্যম পর্যায়ের manager-দের ৬ মাসের training"), ("KPI ও reward system", "লক্ষ্য, মূল্যায়ন আর বোনাস")],
      out=[("৩০%", "কর্মী ছেড়ে যাওয়া কমেছে (demo)"), ("১২০+", "manager প্রশিক্ষিত"), ("১ পাতায়", "সবার দায়িত্ব")],
      time="৮–১২ সপ্তাহ", price="৳২,৫০,০০০ থেকে",
      faq=[("পারিবারিক ব্যবসায় কাজ করেন?", "হ্যাঁ — succession planning আর governance আমাদের নিয়মিত কাজ।"), ("Training কোন ভাষায়?", "বাংলা আর ইংরেজি মিলিয়ে — অংশগ্রহণকারীদের সুবিধামতো।")]),
]
SV = {s["slug"]: s for s in SERVICES}

INDUSTRIES = [
 ("factory", "Manufacturing ও RMG", "উৎপাদন দক্ষতা, buyer compliance আর খরচ নিয়ন্ত্রণ।", ["operations", "people"]),
 ("pill", "Pharma ও Healthcare", "Plant দক্ষতা, export প্রস্তুতি আর quality system।", ["operations", "market"]),
 ("cart", "Retail ও FMCG", "শাখা বিস্তার, distribution আর inventory।", ["market", "digital"]),
 ("chip", "Fintech ও IT", "Fundraising, product-market fit আর দ্রুত টিম বাড়ানো।", ["finance", "people"]),
 ("wheat", "Agro ও Food", "Value chain, processing আর export বাজার।", ["market", "strategy"]),
 ("truck", "Logistics", "Route, গুদাম আর fleet-এর খরচ কমানো।", ["operations", "digital"]),
 ("building", "Real Estate ও Construction", "Project finance, feasibility আর cash flow।", ["finance", "strategy"]),
 ("book", "Education", "নতুন campus, digital learning আর governance।", ["strategy", "digital"]),
]

CASES = [
 dict(slug="pharma", img="case1", tag="Pharma", client="Shishir Pharmaceuticals", ind="Pharma ও Healthcare", svc="operations",
      alt="পরিচ্ছন্ন pharma কারখানায় tablet packaging line-এ কাজ করছেন কর্মীরা",
      title="Packaging line-এ ২২% বেশি উৎপাদন, একই শিফটে",
      ch="চাহিদা বাড়ছিল, কিন্তু packaging line-এ বারবার থামা আর changeover-এ ঘণ্টা নষ্ট — নতুন machine কেনার কথা ভাবছিল কোম্পানি।",
      steps=[("Floor-এ ২ সপ্তাহ", "প্রতিটা থামার কারণ আর সময় মাপা হলো"), ("Changeover কমানো", "SMED পদ্ধতিতে ৯০ মিনিট থেকে ৩৫ মিনিট"), ("Daily KPI board", "প্রতি শিফটে OEE দেখা আর সমস্যা তখনই ধরা"), ("টিম training", "Supervisor-দের ৩ মাসের coaching")],
      res=[("OEE (machine দক্ষতা)", 54, 71, "%"), ("Changeover সময়", 90, 35, " মিনিট"), ("প্রতি শিফটে উৎপাদন (হাজার)", 82, 100, "")],
      k=[("২২%", "বেশি উৎপাদন"), ("৳৪ কোটি", "machine কেনা বাঁচল")], dur="১৪ সপ্তাহ", year="২০২৫",
      quote="নতুন machine কেনার আগে Prosar-এর টিম দেখাল আমাদের আসল সমস্যা ছিল process-এ। ফল এসেছে ৩ মাসে।", qby="Operations Director, Shishir Pharmaceuticals"),
 dict(slug="retail", img="case2", tag="Retail", client="Bazarghor Superstore", ind="Retail ও FMCG", svc="digital",
      alt="ঢাকার একটা ব্যস্ত supermarket-এ গোছানো তাক আর কর্মী",
      title="১৮ শাখার stock এক dashboard-এ, স্টক-আউট অর্ধেক",
      ch="১৮টা শাখার stock আলাদা আলাদা Excel-এ। জনপ্রিয় পণ্য প্রায়ই শেষ, আবার কিছু পণ্য মাসের পর মাস পড়ে থাকে।",
      steps=[("Data এক জায়গায়", "সব শাখার বিক্রি আর stock এক system-এ"), ("চাহিদার পূর্বাভাস", "গত ২ বছরের বিক্রি থেকে AI forecast"), ("Auto reorder", "Stock কমলে নিজে থেকেই purchase প্রস্তাব"), ("Store manager app", "মোবাইলে live stock আর alert")],
      res=[("স্টক-আউট (মাসে, গড়)", 340, 160, "টা"), ("পড়ে থাকা stock (কোটি ৳)", 9, 5, ""), ("রিপোর্ট বানানোর সময় (ঘণ্টা)", 30, 2, "")],
      k=[("৫৩%", "কম স্টক-আউট"), ("৳৪ কোটি", "কম আটকে থাকা টাকা")], dur="৪ মাস", year="২০২৬",
      quote="এখন সকালে মোবাইলেই দেখি কোন শাখায় কী কম — আগে এই তথ্য পেতে সপ্তাহ লাগত।", qby="CEO, Bazarghor Superstore"),
 dict(slug="fintech", img="case3", tag="Fintech", client="Shikha Fintech", ind="Fintech ও IT", svc="finance",
      alt="Fintech startup টিম অফিসে সাফল্য উদযাপন করছে",
      title="Series A-এর জন্য প্রস্তুতি — ১০ সপ্তাহে term sheet",
      ch="দ্রুত বাড়া fintech startup — গ্রাহক বাড়ছে, কিন্তু financial model আর data room গোছানো না থাকায় বিনিয়োগকারীর প্রশ্নে আটকে যাচ্ছিল।",
      steps=[("Unit economics", "প্রতি গ্রাহকে খরচ আর আয় পরিষ্কার করা"), ("৫ বছরের model", "৩টা scenario-সহ financial model"), ("Investor deck", "গল্প আর সংখ্যা এক সুরে"), ("Data room", "Due diligence-এর সব কাগজ গোছানো")],
      res=[("Investor meeting থেকে পরের ধাপ", 15, 45, "%"), ("Due diligence-এর সময় (সপ্তাহ)", 12, 5, ""), ("প্রশ্নের উত্তর দিতে সময় (দিন)", 7, 1, "")],
      k=[("১০ সপ্তাহ", "term sheet পর্যন্ত"), ("৩×", "বেশি investor আগ্রহ")], dur="১০ সপ্তাহ", year="২০২৬",
      quote="আমাদের সংখ্যাগুলো এখন একটা পরিষ্কার গল্প বলে — investor-রা সেটাই খুঁজছিল।", qby="Co-founder, Shikha Fintech"),
]
CS = {c["slug"]: c for c in CASES}

TEAM = [("team1", "মাহমুদুল হক", "Managing Partner", "৩০ বছরের corporate নেতৃত্ব; আগে একটা বড় শিল্পগোষ্ঠীর CEO। Strategy ও governance দেখেন।"),
        ("team2", "ফারহানা চৌধুরী, FCA", "Partner · Finance", "Valuation, fundraising আর M&A-তে ১৮ বছর। Chartered Accountant।"),
        ("team3", "রাকিব আহমেদ", "Head of Digital ও AI", "ERP, data আর AI বাস্তবায়নে ১২ বছর; ৪০+ প্রতিষ্ঠানের digital রূপান্তর।"),
        ("team4", "তাসনিম রহমান", "Head of People ও Organization", "Org design, leadership আর HR system-এ ১৪ বছর।")]

PROCESS = [("আবিষ্কার", "সপ্তাহ ১", "আপনার লক্ষ্য, সমস্যা আর তথ্য বুঝি — management interview আর data।"),
           ("বিশ্লেষণ", "সপ্তাহ ২–৪", "Data, বাজার আর process দেখে আসল কারণ খুঁজি।"),
           ("পরিকল্পনা", "সপ্তাহ ৪–৬", "বিকল্প, খরচ আর ফল মিলিয়ে বাস্তবসম্মত plan।"),
           ("বাস্তবায়ন", "মাস ২–৬", "আপনার টিমের পাশে থেকে পরিবর্তন চালু করি।"),
           ("ফল মাপা", "চলমান", "KPI দিয়ে প্রতি মাসে ফল মাপি, দরকারে plan ঠিক করি।")]

LOGOS = [("S", "Shishir Pharma"), ("B", "Bazarghor"), ("শি", "Shikha Fintech"), ("M", "Meghdut Logistics"), ("T", "Torongo Foods"), ("P", "Pakhi Steel")]

INSIGHTS = [
 dict(id="i1", cat="Strategy", date="২০ নভেম্বর ২০২৬", read="৫ মিনিট", title="২০২৭-এর বাজেট বানানোর আগে যে ৫টা প্রশ্ন করবেন",
      ex="গত বছরের সংখ্যায় ১০% যোগ করলেই বাজেট হয় না। Board meeting-এর আগে নিজেকে এই প্রশ্নগুলো করুন।",
      body=["বেশিরভাগ প্রতিষ্ঠান বাজেট বানায় গত বছরের সংখ্যা ধরে। কিন্তু বাজার বদলালে সেই সংখ্যা ভুল পথে নিয়ে যায়।", "প্রথম প্রশ্ন: আমাদের লাভের ৮০% কোন ২০% পণ্য বা গ্রাহক থেকে আসে? দ্বিতীয়: কোন খরচ বিক্রির সাথে বাড়ে, কোনটা স্থির? তৃতীয়: কোন বিনিয়োগ ১২ মাসে ফল দেবে?", "চতুর্থ আর পঞ্চম প্রশ্ন ঝুঁকি নিয়ে — দাম ১০% কমলে বা কাঁচামাল ১৫% বাড়লে কী হবে? এই scenario আগে থেকে ভাবা থাকলে বছরের মাঝে চমক কম হয়।"]),
 dict(id="i2", cat="Digital ও AI", date="১২ নভেম্বর ২০২৬", read="৬ মিনিট", title="ছোট টিমেও AI: কোথা থেকে শুরু করবেন",
      ex="সব কাজে AI নয় — যে কাজ বারবার হয় আর নিয়ম মেনে চলে, সেখান থেকে শুরু করুন।",
      body=["AI নিয়ে উৎসাহ অনেক, কিন্তু ফল আসে ছোট আর পরিষ্কার কাজ দিয়ে শুরু করলে।", "যেমন: invoice থেকে তথ্য তোলা, গ্রাহকের সাধারণ প্রশ্নের উত্তর, বিক্রির পূর্বাভাস। প্রতিটার জন্য আগে মাপুন এখন কত সময় লাগে।", "৪ সপ্তাহের একটা pilot চালান, ফল মাপুন, তারপর বড় করুন। আর data নিরাপত্তার নিয়ম শুরুতেই ঠিক করুন।"]),
 dict(id="i3", cat="Finance", date="২ নভেম্বর ২০২৬", read="৪ মিনিট", title="বিনিয়োগকারী আপনার financial model-এ প্রথমে কী দেখেন",
      ex="সুন্দর chart নয় — অনুমানগুলো কতটা বাস্তব, সেটাই প্রথম প্রশ্ন।",
      body=["Investor-রা model খুলে প্রথমে দেখেন assumption sheet: বিক্রি কত হারে বাড়বে, গ্রাহক পেতে কত খরচ।", "এরপর cash flow — কবে টাকা শেষ হবে আর কত টাকা দরকার। Profit-এর চেয়ে cash তাদের কাছে বেশি গুরুত্বপূর্ণ।", "শেষে দেখেন সংখ্যা আর গল্প মেলে কিনা। Deck-এ যা বলছেন, model-এ তার প্রমাণ থাকতে হবে।"]),
 dict(id="i4", cat="Operations", date="২৫ অক্টোবর ২০২৬", read="৫ মিনিট", title="কারখানায় খরচ কমানোর আগে অপচয় দেখুন",
      ex="নতুন machine কেনার আগে দেখুন পুরনোটা কতক্ষণ থেমে থাকে।",
      body=["অনেক কারখানায় machine দিনের ৪০% সময় কাজ করে না — changeover, মাল না আসা বা ছোট ছোট থামা।", "এই সময়গুলো মেপে দেখলে প্রায়ই নতুন বিনিয়োগ ছাড়াই উৎপাদন ২০% বাড়ানো যায়।", "শুরু করুন একটা line দিয়ে: প্রতিটা থামার কারণ লিখুন, সপ্তাহ শেষে সবচেয়ে বড় ৩টা কারণ ঠিক করুন।"]),
 dict(id="i5", cat="People", date="১৮ অক্টোবর ২০২৬", read="৪ মিনিট", title="ভালো কর্মী কেন চলে যায় — আর কীভাবে ধরে রাখবেন",
      ex="বেতনই একমাত্র কারণ নয়। পরিষ্কার পথ আর ভালো manager বেশি গুরুত্বপূর্ণ।",
      body=["Exit interview-এ সবচেয়ে বেশি শোনা যায়: 'এখানে আমার ভবিষ্যৎ বুঝি না'।", "প্রতিটা পদের জন্য পরের ধাপ কী, কী শিখলে সেখানে যাওয়া যায় — লিখিত career path রাখুন।", "আর manager-দের training দিন — মানুষ কোম্পানি ছাড়ে না, ছাড়ে খারাপ manager।"]),
 dict(id="i6", cat="Strategy", date="৮ অক্টোবর ২০২৬", read="৬ মিনিট", title="ঢাকার বাইরে শাখা: সিদ্ধান্তের আগে ৩টা হিসাব",
      ex="চাহিদা, খরচ আর break-even — এই তিনটা না মিললে শাখা বোঝা হয়ে যায়।",
      body=["নতুন শহরে শাখা খোলার আগে সেই এলাকার চাহিদা মাপুন — শুধু জনসংখ্যা নয়, ক্রয়ক্ষমতা আর প্রতিযোগী।", "তারপর পুরো খরচ: ভাড়া, স্টাফ, logistics আর প্রথম ৬ মাসের প্রচার।", "শেষে break-even — কত মাসে শাখা নিজের খরচ তুলবে। ১৮ মাসের বেশি হলে আবার ভাবুন।"]),
]

JOBS = [("Senior Consultant — Strategy", "ঢাকা (ধানমন্ডি)", "Full-time", "৬+ বছর", "বড় প্রতিষ্ঠানের strategy প্রজেক্টে নেতৃত্ব, client-এর management-এর সাথে সরাসরি কাজ।"),
        ("Business Analyst", "ঢাকা · Hybrid", "Full-time", "২–৪ বছর", "Data বিশ্লেষণ, financial model আর রিপোর্ট — Excel ও Power BI-তে দক্ষতা দরকার।"),
        ("Finance Associate — Valuation", "ঢাকা (ধানমন্ডি)", "Full-time", "৩+ বছর", "Valuation, due diligence আর investor deck; CA/CFA পড়ুয়া হলে ভালো।"),
        ("Digital Transformation Intern", "ঢাকা · Hybrid", "Internship (৬ মাস)", "নতুনদের জন্য", "ERP ও AI প্রজেক্টে টিমের সাথে কাজ শেখা; সম্মানী দেওয়া হয়।")]

FAQ_ALL = [
 ("প্রথম consultation কি ফ্রি?", "হ্যাঁ — প্রথম ৪৫ মিনিটের আলোচনা ফ্রি। আপনার লক্ষ্য আর সমস্যা শুনে বলব কোথা থেকে শুরু করা ভালো।"),
 ("কত বড় প্রতিষ্ঠানের সাথে কাজ করেন?", "সাধারণত ৫০ জন থেকে কয়েক হাজার কর্মীর প্রতিষ্ঠান — দ্রুত বাড়তে থাকা startup থেকে বড় শিল্পগোষ্ঠী।"),
 ("আমাদের তথ্য কি গোপন থাকবে?", "প্রথম মিটিংয়েই NDA সই হয়। প্রতিটা প্রজেক্টে শুধু নির্দিষ্ট টিমের access থাকে।"),
 ("Fee কীভাবে ঠিক হয়?", "কাজের পরিধি আর সময় দেখে fixed fee — লিখিত proposal-এ সব পরিষ্কার থাকে। কিছু কাজে ফলের সাথে যুক্ত fee-ও হয়।"),
 ("কাজ শেষ হলে কী হয়?", "আপনার টিমকে হাতে-কলমে বুঝিয়ে দিই। চাইলে ত্রৈমাসিক review-তে আমরা থাকি।"),
 ("ঢাকার বাইরে বা বিদেশে কাজ করেন?", "করি — চট্টগ্রাম, খুলনা, সিলেটসহ সারাদেশে, আর দক্ষিণ এশিয়া ও মধ্যপ্রাচ্যে।"),
 ("কোন ভাষায় রিপোর্ট পাব?", "বাংলা বা ইংরেজি — যেটা আপনার board আর টিমের জন্য সুবিধা।"),
 ("Online-এ কাজ করা যায়?", "যায় — অনেক কাজ online-এ, তবে কারখানা বা অফিস বোঝার জন্য কিছু সময় সরাসরি থাকি।"),
]

# ---------------- layout ----------------
NAV = [("index.html", "হোম", None),
       ("about.html", "আমাদের কথা", [("about.html", "আমাদের গল্প"), ("team.html", "Leadership টিম"), ("approach.html", "কাজের পদ্ধতি"), ("careers.html", "Careers")]),
       ("services.html", "সেবা", "SERVICES"),
       ("industries.html", "Industries", None),
       ("case-studies.html", "Case Study", None),
       ("insights.html", "Insights", None),
       ("contact.html", "যোগাযোগ", None)]

def header(cur):
    items, mob = [], []
    for href, label, sub in NAV:
        subs = [(f"service-{s['slug']}.html", s["name"]) for s in SERVICES] if sub == "SERVICES" else (sub or [])
        active = cur == href or any(cur == h for h, _ in subs) or (href == "case-studies.html" and cur.startswith("case-"))
        a = ' aria-current="page"' if active else ""
        if subs:
            items.append(f'<div class="dd"><a href="{href}"{a}>{label}</a><div class="dd-menu">' + "".join(f'<a href="{h}"{" aria-current=\"page\"" if cur == h else ""}>{l}</a>' for h, l in subs) + '</div></div>')
            mob.append(f'<span class="mg">{label}</span>' + "".join(f'<a href="{h}"{" aria-current=\"page\"" if cur == h else ""}>{l}</a>' for h, l in subs))
        else:
            items.append(f'<a href="{href}"{a}>{label}</a>')
            mob.append(f'<a href="{href}"{a}>{label}</a>')
    mob.append('<a href="growth-calculator.html">Growth Calculator</a><a href="contact.html">ফ্রি Consultation বুক করুন</a>')
    return f'''<div class="topbar"><div class="wrap"><div><span>{ic("phone", 15)} কল করুন: <a href="tel:+8801XXXXXXXXX" data-tel data-phone>01XXX-XXXXXX</a></span><span class="hide-s">{ic("mail", 15)} <a href="mailto:hello@prosarconsulting.com">hello@prosarconsulting.com</a></span></div><div class="hide-s"><span>{ic("clock", 15)} রবি–বৃহস্পতি, সকাল ৯টা – সন্ধ্যা ৬টা</span></div></div></div>
<header id="top"><div class="wrap nav">
  <a class="logo" href="index.html" aria-label="{BRAND} — হোম"><span class="mk" data-brand-logo>{MARK}</span><span><span data-brand-name>{BRAND}</span><small>SMART BUSINESS GROWTH</small></span></a>
  <nav class="menu" aria-label="প্রধান মেনু">{"".join(items)}</nav>
  <div class="nr">
    <button class="langbtn" type="button" data-i18n-toggle data-i18n-skip lang="en" aria-label="View in English">EN</button>
    <a class="btn btn-blue" href="contact.html">Consultation বুক করুন</a>
    <button class="burger" type="button" id="burger" aria-expanded="false" aria-controls="mnav" aria-label="মেনু খুলুন"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg></button>
  </div>
  <nav class="mnav" id="mnav" aria-label="মোবাইল মেনু">{"".join(mob)}</nav>
</div></header>'''

SOCIAL = f'''<div class="social" aria-label="Social media">
  <a href="#" aria-label="Facebook"><svg width="20" height="20" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M13.5 21v-7.5h2.5l.4-3h-2.9V8.6c0-.9.3-1.5 1.5-1.5h1.5V4.4c-.3 0-1.2-.1-2.3-.1-2.3 0-3.8 1.4-3.8 3.9v2.3H7.9v3h2.5V21z"/></svg></a>
  <a href="#" aria-label="LinkedIn"><svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M4.5 3.5a2 2 0 1 1 0 4 2 2 0 0 1 0-4zM3 9h3v12H3zM9 9h2.9v1.7h.1c.4-.8 1.4-1.9 3.1-1.9 3.3 0 3.9 2.2 3.9 5V21h-3v-6.4c0-1.5 0-3.5-2.1-3.5S11.6 12.8 11.6 14.5V21H9z"/></svg></a>
  <a href="#" aria-label="YouTube"><svg width="20" height="20" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M22 8.2a3 3 0 0 0-2.1-2.1C18 5.6 12 5.6 12 5.6s-6 0-7.9.5A3 3 0 0 0 2 8.2 31 31 0 0 0 1.6 12 31 31 0 0 0 2 15.8a3 3 0 0 0 2.1 2.1c1.9.5 7.9.5 7.9.5s6 0 7.9-.5a3 3 0 0 0 2.1-2.1 31 31 0 0 0 .4-3.8 31 31 0 0 0-.4-3.8zM10 15V9l5.2 3z"/></svg></a>
  <a href="#" data-wa aria-label="WhatsApp">{ic("wa", 20)}</a>
</div>'''

FOOT = f'''<footer class="ft"><div class="wrap">
  <div class="fnews"><div><h2>মাসে একবার, কাজের কথা</h2><p>Strategy, finance আর AI নিয়ে ছোট, কাজে লাগার মতো লেখা — আপনার ইমেইলে।</p></div>
    <form class="nf" id="nf" novalidate><label class="sr-only" for="nf-mail">আপনার ইমেইল</label><input id="nf-mail" type="email" autocomplete="email" placeholder="আপনার ইমেইল ঠিকানা"><button class="btn btn-blue" type="submit">Subscribe করুন</button></form></div>
  <div class="fgrid">
    <div><a class="logo" href="index.html"><span class="mk" data-brand-logo>{MARK}</span><span><span data-brand-name>{BRAND}</span><small>SMART BUSINESS GROWTH</small></span></a>
      <p style="margin:14px 0 0;max-width:340px">বাংলাদেশের বাড়তে থাকা প্রতিষ্ঠানের strategy, operations, finance আর digital রূপান্তরের পার্টনার।</p>
      <p style="margin:10px 0 0">📍 লেভেল ১১, ট্রেড টাওয়ার (demo), গুলশান-২, ঢাকা-১২১২</p>
      {SOCIAL}
    </div>
    <div><h3>কোম্পানি</h3><ul><li><a href="about.html">আমাদের গল্প</a></li><li><a href="team.html">Leadership টিম</a></li><li><a href="approach.html">কাজের পদ্ধতি</a></li><li><a href="careers.html">Careers</a></li><li><a href="contact.html">যোগাযোগ</a></li></ul></div>
    <div><h3>সেবা</h3><ul>{"".join(f'<li><a href="service-{s["slug"]}.html">{s["name"]}</a></li>' for s in SERVICES)}</ul></div>
    <div><h3>Resources</h3><ul><li><a href="case-studies.html">Case Study</a></li><li><a href="industries.html">Industries</a></li><li><a href="insights.html">Insights</a></li><li><a href="growth-calculator.html">Growth Calculator</a></li><li><a href="faq.html">প্রশ্নোত্তর</a></li></ul></div>
    <div><h3>অন্যান্য</h3><ul><li><a href="privacy.html">গোপনীয়তা নীতি</a></li><li><a href="terms.html">শর্তাবলি</a></li><li><a href="admin.html">Admin panel (demo)</a></li><li><a href="tel:+8801XXXXXXXXX" data-tel>কল করুন: <span data-phone>01XXX-XXXXXX</span></a></li></ul></div>
  </div>
  <div class="copy"><span>© <span id="yr">২০২৬</span> <span data-brand-name>{BRAND}</span>। সর্বস্বত্ব সংরক্ষিত।</span><span>Designed &amp; developed by <a href="https://www.banglaai.io" target="_blank" rel="noopener" style="font-weight:600;text-decoration:underline">www.banglaai.io</a></span></div>
</div></footer>
<a class="fab call" href="tel:+8801XXXXXXXXX" data-tel aria-label="কল করুন">{ic("phone", 24)}</a>
<a class="fab wa" href="#" data-wa aria-label="WhatsApp-এ মেসেজ দিন">{ic("wa", 26)}</a>
<div class="mbar" id="mbar"><a class="btn btn-line" href="tel:+8801XXXXXXXXX" data-tel>কল করুন</a><a class="btn btn-blue" href="contact.html">Consultation বুক করুন</a></div>
<div class="toast" id="toast" role="status" aria-live="polite"></div>'''

BASE_JS = r'''
(function(){
  const CONFIG = { phone: "01XXXXXXXXX", phoneShow: "01XXX-XXXXXX", whatsapp: "8801XXXXXXXXX", waText: "আসসালামু আলাইকুম, আমি একটা consultation নিয়ে কথা বলতে চাই।" };
  const bn = n => String(n).replace(/\d/g, d => "০১২৩৪৫৬৭৮৯"[d]);
  // demo admin panel (admin.html) — শুধু এই browser-এর localStorage-এ জমা, কোথাও পাঠানো হয় না
  const adminSave = (key, rec) => { try { const a = JSON.parse(localStorage.getItem(key) || "[]"); a.unshift(Object.assign({ t: Date.now(), status: "new", mine: true }, rec)); localStorage.setItem(key, JSON.stringify(a.slice(0, 200))); } catch (e) {} };
  let tt; const toast = m => { const t = document.getElementById("toast"); t.textContent = m; t.classList.add("show"); clearTimeout(tt); tt = setTimeout(() => t.classList.remove("show"), 3200); };
  window.PX = { bn, tk: n => "৳" + bn(Math.round(n).toLocaleString("en-IN")), adminSave, toast };
  document.querySelectorAll("[data-phone]").forEach(e => e.textContent = bn(CONFIG.phoneShow));
  document.querySelectorAll("[data-tel]").forEach(a => a.href = "tel:+88" + CONFIG.phone);
  document.querySelectorAll("[data-wa]").forEach(a => { a.href = "https://wa.me/" + CONFIG.whatsapp + "?text=" + encodeURIComponent(CONFIG.waText); a.target = "_blank"; a.rel = "noopener"; });
  const mn = document.getElementById("mnav"), bg = document.getElementById("burger");
  bg.addEventListener("click", () => { const o = mn.classList.toggle("open"); bg.setAttribute("aria-expanded", String(o)); bg.setAttribute("aria-label", o ? "মেনু বন্ধ করুন" : "মেনু খুলুন"); });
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
  // counters
  const cs = document.querySelectorAll("[data-count]");
  const run = el => { const to = +el.dataset.count, suf = el.dataset.suf || "", t0 = performance.now(); const step = now => { const p = Math.min(1, (now - t0) / 1200); el.textContent = bn(Math.round(to * (1 - Math.pow(1 - p, 3)))) + suf; if (p < 1) requestAnimationFrame(step); }; requestAnimationFrame(step); };
  if ("IntersectionObserver" in window && !matchMedia("(prefers-reduced-motion: reduce)").matches) { const io2 = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { run(e.target); io2.unobserve(e.target); } }), { threshold: 0.4 }); cs.forEach(c => io2.observe(c)); }
  // newsletter
  const nf = document.getElementById("nf");
  nf.addEventListener("submit", e => { e.preventDefault(); const m = document.getElementById("nf-mail"), v = m.value.trim();
    if (!/^\S+@\S+\.\S+$/.test(v)) { toast("সঠিক ইমেইল ঠিকানা দিন"); m.focus(); return; }
    adminSave("prosar-admin:subs", { id: "NL-" + String(Date.now()).slice(-5), email: v, page: document.title.split("|")[0].trim() }); m.value = ""; toast("ধন্যবাদ! Subscribe হয়েছে (demo — কোথাও পাঠানো হয়নি)"); });
  // dialogs: close on backdrop / [data-close]
  document.querySelectorAll("dialog.mod").forEach(d => d.addEventListener("click", e => { if (e.target === d || e.target.closest("[data-close]")) d.close(); }));
})();
'''

def phero(crumbs, h1, p, buttons=""):
    cr = '<li><a href="index.html">হোম</a></li>' + "".join(f'<li><a href="{h}">{l}</a></li>' if h else f'<li aria-current="page">{l}</li>' for h, l in crumbs)
    return f'<section class="phero"><div class="wrap"><ol class="crumb" aria-label="আপনি এখানে">{cr}</ol><h1>{h1}</h1><p>{p}</p>{f"<div class=row>{buttons}</div>" if buttons else ""}</div></section>'

def cta(title="ব্যবসার পরের ধাপ নিয়ে কথা বলতে চান?", sub="প্রথম ৪৫ মিনিটের আলোচনা ফ্রি — আপনার লক্ষ্য শুনে বলব কোথা থেকে শুরু করা ভালো।"):
    return f'''<section class="sec" style="padding-top:0"><div class="wrap"><div class="ctab reveal"><div><h2>{title}</h2><p>{sub}</p></div>
  <div class="row"><a class="btn btn-blue" href="contact.html">Consultation বুক করুন</a><a class="btn btn-ghost" href="tel:+8801XXXXXXXXX" data-tel>কল করুন</a></div></div></div></section>'''

def head(eb, h2, sub="", center=True):
    return f'<div class="{"center" if center else ""} reveal"><span class="eyebrow">{eb}</span><h2 class="h2">{h2}</h2>{f"<p class=sub>{sub}</p>" if sub else ""}</div>'

def svc_cards():
    return '<div class="svc">' + "".join(f'<a class="sv reveal" href="service-{s["slug"]}.html"><i>{ic(s["icon"], 26)}</i><h3>{s["name"]}</h3><p>{s["short"]}</p><span class="more">বিস্তারিত দেখুন →</span></a>' for s in SERVICES) + '</div>'

def proc_html():
    return '<div class="proc">' + "".join(f'<div class="ps reveal"><em>{"১২৩৪৫"[i]}</em><b>{n}</b><small>{w}</small><span>{d}</span></div>' for i, (n, w, d) in enumerate(PROCESS)) + '</div>'

def case_cards(items=CASES):
    return "".join(f'''<a class="cs reveal" href="case-{c["slug"]}.html" data-c="{c["svc"]}">{ph(c["img"], c["alt"], 1400, 939, "chart").replace('<div class="ph">', '<div class="ph"><span class="tag">' + c["tag"] + '</span>', 1)}
  <div class="cb"><small>{c["client"]} (demo) · {c["year"]}</small><h3>{c["title"]}</h3>
  <div class="kpi2">{"".join(f"<div><b>{v}</b><span>{l}</span></div>" for v, l in c["k"])}</div><span class="more">পুরো case পড়ুন →</span></div></a>''' for c in items)

def team_cards():
    return '<div class="team">' + "".join(f'<div class="tm reveal">{ph(i, n + "-এর ছবি", 800, 993, "user")}<div class="tb"><b>{n}</b><span>{r}</span><p>{d}</p></div></div>' for i, n, r, d in TEAM) + '</div>'

def ins_cards(items):
    return "".join(f'''<article class="ic reveal" data-cat="{a["cat"]}">{ph("insight", "Dashboard-এ ব্যবসার chart দেখা যাচ্ছে এমন laptop", 1400, 939, "book")}
  <div class="cb"><div class="meta"><span class="cat">{a["cat"]}</span><span>{a["date"]}</span><span>· {a["read"]} পড়া</span></div><h3>{a["title"]}</h3><p>{a["ex"]}</p><button type="button" data-read="{a["id"]}">পুরোটা পড়ুন →</button></div></article>''' for a in items)

def faq_html(items):
    return '<div class="faq">' + "".join(f'<details class="reveal"{" open" if i == 0 else ""}><summary>{q}</summary><p>{a}</p></details>' for i, (q, a) in enumerate(items)) + '</div>'

READER = '<dialog class="mod wide" id="reader" aria-labelledby="rd-t"><div class="mh"><h2 id="rd-t"></h2><p id="rd-m"></p><button class="x" type="button" data-close aria-label="বন্ধ করুন">×</button></div><div class="mb" id="rd-b"></div></dialog>'
READ_JS = "const ART=" + json.dumps({a["id"]: {"t": a["title"], "m": a["cat"] + " · " + a["date"] + " · " + a["read"] + " পড়া", "b": a["body"]} for a in INSIGHTS}, ensure_ascii=False) + r''';
(function(){ const d = document.getElementById("reader");
  document.addEventListener("click", e => { const b = e.target.closest("[data-read]"); if (!b) return; const a = ART[b.dataset.read];
    document.getElementById("rd-t").textContent = a.t; document.getElementById("rd-m").textContent = a.m;
    document.getElementById("rd-b").innerHTML = '<div class="ph"><span class="pi"></span><img src="img/insight.webp" alt="" width="1400" height="939"></div>' + a.b.map(p => "<p></p>").join("") + '<p class="note">Demo লেখা — আসল website-এ client-এর নিজের article বসবে।</p><a class="btn btn-blue" href="contact.html">এই বিষয়ে আলোচনা বুক করুন</a>';
    [...document.querySelectorAll("#rd-b p:not(.note)")].forEach((p, i) => p.textContent = a.b[i]);
    d.showModal ? d.showModal() : d.setAttribute("open", ""); });
})();'''

# ---------------- page wrapper ----------------
def page(fname, title, desc, body, js=""):
    return f'''<!doctype html>
<html lang="bn">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} | {BRAND} (Demo)</title>
<meta name="description" content="{html.escape(desc)}">
<meta name="theme-color" content="#0A1A3F">
<link rel="icon" href="data:,">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@500;600;700;800&family=Hind+Siliguri:wght@400;500;600;700&display=swap" rel="stylesheet">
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
SVC_OPTS = "".join(f'<option data-slug="{s["slug"]}">{s["name"]}</option>' for s in SERVICES) + '<option data-slug="other">এখনো নিশ্চিত নই — আলোচনা করতে চাই</option>'

# ---- home ----
PAGES["index.html"] = ("Smart Business Growth — Business Consulting", "Prosar Consulting — strategy, operations, finance, digital ও AI, market entry আর leadership consulting। বাংলাদেশের বাড়তে থাকা প্রতিষ্ঠানের growth partner।", f'''
<section class="hero"><div class="wrap">
  <div>
    <span class="hpill"><b>নতুন</b> Growth Calculator — ২ মিনিটে ৩ বছরের হিসাব</span>
    <h1>আপনার ভিশনকে এগিয়ে নিন <em>Smart Business Growth</em>-এর পথে</h1>
    <p class="lead">Strategy থেকে বাস্তবায়ন — বাংলাদেশের বাড়তে থাকা প্রতিষ্ঠানের জন্য data-ভিত্তিক পরামর্শ, যার ফল মাপা যায়।</p>
    <div class="row"><a class="btn btn-blue" href="contact.html">ফ্রি Consultation বুক করুন</a><a class="btn btn-line" href="growth-calculator.html">Growth হিসাব করুন →</a></div>
    <div class="trust"><div class="avs" aria-hidden="true"><span><img src="img/team1.webp" alt="" width="40" height="40"></span><span><img src="img/team2.webp" alt="" width="40" height="40"></span><span><img src="img/team3.webp" alt="" width="40" height="40"></span><span><img src="img/team4.webp" alt="" width="40" height="40"></span></div>
      <div><span class="stars" aria-hidden="true">★★★★★</span> <b>৪.৯/৫</b><small>১২০+ client-এর গড় rating (demo)</small></div></div>
  </div>
  <div class="hv">{ph("hero", "হাসিমুখে হাত ভাঁজ করে দাঁড়ানো একজন business consultant", 1000, 1241, "user", lazy=False)}
    <div class="fcard gr"><i>{ic("up", 22)}</i><div><b>+২৮%</b><span>গড় আয় প্রবৃদ্ধি (demo)</span></div></div>
    <div class="fcard big"><b>৫০০+</b><span>সফল প্রজেক্ট (demo)</span></div></div>
</div></section>
<section class="logos" aria-label="যাদের সাথে কাজ করেছি"><div class="wrap"><p>যাদের সাথে কাজ করেছি<br><span class="demo-tag">(demo — কাল্পনিক নাম)</span></p><div class="lg-row">{"".join(f'<span class="lgo"><i aria-hidden="true">{a}</i>{n}</span>' for a, n in LOGOS)}</div></div></section>

<section class="sec"><div class="wrap">
  {head("কেন Prosar", "ভাবুন Smart, কাজ করুন দ্রুত — <em>মাপা যায় এমন ফল</em>", "প্রতিটা প্রজেক্ট শুরু হয় পরিষ্কার লক্ষ্য দিয়ে, শেষ হয় সংখ্যায় মাপা ফল দিয়ে।")}
  <div class="stats">
    <div class="sc reveal"><small>অভিজ্ঞতা</small><b data-count="15" data-suf="+">১৫+</b><span>বছর ধরে কাজ (demo)</span></div>
    <div class="sc reveal"><small>প্রজেক্ট</small><b data-count="500" data-suf="+">৫০০+</b><span>সফলভাবে শেষ (demo)</span></div>
    <div class="sc reveal"><small>বিশেষজ্ঞ</small><b data-count="50" data-suf="+">৫০+</b><span>consultant ও analyst (demo)</span></div>
    <div class="sc reveal"><small>প্রবৃদ্ধি</small><b data-count="30" data-suf="%">৩০%</b><span>client-দের গড় আয় বৃদ্ধি (demo)</span></div>
  </div>
  <div class="rating reveal"><span class="stars" aria-hidden="true">★★★★★</span> ৪.৯/৫ <span style="font-weight:600;color:var(--muted)">— ১২০+ client review থেকে (demo)</span></div>
</div></section>

<section class="sec soft"><div class="wrap">
  {head("আমাদের সেবা", "আমাদের মূল <em>Consulting দক্ষতা</em>", "ছয়টা ক্ষেত্রে গভীর অভিজ্ঞতা — দরকার হলে একসাথে মিলিয়ে পুরো সমাধান।")}
  {svc_cards()}
</div></section>

<section class="sec dark"><div class="wrap">
  {head("কাজের পদ্ধতি", "আমাদের <em>Strategic Process</em>", "৫ ধাপে আলোচনা থেকে মাপা ফল — প্রতিটা ধাপে আপনি জানবেন কী হচ্ছে।")}
  {proc_html()}
  <div class="center reveal" style="margin-top:40px"><a class="btn btn-white" href="approach.html">পদ্ধতি বিস্তারিত দেখুন →</a></div>
</div></section>

<section class="sec"><div class="wrap why">
  <div class="whyv reveal">{ph("about", "অফিসে বড় screen-এ growth chart নিয়ে আলোচনা করছে consultant টিম", 1400, 1128, "people")}<div class="fcard gr"><i>{ic("shield", 22)}</i><div><b>১০০% গোপনীয়</b><span>প্রথম মিটিংয়েই NDA</span></div></div></div>
  <div>{head("কেন আমরা", "Industry leader-রা কেন <em>আমাদের বেছে নেন</em>", "", center=False)}
    <div class="reasons">
      <div class="rs reveal"><i>{ic("chart", 22)}</i><div><b>Data-ভিত্তিক সিদ্ধান্ত</b><span>অনুমান নয় — প্রতিটা পরামর্শের পেছনে সংখ্যা।</span></div></div>
      <div class="rs reveal"><i>{ic("bolt", 22)}</i><div><b>বাস্তবায়ন পর্যন্ত পাশে</b><span>রিপোর্ট দিয়ে চলে যাই না, ফল আসা পর্যন্ত থাকি।</span></div></div>
      <div class="rs reveal"><i>{ic("globe", 22)}</i><div><b>স্থানীয় বাজার বুঝি</b><span>বাংলাদেশের নিয়ম, মানুষ আর বাজারের অভিজ্ঞতা।</span></div></div>
      <div class="rs reveal"><i>{ic("eye", 22)}</i><div><b>স্বচ্ছ fee</b><span>লিখিত proposal, পরে কোনো লুকানো খরচ নেই।</span></div></div>
    </div>
    <div class="bars reveal"><div class="bar"><span>Client আবার আমাদের নেন</span><span>৮৫%</span><i style="--w:85%"></i></div><div class="bar"><span>প্রজেক্ট সময়মতো শেষ</span><span>৯২%</span><i style="--w:92%"></i></div><div class="bar"><span>লক্ষ্য অর্জন</span><span>৮৮%</span><i style="--w:88%"></i></div></div>
    <p class="demo-tag" style="margin-top:8px">(সংখ্যাগুলো demo)</p>
  </div>
</div></section>

<section class="sec soft"><div class="wrap">
  {head("Case Study", "Consulting-এর <em>বাস্তব ফল</em>", "তিনটা ভিন্ন industry, তিনটা ভিন্ন সমস্যা — আর মাপা যায় এমন ফল। (Demo — কাল্পনিক প্রতিষ্ঠান)")}
  <div class="cases">{case_cards()}</div>
  <div class="center reveal" style="margin-top:34px"><a class="btn btn-line" href="case-studies.html">সব Case Study দেখুন →</a></div>
</div></section>

<section class="sec"><div class="wrap"><div class="band reveal"><div><h2>আপনার ব্যবসা ৩ বছরে কোথায় যেতে পারে?</h2><p>বর্তমান আয় আর লক্ষ্য দিন — Growth Calculator দেখাবে সম্ভাব্য আয় আর বাড়তি লাভ, chart-সহ।</p></div>
  <div class="row"><a class="btn btn-white" href="growth-calculator.html">Growth Calculator খুলুন →</a></div></div></div></section>

<section class="sec" style="padding-top:0"><div class="wrap">
  {head("Insights", "সর্বশেষ <em>লেখা</em>", "Strategy, finance, AI আর মানুষ নিয়ে ছোট, কাজের লেখা।")}
  <div class="ins">{ins_cards(INSIGHTS[:3])}</div>
  <div class="center reveal" style="margin-top:30px"><a class="btn btn-line" href="insights.html">সব Insights →</a></div>
</div></section>
{cta("Industry leader-দের মতো এগোতে চান?")}
{READER}''', READ_JS)

# ---- about ----
PAGES["about.html"] = ("আমাদের গল্প", "Prosar Consulting-এর গল্প, লক্ষ্য, মূল্যবোধ আর পথচলা।",
 phero([("about.html", "আমাদের কথা"), (None, "আমাদের গল্প")], "বাংলাদেশের প্রতিষ্ঠানকে <em>বড় হতে সাহায্য করি</em>", "প্রসার মানে বিস্তার — আমাদের কাজ আপনার ব্যবসাকে পরিকল্পিতভাবে বড় করা, সংখ্যা আর মানুষ দুটো মাথায় রেখে।") + f'''
<section class="sec"><div class="wrap split">
  <div class="reveal">{ph("about", "অফিসে growth chart নিয়ে আলোচনা করছে consultant টিম", 1400, 1128, "people")}</div>
  <div>{head("আমাদের গল্প", "২০১১ সালে <em>৩ জন দিয়ে শুরু</em>", "", center=False)}
    <p class="reveal" style="color:var(--muted)">বড় আন্তর্জাতিক consulting firm-এ কাজ করা তিনজন দেখেছিলেন — বাংলাদেশের প্রতিষ্ঠানের জন্য বিশ্বমানের পরামর্শ খুব দামি, আর অনেক সময় স্থানীয় বাস্তবতার সাথে মেলে না।</p>
    <p class="reveal" style="color:var(--muted)">সেই ফাঁক পূরণ করতেই Prosar। আজ ৫০+ জনের টিম (demo) — strategy, finance, operations, digital আর people — সব এক ছাদের নিচে।</p>
    <div class="row reveal" style="display:flex;gap:12px;flex-wrap:wrap;margin-top:18px"><a class="btn btn-blue" href="team.html">Leadership টিম দেখুন</a><a class="btn btn-line" href="approach.html">কাজের পদ্ধতি</a></div>
  </div>
</div></section>
<section class="sec soft"><div class="wrap">
  {head("আমরা যা বিশ্বাস করি", "লক্ষ্য, স্বপ্ন আর <em>মূল্যবোধ</em>")}
  <div class="mv">
    <div class="mvc reveal"><i>{ic("target", 24)}</i><h3>আমাদের লক্ষ্য</h3><p>প্রতিটা client-এর জন্য মাপা যায় এমন ফল — আয়, লাভ বা দক্ষতায়।</p></div>
    <div class="mvc reveal"><i>{ic("eye", 24)}</i><h3>আমাদের স্বপ্ন</h3><p>বাংলাদেশের ১০০০ প্রতিষ্ঠানকে আঞ্চলিক পর্যায়ে প্রতিযোগিতার মতো শক্তিশালী করা।</p></div>
    <div class="mvc reveal"><i>{ic("heart", 24)}</i><h3>আমাদের মূল্যবোধ</h3><p>সততা, গোপনীয়তা আর client-এর সাফল্যকে নিজের সাফল্য মনে করা।</p></div>
  </div>
</div></section>
<section class="sec"><div class="wrap" style="max-width:860px">
  {head("পথচলা", "আমাদের <em>মাইলফলক</em>", "(Demo — কাল্পনিক তারিখ)")}
  <ol class="timeline">
    <li class="reveal"><b>২০১১</b><h3>৩ জন দিয়ে শুরু</h3><p>প্রথম client — একটা টেক্সটাইল কারখানার খরচ কমানোর প্রজেক্ট।</p></li>
    <li class="reveal"><b>২০১৫</b><h3>Finance ও Fundraising বিভাগ</h3><p>প্রথম বড় বিনিয়োগ প্রস্তুতির কাজ।</p></li>
    <li class="reveal"><b>২০১৯</b><h3>Digital টিম</h3><p>ERP আর data dashboard বাস্তবায়ন শুরু।</p></li>
    <li class="reveal"><b>২০২৩</b><h3>৫০০তম প্রজেক্ট</h3><p>দক্ষিণ এশিয়ার ৩টা দেশে কাজ।</p></li>
    <li class="reveal"><b>২০২৬</b><h3>AI practice</h3><p>প্রতিষ্ঠানে AI বাস্তবায়নের জন্য আলাদা টিম।</p></li>
  </ol>
</div></section>
{cta()}''')

# ---- team ----
PAGES["team.html"] = ("Leadership টিম", "Prosar Consulting-এর leadership টিম — strategy, finance, digital ও people বিশেষজ্ঞ।",
 phero([("about.html", "আমাদের কথা"), (None, "Leadership টিম")], "অভিজ্ঞ মানুষ, <em>এক টিমে</em>", "বড় প্রতিষ্ঠান চালানোর অভিজ্ঞতা থেকে পরামর্শ — বই থেকে নয়।") + f'''
<section class="sec"><div class="wrap">
  {head("Leadership", "যারা আপনার প্রজেক্টে <em>নেতৃত্ব দেবেন</em>", "Demo — নাম, ছবি আর পরিচয় কাল্পনিক।")}
  {team_cards()}
</div></section>
<section class="sec soft"><div class="wrap">
  {head("টিমের গঠন", "৫০+ জনের <em>বিশেষজ্ঞ টিম</em> (demo)")}
  <div class="stats">
    <div class="sc reveal"><small>Strategy ও Operations</small><b>১৮</b><span>consultant</span></div>
    <div class="sc reveal"><small>Finance</small><b>১২</b><span>CA, CFA ও analyst</span></div>
    <div class="sc reveal"><small>Digital ও AI</small><b>১৪</b><span>engineer ও data analyst</span></div>
    <div class="sc reveal"><small>People</small><b>৮</b><span>HR ও leadership বিশেষজ্ঞ</span></div>
  </div>
  <div class="center reveal" style="margin-top:34px"><a class="btn btn-blue" href="careers.html">আমাদের টিমে যোগ দিন →</a></div>
</div></section>
{cta()}''')

# ---- approach ----
PAGES["approach.html"] = ("কাজের পদ্ধতি", "Prosar Consulting-এর ৫ ধাপের strategic process — আবিষ্কার থেকে মাপা ফল।",
 phero([("about.html", "আমাদের কথা"), (None, "কাজের পদ্ধতি")], "৫ ধাপে <em>পরিকল্পনা থেকে ফল</em>", "প্রতিটা ধাপে কী হবে, কত সময় লাগবে আর আপনি কী পাবেন — শুরুতেই পরিষ্কার।") + f'''
<section class="sec dark"><div class="wrap">
  {head("Strategic Process", "আমাদের <em>কাজের ধারা</em>")}
  {proc_html()}
</div></section>
<section class="sec"><div class="wrap split">
  <div class="reveal">{ph("process", "Glass wall-এ sticky note দিয়ে strategy roadmap সাজাচ্ছেন দুজন", 1400, 939, "target")}</div>
  <div>{head("প্রতিটা ধাপে", "আপনি যা <em>হাতে পাবেন</em>", "", center=False)}
    <div class="dlv">
      <div class="dl reveal"><em>১</em><div><b>Kick-off ও লক্ষ্য</b><span>সবাই একমত এমন ৩–৫টা লক্ষ্য আর KPI।</span></div></div>
      <div class="dl reveal"><em>২</em><div><b>Diagnosis রিপোর্ট</b><span>আসল সমস্যা আর তার কারণ, সংখ্যা-সহ।</span></div></div>
      <div class="dl reveal"><em>৩</em><div><b>Roadmap</b><span>কী, কে, কবে, কত খরচে — এক পাতায়।</span></div></div>
      <div class="dl reveal"><em>৪</em><div><b>বাস্তবায়ন ও training</b><span>টিমের সাথে কাজ, সাপ্তাহিক অগ্রগতি।</span></div></div>
      <div class="dl reveal"><em>৫</em><div><b>Results dashboard</b><span>প্রতি মাসে KPI — কী বদলাল।</span></div></div>
    </div>
  </div>
</div></section>
<section class="sec soft"><div class="wrap">
  {head("যে নিয়মে চলি", "আমাদের <em>কাজের নীতি</em>")}
  <div class="mv">
    <div class="mvc reveal"><i>{ic("shield", 24)}</i><h3>গোপনীয়তা আগে</h3><p>প্রথম মিটিংয়েই NDA; শুধু নির্দিষ্ট টিমের access।</p></div>
    <div class="mvc reveal"><i>{ic("chart", 24)}</i><h3>মাপা ফল</h3><p>শুরুতেই KPI ঠিক — শেষে সেটাই মাপা হয়।</p></div>
    <div class="mvc reveal"><i>{ic("people", 24)}</i><h3>আপনার টিম শেখে</h3><p>আমরা চলে গেলেও যেন কাজ চলে — সেভাবে শেখাই।</p></div>
  </div>
</div></section>
{cta()}''')

# ---- services ----
PAGES["services.html"] = ("সেবা", "Prosar Consulting-এর ৬টা সেবা — Strategy, Operations, Finance, Digital ও AI, Market Entry, Leadership।",
 phero([(None, "সেবা")], "ছয়টা ক্ষেত্র, <em>এক লক্ষ্য — আপনার প্রবৃদ্ধি</em>", "একটা সেবা নিন বা কয়েকটা মিলিয়ে — প্রতিটা সেবার page-এ কার জন্য, কী পাবেন, সময় আর শুরুর fee।") + f'''
<section class="sec"><div class="wrap">{svc_cards()}</div></section>
<section class="sec soft"><div class="wrap">
  {head("কোনটা দিয়ে শুরু করবেন?", "এখনো <em>নিশ্চিত নন?</em>", "Growth Calculator-এ আপনার সংখ্যা দিন, বা সরাসরি আমাদের সাথে কথা বলুন।")}
  <div class="center reveal" style="margin-top:24px;display:flex;gap:12px;justify-content:center;flex-wrap:wrap"><a class="btn btn-blue" href="growth-calculator.html">Growth Calculator</a><a class="btn btn-line" href="contact.html">Consultation বুক করুন</a></div>
</div></section>
{cta()}''')

for s in SERVICES:
    rel = [c for c in CASES if c["svc"] == s["slug"]]
    others = [o for o in SERVICES if o["slug"] != s["slug"]][:3]
    PAGES[f'service-{s["slug"]}.html'] = (s["name"], f'{s["name"]} — {s["short"]} Prosar Consulting।',
     phero([("services.html", "সেবা"), (None, s["name"])], s["hero"], s["intro"], f'<a class="btn btn-blue" href="contact.html?svc={s["slug"]}">এই সেবা নিয়ে কথা বলুন</a><a class="btn btn-line" href="growth-calculator.html">Growth হিসাব করুন</a>') + f'''
<section class="sec"><div class="wrap sgrid">
  <div>
    <h2 class="h2 reveal" style="font-size:28px">এই সেবা <em>আপনার জন্য</em>, যদি…</h2>
    <ul class="who">{"".join(f"<li class=reveal>{w}</li>" for w in s["who"])}</ul>
    <h2 class="h2 reveal" style="font-size:28px;margin-top:44px">আপনি যা <em>হাতে পাবেন</em></h2>
    <div class="dlv">{"".join(f'<div class="dl reveal"><em>{"১২৩"[i]}</em><div><b>{t}</b><span>{d}</span></div></div>' for i, (t, d) in enumerate(s["dlv"]))}</div>
    <h2 class="h2 reveal" style="font-size:28px;margin-top:44px">যে <em>ফল আশা করতে পারেন</em></h2>
    <div class="outc">{"".join(f"<div class=reveal><b>{v}</b><span>{l}</span></div>" for v, l in s["out"])}</div>
    <h2 class="h2 reveal" style="font-size:28px;margin-top:44px">সাধারণ <em>প্রশ্ন</em></h2>
    <div class="faq" style="margin-top:18px">{"".join(f'<details class="reveal"><summary>{q}</summary><p>{a}</p></details>' for q, a in s["faq"])}</div>
  </div>
  <aside class="panel reveal" aria-label="এক নজরে"><h3>এক নজরে</h3><ul class="facts"><li><span>সময়</span><b>{s["time"]}</b></li><li><span>শুরুর fee</span><b>{s["price"]}</b></li><li><span>প্রথম আলোচনা</span><b>ফ্রি (৪৫ মিনিট)</b></li></ul>
    <a class="btn btn-blue" href="contact.html?svc={s["slug"]}">Consultation বুক করুন</a><p class="demo-tag" style="margin:10px 0 0;white-space:normal">Fee উদাহরণ — আসল proposal কাজের পরিধি দেখে।</p></aside>
</div></section>
{f"""<section class="sec soft"><div class="wrap">{head("Case Study", "এই সেবার <em>একটা উদাহরণ</em>")}<div class="cases" style="grid-template-columns:minmax(0,1fr);max-width:520px;margin-left:auto;margin-right:auto">{case_cards(rel)}</div></div></section>""" if rel else ""}
<section class="sec"><div class="wrap">{head("আরও সেবা", "সাথে <em>দরকার হতে পারে</em>")}
  <div class="svc">{"".join(f'<a class="sv reveal" href="service-{o["slug"]}.html"><i>{ic(o["icon"], 26)}</i><h3>{o["name"]}</h3><p>{o["short"]}</p><span class="more">বিস্তারিত →</span></a>' for o in others)}</div></div></section>
{cta()}''')

# ---- industries ----
PAGES["industries.html"] = ("Industries", "Prosar Consulting যে ৮টা industry-তে কাজ করে — manufacturing, pharma, retail, fintech, agro, logistics, real estate, education।",
 phero([(None, "Industries")], "৮টা industry, <em>গভীর অভিজ্ঞতা</em>", "প্রতিটা খাতের নিয়ম, বাজার আর চ্যালেঞ্জ আলাদা — আমরা সেগুলো বুঝে কাজ করি।") + f'''
<section class="sec"><div class="wrap">
  <div class="inds">{"".join(f'<div class="ind reveal"><i>{ic(i, 24)}</i><h3>{n}</h3><p>{d}</p><div class="tags">' + "".join(f'<a href="service-{x}.html">{SV[x]["name"]}</a>' for x in t) + '</div></div>' for i, n, d, t in INDUSTRIES)}</div>
</div></section>
<section class="sec soft"><div class="wrap">{head("ফল", "Industry অনুযায়ী <em>Case Study</em>")}<div class="cases">{case_cards()}</div></div></section>
{cta("আপনার industry তালিকায় নেই?", "চিন্তা নেই — আলোচনা করে দেখি আমাদের অভিজ্ঞতা কীভাবে কাজে লাগে।")}''')

# ---- case studies ----
PAGES["case-studies.html"] = ("Case Study", "Prosar Consulting-এর case study — pharma, retail আর fintech-এ মাপা যায় এমন ফল।",
 phero([(None, "Case Study")], "কথায় নয়, <em>সংখ্যায় ফল</em>", "প্রতিটা case-এ সমস্যা, আমাদের কাজ আর আগে-পরের সংখ্যা। (Demo — কাল্পনিক প্রতিষ্ঠান, client-এর অনুমতিতে আসল case বসবে)") + f'''
<section class="sec"><div class="wrap">
  <div class="tabs" id="ctabs" role="group" aria-label="সেবা অনুযায়ী filter"><button class="tab" type="button" data-f="all" aria-pressed="true">সব</button>{"".join(f'<button class="tab" type="button" data-f="{c["svc"]}" aria-pressed="false">{SV[c["svc"]]["name"]}</button>' for c in CASES)}</div>
  <div class="cases" id="cgrid">{case_cards()}</div>
</div></section>
{cta("আপনার ব্যবসাও হতে পারে পরের case study")}''', r'''
(function(){ document.querySelectorAll("#ctabs .tab").forEach(t => t.addEventListener("click", () => { const f = t.dataset.f;
  document.querySelectorAll("#ctabs .tab").forEach(x => x.setAttribute("aria-pressed", String(x === t)));
  document.querySelectorAll("#cgrid .cs").forEach(c => c.hidden = !(f === "all" || c.dataset.c === f)); })); })();''')

for c in CASES:
    others = [o for o in CASES if o["slug"] != c["slug"]]
    def bl(lbl, b, a, u):
        mx = max(b, a); better = a < b if "সময়" in lbl or "স্টক-আউট" in lbl or "পড়ে থাকা" in lbl else a > b
        chg = round(abs(a - b) / b * 100)
        nb = lambda v: str(v).translate(str.maketrans("0123456789", "০১২৩৪৫৬৭৮৯"))
        return f'''<div class="bai reveal"><h3>{lbl}<b>{"▼" if a < b else "▲"} {nb(chg)}%</b></h3>
  <div class="bline"><span>আগে</span><i style="--w:{round(b / mx * 100)}%"></i><b>{nb(b)}{u}</b></div>
  <div class="bline after"><span>পরে</span><i style="--w:{round(a / mx * 100)}%"></i><b>{nb(a)}{u}</b></div></div>'''
    PAGES[f'case-{c["slug"]}.html'] = (c["title"], f'{c["client"]} (demo) — {c["title"]}। Prosar Consulting case study।',
     phero([("case-studies.html", "Case Study"), (None, c["client"])], c["title"], f'{c["client"]} (demo) · {c["ind"]}') + f'''
<section class="sec"><div class="wrap cdh">
  <div class="reveal">{ph(c["img"], c["alt"], 1400, 939, "chart", lazy=False)}</div>
  <div><span class="eyebrow">চ্যালেঞ্জ</span><p class="reveal" style="font-size:19px;color:var(--navy);font-weight:600;margin:10px 0 0">{c["ch"]}</p>
    <div class="cfacts"><div><span>Client</span><b>{c["client"]}</b></div><div><span>সেবা</span><b><a href="service-{c["svc"]}.html">{SV[c["svc"]]["name"]}</a></b></div><div><span>সময়</span><b>{c["dur"]}</b></div></div></div>
</div></section>
<section class="sec soft"><div class="wrap split" style="align-items:start">
  <div>{head("আমরা যা করেছি", "<em>৪ ধাপে</em> সমাধান", "", center=False)}
    <div class="dlv">{"".join(f'<div class="dl reveal"><em>{"১২৩৪"[i]}</em><div><b>{t}</b><span>{d}</span></div></div>' for i, (t, d) in enumerate(c["steps"]))}</div></div>
  <div>{head("ফল", "আগে বনাম <em>পরে</em>", "", center=False)}
    <div class="ba">{"".join(bl(*r) for r in c["res"])}</div></div>
</div></section>
<section class="sec"><div class="wrap" style="max-width:900px">
  <blockquote class="quote reveal"><p>{c["quote"]}</p><footer>— {c["qby"]} (demo — কাল্পনিক উক্তি)</footer></blockquote>
</div></section>
<section class="sec soft"><div class="wrap">{head("আরও Case Study", "অন্য <em>industry-তে ফল</em>")}<div class="cases two">{case_cards(others)}</div></div></section>
{cta("এমন ফল আপনার প্রতিষ্ঠানেও চান?")}''')

# ---- insights ----
CATS = sorted({a["cat"] for a in INSIGHTS})
PAGES["insights.html"] = ("Insights", "Prosar Consulting-এর লেখা — strategy, finance, operations, AI আর people নিয়ে কাজের পরামর্শ।",
 phero([(None, "Insights")], "পড়ুন, ভাবুন, <em>কাজে লাগান</em>", "ব্যবসা চালানোর বাস্তব প্রশ্ন নিয়ে ছোট লেখা। (Demo লেখা)") + f'''
<section class="sec"><div class="wrap">
  <div class="tabs" id="itabs" role="group" aria-label="বিষয় অনুযায়ী filter"><button class="tab" type="button" data-f="all" aria-pressed="true">সব</button>{"".join(f'<button class="tab" type="button" data-f="{c}" aria-pressed="false">{c}</button>' for c in CATS)}</div>
  <div class="ins" id="igrid">{ins_cards(INSIGHTS)}</div>
</div></section>
{cta("কোনো লেখা নিয়ে আলোচনা করতে চান?")}
{READER}''', READ_JS + r'''
(function(){ document.querySelectorAll("#itabs .tab").forEach(t => t.addEventListener("click", () => { const f = t.dataset.f;
  document.querySelectorAll("#itabs .tab").forEach(x => x.setAttribute("aria-pressed", String(x === t)));
  document.querySelectorAll("#igrid .ic").forEach(c => c.hidden = !(f === "all" || c.dataset.cat === f)); })); })();''')

# ---- growth calculator ----
CALC_JS = r'''
(function(){ const $ = id => document.getElementById(id), bn = PX.bn;
  const cr = v => v >= 100 ? bn((v / 100).toFixed(v >= 1000 ? 1 : 2)) + " কোটি" : bn(Math.round(v)) + " লাখ";
  const I = ["rev", "g0", "g1", "m0", "m1"];
  const fmt = { rev: v => "৳" + cr(+v), g0: v => bn(v) + "%", g1: v => bn(v) + "%", m0: v => bn(v) + "%", m1: v => "+" + bn(v) + "%" };
  function calc(){
    const rev = +$("rev").value, g0 = +$("g0").value / 100, g1 = +$("g1").value / 100, m0 = +$("m0").value / 100, m1 = +$("m1").value / 100;
    I.forEach(k => $("o-" + k).value = fmt[k]($(k).value));
    const A = [rev], B = [rev]; for (let y = 1; y <= 3; y++) { A.push(A[y - 1] * (1 + g0)); B.push(B[y - 1] * (1 + g1)); }
    const pA = A.map(v => v * m0), pB = B.map((v, i) => v * (m0 + m1 * i / 3));
    const extraRev = B.slice(1).reduce((a, b) => a + b, 0) - A.slice(1).reduce((a, b) => a + b, 0);
    const extraP = pB.slice(1).reduce((a, b) => a + b, 0) - pA.slice(1).reduce((a, b) => a + b, 0);
    $("r1").textContent = "৳" + cr(B[3]); $("r2").textContent = "৳" + cr(extraRev); $("r3").textContent = "৳" + cr(extraP);
    $("tb").innerHTML = [1, 2, 3].map(y => `<tr><td>বছর ${bn(y)}</td><td>৳${cr(A[y])}</td><td>৳${cr(B[y])}</td><td class="up">+৳${cr(pB[y] - pA[y])}</td></tr>`).join("");
    const W = 620, H = 240, pl = 64, pr = 14, pt = 14, pb = 30, mx = Math.max(...B) * 1.08, mn = rev * 0.9;
    const X = i => pl + i * (W - pl - pr) / 3, Y = v => pt + (mx - v) / (mx - mn) * (H - pt - pb);
    let g = ""; for (let k = 0; k <= 4; k++) { const v = mn + (mx - mn) * k / 4; g += `<line x1="${pl}" x2="${W - pr}" y1="${Y(v)}" y2="${Y(v)}" stroke="#E2E8F3"/><text x="${pl - 8}" y="${Y(v) + 4}" font-size="11" text-anchor="end">৳${cr(v)}</text>`; }
    const line = (arr, c, d) => `<polyline fill="none" stroke="${c}" stroke-width="3" ${d ? 'stroke-dasharray="6 6"' : ""} points="${arr.map((v, i) => X(i) + "," + Y(v)).join(" ")}"/>` + arr.map((v, i) => `<circle cx="${X(i)}" cy="${Y(v)}" r="5" fill="${c}" stroke="#fff" stroke-width="2"/>`).join("");
    const area = `<polygon fill="url(#ga)" points="${B.map((v, i) => X(i) + "," + Y(v)).join(" ")} ${[...A].reverse().map((v, i) => X(3 - i) + "," + Y(v)).join(" ")}"/>`;
    $("ch").innerHTML = `<svg viewBox="0 0 ${W} ${H}" role="img" aria-label="৩ বছরের আয়ের তুলনা"><defs><linearGradient id="ga" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#1F4FE0" stop-opacity=".22"/><stop offset="1" stop-color="#1F4FE0" stop-opacity=".04"/></linearGradient></defs>${g}${area}${line(A, "#8A94AA", 1)}${line(B, "#1F4FE0")}${["এখন", "বছর ১", "বছর ২", "বছর ৩"].map((l, i) => `<text x="${X(i)}" y="${H - 8}" font-size="12" text-anchor="middle">${l}</text>`).join("")}</svg>`;
    window._calc = { rev, g0, g1, m0, m1, y3: B[3], extraRev, extraP };
  }
  I.forEach(k => $(k).addEventListener("input", calc)); calc();
  $("cl-send").addEventListener("click", () => { const n = $("cl-name").value.trim(), p = $("cl-phone").value.trim();
    if (!n || !p) { $("cl-err").hidden = false; return; } $("cl-err").hidden = true; const c = window._calc;
    PX.adminSave("prosar-admin:calcs", { id: "GC-" + String(Date.now()).slice(-5), name: n, phone: p, rev: "৳" + cr(c.rev), target: bn(Math.round(c.g1 * 100)) + "%", y3: "৳" + cr(c.y3), extra: "৳" + cr(c.extraP), extraNum: Math.round(c.extraP * 100000) });
    $("cl-name").value = ""; $("cl-phone").value = ""; $("cl-ok").hidden = false; });
})();'''
PAGES["growth-calculator.html"] = ("Growth Calculator", "Growth Calculator — বর্তমান আয়, প্রবৃদ্ধি আর margin দিয়ে ৩ বছরে সম্ভাব্য আয় ও বাড়তি লাভ হিসাব করুন।",
 phero([(None, "Growth Calculator")], "৩ বছরে আপনার ব্যবসা <em>কোথায় যেতে পারে?</em>", "Slider সরান — সাথে সাথে দেখুন এখনকার গতিতে আর পরিকল্পিত প্রবৃদ্ধিতে আয় ও লাভের পার্থক্য।") + f'''
<section class="sec"><div class="wrap calc">
  <div class="cin reveal">
    <div><label for="rev">বর্তমান বার্ষিক আয় <output id="o-rev" for="rev"></output></label><input type="range" id="rev" min="50" max="5000" step="50" value="1000"><small>লাখ টাকায় — ৫০ লাখ থেকে ৫০ কোটি</small></div>
    <div><label for="g0">এখনকার বার্ষিক প্রবৃদ্ধি <output id="o-g0" for="g0"></output></label><input type="range" id="g0" min="0" max="30" step="1" value="8"></div>
    <div><label for="g1">পরিকল্পিত প্রবৃদ্ধির লক্ষ্য <output id="o-g1" for="g1"></output></label><input type="range" id="g1" min="5" max="50" step="1" value="20"><small>Strategy ও বাস্তবায়নের পরে লক্ষ্য</small></div>
    <div><label for="m0">বর্তমান নিট লাভের হার <output id="o-m0" for="m0"></output></label><input type="range" id="m0" min="1" max="30" step="1" value="10"></div>
    <div><label for="m1">লাভের হার বাড়ানোর লক্ষ্য (৩ বছরে) <output id="o-m1" for="m1"></output></label><input type="range" id="m1" min="0" max="10" step="1" value="3"><small>খরচ কমানো ও দক্ষতা থেকে</small></div>
  </div>
  <div class="cout reveal">
    <div class="cres"><div class="hl"><span>৩ বছর পরে বার্ষিক আয়</span><b id="r1">—</b></div><div><span>৩ বছরে বাড়তি আয়</span><b id="r2">—</b></div><div><span>৩ বছরে বাড়তি লাভ</span><b id="r3">—</b></div></div>
    <div class="chart" id="ch"></div>
    <div class="legend"><span><i style="--c:#8A94AA"></i>এখনকার গতিতে</span><span><i style="--c:#1F4FE0"></i>পরিকল্পিত প্রবৃদ্ধিতে</span></div>
    <table class="ctbl"><thead><tr><th>বছর</th><th>এখনকার গতিতে আয়</th><th>পরিকল্পিত আয়</th><th>বাড়তি লাভ</th></tr></thead><tbody id="tb"></tbody></table>
    <div class="lead-box"><b style="color:var(--navy)">এই হিসাব নিয়ে বিশেষজ্ঞের সাথে কথা বলুন</b><p style="margin:4px 0 10px;color:var(--muted);font-size:15px">নাম আর নম্বর দিন — আমরা কল করে বিস্তারিত ব্যাখ্যা দেব।</p>
      <div class="nf2"><label class="sr-only" for="cl-name">আপনার নাম</label><input id="cl-name" autocomplete="name" placeholder="আপনার নাম"><label class="sr-only" for="cl-phone">মোবাইল নম্বর</label><input id="cl-phone" type="tel" inputmode="tel" autocomplete="tel" placeholder="মোবাইল নম্বর"><button class="btn btn-blue" type="button" id="cl-send">কল চাই</button></div>
      <p class="err" id="cl-err" hidden style="margin-top:8px">নাম আর মোবাইল নম্বর দিন।</p>
      <p id="cl-ok" hidden style="margin:10px 0 0;color:var(--ok);font-weight:700">ধন্যবাদ! আমরা শীঘ্রই কল করব। (demo — কোথাও পাঠানো হয়নি) <a href="admin.html#demo">🔐 Admin panel-এ দেখুন →</a></p></div>
    <p class="demo-tag" style="white-space:normal;margin:14px 0 0">এটা শুধু একটা আনুমানিক হিসাব — আসল সম্ভাবনা আপনার বাজার আর প্রতিষ্ঠান দেখে বলা যায়।</p>
  </div>
</div></section>
{cta()}''', CALC_JS)

# ---- careers ----
JOB_OPTS = "".join(f"<option>{j[0]}</option>" for j in JOBS)
PAGES["careers.html"] = ("Careers", "Prosar Consulting-এ চাকরি — consultant, analyst, finance আর digital-এ খোলা পদ।",
 phero([("about.html", "আমাদের কথা"), (None, "Careers")], "বড় সমস্যা সমাধানে <em>আমাদের সাথে যোগ দিন</em>", "দেশের নামকরা প্রতিষ্ঠানের সাথে কাজ, দ্রুত শেখা আর পরিষ্কার career path।") + f'''
<section class="sec"><div class="wrap split">
  <div class="reveal">{ph("careers", "Co-working space-এ হাসিমুখে আলোচনা করছে তরুণ professional-রা", 1400, 939, "people")}</div>
  <div>{head("কেন Prosar", "এখানে কাজ করলে <em>যা পাবেন</em>", "", center=False)}
    <div class="reasons">
      <div class="rs reveal"><i>{ic("up", 22)}</i><div><b>দ্রুত শেখা</b><span>প্রথম বছরেই ৪–৫টা ভিন্ন industry।</span></div></div>
      <div class="rs reveal"><i>{ic("book", 22)}</i><div><b>Training budget</b><span>বছরে certification ও course-এর খরচ।</span></div></div>
      <div class="rs reveal"><i>{ic("clock", 22)}</i><div><b>Hybrid কাজ</b><span>সপ্তাহে ২ দিন বাসা থেকে।</span></div></div>
      <div class="rs reveal"><i>{ic("heart", 22)}</i><div><b>পরিবারের স্বাস্থ্যবীমা</b><span>নিজের আর পরিবারের জন্য।</span></div></div>
    </div></div>
</div></section>
<section class="sec soft"><div class="wrap">
  {head("খোলা পদ", "এখন <em>নিয়োগ চলছে</em>", "Demo পদ — আসল website-এ client-এর নিজের পদ বসবে।")}
  <div class="jobs">{"".join(f'<div class="job reveal"><div><h3>{t}</h3><p>{d}</p><div class="chips"><span>📍 {l}</span><span>{ty}</span><span>অভিজ্ঞতা: {e}</span></div></div><button class="btn btn-blue btn-sm" type="button" data-apply="{t}">আবেদন করুন</button></div>' for t, l, ty, e, d in JOBS)}</div>
</div></section>
<dialog class="mod" id="apply" aria-labelledby="ap-t"><div class="mh"><h2 id="ap-t">আবেদন করুন</h2><p id="ap-sub"></p><button class="x" type="button" data-close aria-label="বন্ধ করুন">×</button></div>
  <div class="mb" id="ap-form"><div class="form">
    <div class="fld"><label for="a-name">পুরো নাম</label><input id="a-name" autocomplete="name"></div>
    <div class="fld"><label for="a-phone">মোবাইল নম্বর</label><input id="a-phone" type="tel" inputmode="tel" autocomplete="tel" placeholder="01XXXXXXXXX"></div>
    <div class="fld full"><label for="a-mail">ইমেইল</label><input id="a-mail" type="email" autocomplete="email"></div>
    <div class="fld full"><label for="a-pos">পদ</label><select id="a-pos">{JOB_OPTS}</select></div>
    <div class="fld full"><label for="a-cv">CV-র link (Google Drive / LinkedIn)</label><input id="a-cv" type="url" placeholder="https://"></div>
    <p class="err full" id="a-err" hidden>নাম, মোবাইল আর ইমেইল দিন।</p>
    <button class="btn btn-blue full" type="button" id="a-send">আবেদন পাঠান</button></div></div>
  <div class="mb ok" id="ap-ok" hidden><div class="okc">{ic("check", 34)}</div><h3 style="margin:0;color:var(--navy)">আবেদন পেয়েছি!</h3><p>বাছাই হলে ২ সপ্তাহের মধ্যে যোগাযোগ করব। (demo — কোথাও পাঠানো হয়নি)</p><a class="btn btn-line" href="admin.html#demo">🔐 Admin panel-এ আবেদনটা দেখুন →</a><button class="btn btn-blue" type="button" data-close>ঠিক আছে</button></div>
</dialog>
{cta("পছন্দের পদ নেই?", "CV পাঠিয়ে রাখুন — careers@prosarconsulting.com, subject-এ লিখুন “General Application”।")}''', r'''
(function(){ const $ = id => document.getElementById(id), d = $("apply");
  document.querySelectorAll("[data-apply]").forEach(b => b.addEventListener("click", () => { $("a-pos").value = b.dataset.apply; $("ap-sub").textContent = b.dataset.apply; $("ap-form").hidden = false; $("ap-ok").hidden = true; d.showModal ? d.showModal() : d.setAttribute("open", ""); $("a-name").focus(); }));
  $("a-send").addEventListener("click", () => { const n = $("a-name").value.trim(), p = $("a-phone").value.trim(), m = $("a-mail").value.trim();
    if (!n || !p || !/^\S+@\S+\.\S+$/.test(m)) { $("a-err").hidden = false; return; } $("a-err").hidden = true;
    const pos = $("a-pos").value; PX.adminSave("prosar-admin:apps", { id: "AP-" + String(Date.now()).slice(-5), name: n, phone: p, email: m, position: pos, posArr: [[pos, 1]], cv: $("a-cv").value.trim() || "—" });
    ["a-name", "a-phone", "a-mail", "a-cv"].forEach(x => $(x).value = ""); $("ap-form").hidden = true; $("ap-ok").hidden = false; });
})();''')

# ---- contact / booking ----
BOOK_JS = r'''
(function(){ const $ = id => document.getElementById(id), bn = PX.bn;
  const DN = ["রবিবার", "সোমবার", "মঙ্গলবার", "বুধবার", "বৃহস্পতিবার", "শুক্রবার", "শনিবার"], SL = ["১০:০০", "১১:৩০", "০২:০০", "০৩:৩০", "০৫:০০"], SH = [[10, 0], [11, 30], [14, 0], [15, 30], [17, 0]];
  const days = []; const d0 = new Date(); d0.setHours(0, 0, 0, 0);
  for (let i = 1; days.length < 10; i++) { const d = new Date(d0); d.setDate(d0.getDate() + i); if (d.getDay() !== 5 && d.getDay() !== 6) days.push(d); }
  const busy = (d, k) => ((d.getDate() * 7 + d.getMonth() * 3 + k * 5) % 9) < 3;  // demo: কিছু slot আগেই বুক
  let sd = null, ss = null, mode = "অফিসে";
  const lbl = d => d.toLocaleDateString("bn-BD", { day: "numeric", month: "long" });
  $("days").innerHTML = days.map((d, i) => `<button class="day" type="button" data-d="${i}" aria-pressed="false" aria-label="${DN[d.getDay()]}, ${lbl(d)}">${DN[d.getDay()].slice(0, 3)}<b>${bn(d.getDate())}</b>${d.toLocaleDateString("bn-BD", { month: "short" })}</button>`).join("");
  function slots(){ const d = days[sd]; $("slots").innerHTML = SL.map((s, k) => `<button class="slot" type="button" data-s="${k}" aria-pressed="${ss === k}"${busy(d, k) ? ' disabled aria-label="' + s + ' — বুক হয়ে গেছে"' : ""}>${s}${k < 2 ? " AM" : " PM"}</button>`).join(""); }
  function sum(){ $("sum").textContent = sd == null ? "তারিখ আর সময় বাছাই করুন" : ss == null ? `${DN[days[sd].getDay()]}, ${lbl(days[sd])} — এবার সময় বাছাই করুন` : `✓ ${DN[days[sd].getDay()]}, ${lbl(days[sd])} · ${SL[ss]}${ss < 2 ? " AM" : " PM"} · ${mode}`; }
  $("days").addEventListener("click", e => { const b = e.target.closest(".day"); if (!b) return; sd = +b.dataset.d; ss = null; document.querySelectorAll(".day").forEach(x => x.setAttribute("aria-pressed", String(x === b))); $("slotwrap").hidden = false; slots(); sum(); });
  $("slots").addEventListener("click", e => { const b = e.target.closest(".slot"); if (!b || b.disabled) return; ss = +b.dataset.s; slots(); sum(); });
  document.querySelectorAll("[data-mode]").forEach(b => b.addEventListener("click", () => { mode = b.dataset.mode; document.querySelectorAll("[data-mode]").forEach(x => x.setAttribute("aria-pressed", String(x === b))); sum(); }));
  const q = new URLSearchParams(location.search), svc = q.get("svc"); if (svc) [...$("f-svc").options].forEach(o => { if (o.dataset.slug === svc) o.selected = true; });
  sum();
  let ics = "";
  $("f-submit").addEventListener("click", () => { const n = $("f-name").value.trim(), p = $("f-phone").value.trim();
    if (sd == null || ss == null) { $("f-err").textContent = "আগে তারিখ আর সময় বাছাই করুন।"; $("f-err").hidden = false; $("days").scrollIntoView({ behavior: "smooth", block: "center" }); return; }
    if (!n || !p) { $("f-err").textContent = "নাম আর মোবাইল নম্বর দিন।"; $("f-err").hidden = false; return; } $("f-err").hidden = true;
    const d = days[sd], [h, m] = SH[ss], st = new Date(d); st.setHours(h, m); const en = new Date(st.getTime() + 45 * 60000);
    const when = `${DN[d.getDay()]}, ${lbl(d)} · ${SL[ss]}${ss < 2 ? " AM" : " PM"}`, sv = $("f-svc").value;
    PX.adminSave("prosar-admin:bookings", { id: "BK-" + String(Date.now()).slice(-5), name: n, company: $("f-co").value.trim() || "—", phone: p, service: sv, svcArr: [[sv, 1]], when, mode, msg: $("f-msg").value.trim() });
    const f = x => x.toISOString().replace(/[-:]/g, "").slice(0, 15) + "Z";
    ics = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//Prosar Consulting demo//BN", "BEGIN:VEVENT", "UID:" + Date.now() + "@prosar-demo", "DTSTAMP:" + f(new Date()), "DTSTART:" + f(st), "DTEND:" + f(en), "SUMMARY:Prosar Consulting — consultation (" + sv + ")", "LOCATION:" + (mode === "অফিসে" ? "Prosar Consulting, Gulshan-2, Dhaka (demo)" : "Online video call"), "END:VEVENT", "END:VCALENDAR"].join("\r\n");
    $("ok-when").textContent = when + " · " + mode; $("ok-name").textContent = ", " + n;
    ["f-name", "f-co", "f-phone", "f-msg"].forEach(x => $(x).value = ""); const dlg = $("ok"); dlg.showModal ? dlg.showModal() : dlg.setAttribute("open", ""); });
  $("ics").addEventListener("click", () => { const a = document.createElement("a"); a.href = URL.createObjectURL(new Blob([ics], { type: "text/calendar" })); a.download = "prosar-consultation.ics"; a.click(); PX.toast("Calendar file download হয়েছে"); });
})();'''
PAGES["contact.html"] = ("যোগাযোগ — Consultation বুক করুন", "Prosar Consulting-এ ফ্রি ৪৫ মিনিটের consultation বুক করুন — তারিখ আর সময় নিজেই বাছাই করুন।",
 phero([(None, "যোগাযোগ")], "ফ্রি Consultation <em>বুক করুন</em>", "তারিখ আর সময় নিজেই বাছাই করুন — অফিসে বা online, ৪৫ মিনিটের আলোচনা।") + f'''
<section class="sec"><div class="wrap book">
  <div class="bk reveal"><h2>আপনার সুবিধামতো সময়</h2><p style="margin:0;color:var(--muted);font-size:15px">রবি–বৃহস্পতি · ধূসর slot আগেই বুক হয়ে গেছে</p>
    <div class="step"><em>১</em>তারিখ বাছাই করুন</div><div class="days" id="days" role="group" aria-label="তারিখ"></div>
    <div id="slotwrap" hidden><div class="step"><em>২</em>সময় বাছাই করুন</div><div class="slots" id="slots" role="group" aria-label="সময়"></div></div>
    <div class="step"><em>৩</em>কোথায় কথা বলবেন</div><div class="mode" role="group" aria-label="মিটিংয়ের ধরন"><button class="tab" type="button" data-mode="অফিসে" aria-pressed="true">🏢 আমাদের অফিসে</button><button class="tab" type="button" data-mode="Online ভিডিও কল" aria-pressed="false">💻 Online ভিডিও কল</button></div>
    <div class="summary" id="sum" aria-live="polite"></div>
    <div class="step"><em>৪</em>আপনার তথ্য</div>
    <form class="form" onsubmit="return false" novalidate>
      <div class="fld"><label for="f-name">পুরো নাম</label><input id="f-name" autocomplete="name"></div>
      <div class="fld"><label for="f-co">প্রতিষ্ঠানের নাম</label><input id="f-co" autocomplete="organization"></div>
      <div class="fld"><label for="f-phone">মোবাইল নম্বর</label><input id="f-phone" type="tel" inputmode="tel" autocomplete="tel" placeholder="01XXXXXXXXX"></div>
      <div class="fld"><label for="f-svc">কোন বিষয়ে কথা বলবেন?</label><select id="f-svc">{SVC_OPTS}</select></div>
      <div class="fld full"><label for="f-msg">সংক্ষেপে আপনার লক্ষ্য বা সমস্যা <span style="font-weight:400;color:var(--muted)">(ঐচ্ছিক)</span></label><textarea id="f-msg" placeholder="যেমন: আগামী ২ বছরে আয় দ্বিগুণ করতে চাই…"></textarea></div>
      <p class="err full" id="f-err" hidden></p>
      <button class="btn btn-blue full" type="button" id="f-submit">Consultation নিশ্চিত করুন</button>
    </form></div>
  <div class="cinfo reveal">
    <div class="ci"><i>{ic("phone", 22)}</i><div><b>কল করুন</b><a href="tel:+8801XXXXXXXXX" data-tel data-phone>01XXX-XXXXXX</a></div></div>
    <div class="ci"><i>{ic("wa", 22)}</i><div><b>WhatsApp</b><a href="#" data-wa>WhatsApp-এ মেসেজ দিন</a></div></div>
    <div class="ci"><i>{ic("mail", 22)}</i><div><b>ইমেইল</b><a href="mailto:hello@prosarconsulting.com">hello@prosarconsulting.com</a></div></div>
    <div class="ci"><i>{ic("pin", 22)}</i><div><b>অফিস</b><span>লেভেল ১১, ট্রেড টাওয়ার (demo), গুলশান-২, ঢাকা-১২১২</span></div></div>
    <div class="ci"><i>{ic("clock", 22)}</i><div><b>সময়</b><span>রবি–বৃহস্পতি, সকাল ৯টা – সন্ধ্যা ৬টা</span></div></div>
    <div class="map" role="img" aria-label="অফিসের map-এর জায়গা">📍 Prosar Consulting — গুলশান-২, ঢাকা<br>(Demo map — আসল website-এ Google Map বসবে)</div>
  </div>
</div></section>
<section class="sec soft"><div class="wrap">{head("প্রশ্ন", "সাধারণ <em>জিজ্ঞাসা</em>")}{faq_html(FAQ_ALL[:4])}</div></section>
<dialog class="mod" id="ok" aria-labelledby="ok-title"><div class="mb ok"><div class="okc">{ic("check", 34)}</div><h3 id="ok-title" style="margin:0;color:var(--navy);font-size:22px">বুকিং নিশ্চিত<span id="ok-name"></span>!</h3>
  <p><b id="ok-when"></b></p><p>এক কর্মদিবসের মধ্যে কল করে নিশ্চিত করব। (demo — কোথাও পাঠানো হয়নি)</p>
  <button class="btn btn-blue" type="button" id="ics">📅 Calendar-এ যোগ করুন (.ics)</button><a class="btn btn-line" href="admin.html#demo">🔐 Admin panel-এ বুকিংটা দেখুন →</a><button class="btn btn-line" type="button" data-close>বন্ধ করুন</button></div></dialog>''', BOOK_JS)

# ---- faq ----
PAGES["faq.html"] = ("প্রশ্নোত্তর", "Prosar Consulting নিয়ে সাধারণ প্রশ্ন — ফ্রি consultation, fee, গোপনীয়তা, কাজের এলাকা।",
 phero([(None, "প্রশ্নোত্তর")], "সাধারণ <em>প্রশ্নোত্তর</em>", "উত্তর না পেলে সরাসরি জিজ্ঞেস করুন — ফোনে বা WhatsApp-এ।") + f'''
<section class="sec"><div class="wrap">{faq_html(FAQ_ALL)}</div></section>
{cta("আরও কিছু জানতে চান?", "আমাদের টিমের সাথে সরাসরি কথা বলুন।")}''')

# ---- legal ----
NOTE = '<p class="note">Demo template — আসল website-এ client-এর আইনজীবীর দেখে নেওয়া নীতি বসবে।</p>'
PAGES["privacy.html"] = ("গোপনীয়তা নীতি", "Prosar Consulting-এর গোপনীয়তা নীতি — কোন তথ্য নিই, কেন, আর কীভাবে রাখি।",
 phero([(None, "গোপনীয়তা নীতি")], "গোপনীয়তা <em>নীতি</em>", "আপনার তথ্য কীভাবে নিই, রাখি আর ব্যবহার করি।") + f'''
<section class="sec"><div class="wrap prose" style="max-width:860px">{NOTE}
<h2>১. কোন তথ্য নিই</h2><p>Consultation, Growth Calculator, newsletter বা চাকরির form-এ দেওয়া নাম, প্রতিষ্ঠান, মোবাইল, ইমেইল আর বার্তা। কাজ শুরু হলে চুক্তি অনুযায়ী ব্যবসার তথ্য।</p>
<h2>২. কেন নিই</h2><p>যোগাযোগ, মিটিংয়ের সময় ঠিক করা, চুক্তির কাজ করা আর (আপনি চাইলে) newsletter পাঠানো।</p>
<h2>৩. কার সাথে শেয়ার করি</h2><p>কারো সাথে নয় — আইনগত বাধ্যবাধকতা ছাড়া। প্রথম মিটিংয়েই NDA।</p>
<h2>৪. কতদিন রাখি</h2><p>চুক্তি শেষে আইন অনুযায়ী দরকারি সময় পর্যন্ত, তারপর নিরাপদে মুছে ফেলা হয়।</p>
<h2>৫. আপনার অধিকার</h2><p>তথ্য দেখতে, ঠিক করতে বা মুছতে বলতে পারেন; newsletter যেকোনো সময় বন্ধ করা যায় — <a href="contact.html">যোগাযোগ করুন</a>।</p>
</div></section>''')
PAGES["terms.html"] = ("শর্তাবলি", "Prosar Consulting-এর সেবার শর্তাবলি — proposal, fee, বাতিল, দায় আর মেধাস্বত্ব।",
 phero([(None, "শর্তাবলি")], "সেবার <em>শর্তাবলি</em>", "কাজ শুরুর আগে যে নিয়মগুলো দুই পক্ষ মেনে নিই।") + f'''
<section class="sec"><div class="wrap prose" style="max-width:860px">{NOTE}
<h2>১. Proposal ও চুক্তি</h2><p>প্রতিটা কাজের আগে লিখিত proposal — পরিধি, সময়, fee আর দল। দুই পক্ষের সই হলে কাজ শুরু।</p>
<h2>২. Fee ও payment</h2><p>সাধারণত ৩০% শুরুতে, বাকিটা ধাপ অনুযায়ী। ফলের সাথে যুক্ত fee থাকলে তা চুক্তিতে আলাদা লেখা থাকে।</p>
<h2>৩. বাতিল</h2><p>১৫ দিনের লিখিত নোটিশে বাতিল করা যায়; ততদিনের কাজের fee প্রযোজ্য।</p>
<h2>৪. দায়</h2><p>পরামর্শ দেওয়া হয় পাওয়া তথ্যের ভিত্তিতে; চূড়ান্ত ব্যবসায়িক সিদ্ধান্ত প্রতিষ্ঠানের নিজের।</p>
<h2>৫. মেধাস্বত্ব</h2><p>Fee পরিশোধের পর প্রজেক্টের রিপোর্ট ও model client-এর; আমাদের সাধারণ পদ্ধতি ও template আমাদের থাকে।</p>
<h2>৬. গোপনীয়তা</h2><p>দেখুন <a href="privacy.html">গোপনীয়তা নীতি</a>।</p>
</div></section>''')

# ---------------- i18n ----------------
DP = SRC / "i18n.en.json"
I18N_DICT = json.loads(DP.read_text(encoding="utf-8")) if DP.exists() else {}
BP = SRC / "i18n.blocks.json"
I18N_BLOCKS = json.loads(BP.read_text(encoding="utf-8")) if BP.exists() else {}
I18N_RX = [
  [r"^বছর (\S+)$", "Year $1"],
  [r"^৳(\S+) কোটি$", "৳$1 crore"], [r"^\+৳(\S+) কোটি$", "+৳$1 crore"], [r"^(\S+) কোটি$", "$1 crore"],
  [r"^৳(\S+) লাখ$", "৳$1 lakh"], [r"^\+৳(\S+) লাখ$", "+৳$1 lakh"], [r"^(\S+) লাখ$", "$1 lakh"],
  [r"^(\S+বার), (\S+) (\S+)$", "$1, $3 $2"],
  [r"^(\S+বার, \S+ \S+) — এবার সময় বাছাই করুন$", "$1 — now choose a time"],
  [r"^✓ (\S+বার, \S+ \S+) · (\S+ [AP]M) · (.+)$", "✓ $1 · $2 · $3"],
  [r"^(\S+বার, \S+ \S+) · (\S+ [AP]M) · (.+)$", "$1 · $2 · $3"],
  [r"^(\S+বার, \S+ \S+) · (\S+ [AP]M)$", "$1 · $2"],
  [r"^(\S+)(?: [AP]M)? — বুক হয়ে গেছে$", "$1 — already booked"],
  [r"^(.+) · (\S+) (\S+) (\S+) · (\S+) মিনিট পড়া$", "$1 · $2 $3 $4 · $5 min read"],
  [r"^(\S+) (জানুয়ারি|ফেব্রুয়ারি|মার্চ|এপ্রিল|মে|জুন|জুলাই|আগস্ট|সেপ্টেম্বর|অক্টোবর|নভেম্বর|ডিসেম্বর) (\S+)$", "$1 $2 $3"],
  [r"^, (.+)$", ", $1"],
]
I18N_KIT = (ROOT / "templates" / "i18n" / "i18n.js").read_text(encoding="utf-8")
I18N_JS = "window.I18N = " + json.dumps({"key": "prosar-lang", "dict": I18N_DICT, "rx": I18N_RX, "blocks": I18N_BLOCKS}, ensure_ascii=False).replace("</", "<\\/") + ";\n" + I18N_KIT

# ---------------- write ----------------
cfg = OUT / "themekit.config.js"
for fname, val in PAGES.items():
    title, desc, body = val[0], val[1], val[2]
    js = val[3] if len(val) > 3 else ""
    (OUT / fname).write_text(page(fname, title, desc, body, js), encoding="utf-8")
    if cfg.exists():
        subprocess.run([sys.executable, str(ROOT / "tools" / "add_themekit.py"), str(OUT / fname), str(cfg)], check=True, stdout=subprocess.DEVNULL)
print("built", len(PAGES), "pages:", ", ".join(PAGES))
