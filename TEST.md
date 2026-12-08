# TEST.md — Test result আর test থেকে শেখা

এই file-এ প্রতিটা test run-এর ফল আর তা থেকে যা শিখেছি সেগুলো থাকবে। **নিয়ম:** প্রতিটা পরিবর্তনের পরে test চালিয়ে নতুন result এখানে সবার উপরে যোগ হবে, আর একই commit-এ `LEARNINGS.md`, `README.md`, `WORKFLOW.md` আর diagram-এর সাথে push হবে।

---

## কীভাবে test চালাই

| Test | Command | Pass মানে |
|---|---|---|
| Responsive (৯টা width: 320, 360, 390, 414, 768, 834, 1024, 1280, 1920) | `python3 tools/responsive_check.py \| grep -v "skip \[-999"` | শুধু `done` লেখা আসে, কোনো overflow নেই |
| Contrast (WCAG), সব রঙে | `python3 tools/quality_check.py --all --no-lighthouse --themes` | প্রতিটা demo-তে `0 problem(s)` |
| Lighthouse (mobile) | `python3 tools/quality_check.py demos/<নাম>` | Accessibility / Best Practices / SEO 100 |
| Export-proof (single file) | `python3 tools/standalone.py` → `dist/<নাম>/index.html` আলাদা খালি folder-এ কপি করে `file://` দিয়ে খোলা, পুরো page scroll করে | সব ছবি load হয়, **খালি placeholder = শুধু যে ছবি এখনো আসেনি**, brand নাম + logo বদলায় |
| Brand preview আর ribbon | Playwright: "রঙ ও brand" → নাম + logo → "দেখুন" | header, page-এর লেখা আর title-এ নতুন নাম; logo বসে; ribbon একটাই |
| Popup / form | Sandbox iframe-এ click test | Thank-you popup খোলে, কোথাও কিছু পাঠায় না |
| Diagram | প্রতিটা ```` ```mermaid ```` block `mmdc` দিয়ে render | সব diagram error ছাড়া ছবি হয় |

---

## Test result

### 2026-12-06 — মজুদ (Stock & Inventory software)

| Test | Result |
|---|---|
| ১৮টা page | সব খোলে, JS error ০ ✅ |
| Search (Ctrl+K) | chal / চাল / rice → মিনিকেট চাল; tel → সয়াবিন তেল; dim → ডিম ✅ |
| GRN | ৫০টা মুগ ডাল গ্রহণ → স্টক ০ থেকে ৫০, supplier বাকি বাড়ে ✅ |
| বিক্রি | barcode scan + নাম লিখে Enter → ২টা সারি; invoice খোলে; FEFO — আগে মেয়াদ শেষ হওয়া batch ১২ থেকে ৯ হলো ✅; স্টকের বেশি বিক্রি আটকায় ✅ |
| Transfer / Adjustment / Count | "গন্তব্যের কম মাল বসান" ৩৬ সারি → transfer; adjustment নোটসহ; count — একটা ভুল সংখ্যা + বাকি system-এর সমান → apply ✅ |
| PO | কম স্টক থেকে ৪টা PO draft; একটা PO-র "মাল গ্রহণ" → GRN → PO "সব এসেছে" ✅ |
| ফেরত / পেমেন্ট / মেয়াদ | ক্রেতার ফেরত, customer-এর টাকা পাওয়া, মেয়াদ শেষ batch সরানো ✅ |
| পণ্য | নতুন পণ্য + শুরুর স্টক, খোঁজা, stock card ✅ |
| Role | Staff-এ Report menu লুকানো ✅ |
| English | বাংলা বাকি শুধু ৳ আর "বাং" বোতাম ✅ |
| Mobile 390px | dashboard, পণ্য, বিক্রি, report, PO — overflow নেই ✅ |
| Quality | Lighthouse: Performance ৯৬, Accessibility ১০০, Best Practices ৯৬ (login ছবি এখনো নেই), SEO ১০০; contrast ০ ✅ |
| প্রথম চেষ্টায় যা ভুল ছিল | কম স্টক ০, ৪০টা মেয়াদ শেষ batch, আজকের বিক্রি নেই, desktop-এ ☰ বোতাম দেখা যাচ্ছিল ❌ → সব ঠিক |
| User review | "very poor ui also colour" ❌ → পুরো নতুন design |

### 2026-12-06 — মজুদ নতুন design (v2)

| Test | Result |
|---|---|
| আগের ৩০টা flow test | ২৮ pass, JS error ০ (বাকি ২টা test-এর নিজের: ভুল barcode অংশ, পচনশীল মালের ২০টা batch — আসল সমস্যা না) ✅ |
| Dashboard | hero, ৪টা gradient KPI, বিক্রি বনাম কেনা, সতর্কতা, donut, সেরা ৫, গুদাম ring, মেয়াদ, movement, CTA — সব আসে ✅ |
| Dark mode | সব card, table, chart, dialog গাঢ় রঙে ঠিক ✅ |
| পণ্যের grid | ছবি, দাম, স্টক bar; list/grid বদল মনে রাখে ✅ |
| Mobile 390px | login (সাদা ফাঁক ছিল ❌ → ঠিক), dashboard, পণ্য, বিক্রি, report, PO — overflow নেই ✅ |
| Quality | Lighthouse: Performance ৯২, Accessibility ১০০, SEO ১০০; contrast ০ ✅ |
| User review | **"perfect"** ✅ (responsive fix-এর পর) |

### 2026-12-06 — উদ্যোগ Business OS (v1)

| Test | Result |
|---|---|
| Seed | ৯০ দিন: ১,৬৭৬ বিক্রি, ৩৪৮ WhatsApp অর্ডার, ৪২৭ খরচ, ২৪৬ ক্রেতা; কোনো পণ্যের স্টক মাইনাস না; প্রতিটা ক্রেতার বাকি = invoice-এর বাকির যোগফল ✅ |
| POS | ৩ পণ্য (একটা scan), ছাড়, নগদে ফেরত হিসাব, F9 → বিক্রি + receipt, স্টক কমে; নগদ ক্রেতায় বাকি বন্ধ; বিল hold/recall; পরিচিত ক্রেতায় বাকি বাড়ে ✅ |
| Invoice ও বাকি | নতুন invoice (পাইকারি দাম ১৪% কম, শেষ তারিখ +১৫ দিন), টাকা আদায় ঠিক invoice-এ বসে ✅ |
| WhatsApp | message paste → ২টা পণ্য + qty + ফোন + এলাকা; কনফার্ম → invoice + স্টক −২; প্যাক → কুরিয়ার → ডেলিভারি → পুরো টাকা আদায় + কুরিয়ার খরচ; বাতিলে স্টক ফেরে ✅ |
| খরচ | মাসিক বিল এক click-এ, নতুন খরচ ✅ |
| ক্রেতা | নতুন ক্রেতা, profile dialog ✅ |
| Subscription | Advanced report Starter-এ blur → Pro upgrade → খুলে যায়, বিল ইতিহাসে ১টা ✅ |
| Role | ক্যাশিয়ার report/খরচ খুলতে পারে না, লাভ দেখে না ✅ |
| English + dark mode | সব ২৩টা page + ৭টা report tab, JS error ০ ✅ |
| Responsive | ৭ width × ২৩ page + ৬ dialog: overflow ০ (৩২০-এ topbar ❌ → ঠিক; ১২৮০-এ WhatsApp card ❌ → ঠিক) ✅ |
| Quality | Lighthouse: Performance ৮৫, Accessibility ১০০, Best Practices ৯৬ (ছবি এখনো নেই), SEO ১০০; contrast ০ ✅ |
| ছবি (Gemini) | একটা ছবিতে ৩টা: দোকানের illustration (নকল checkerboard background → rembg cutout + hole fill), login ছবি (দেয়ালের package label ও সাইনবোর্ড blur), ১২টা পণ্য (4×3 grid কেটে ৪২০px webp, memory card-এর ভাঙা লেখা মুছে) — console error ০ ✅ |
| User: "design is not good" | Prompt দিলাম → user ৫টা design দিলেন (dashboard, POS, WhatsApp, mobile, login) |

### 2026-12-06 — উদ্যোগ v2 — user-এর design অনুযায়ী

| Test | Result |
|---|---|
| Sidebar | Logo পাশাপাশি, সোনালি active pill, নিচে crown-সহ "Upgrade to Pro" card ✅ |
| Dashboard | নরম রঙের KPI (icon + লেখা এক লাইনে, % pill, sparkline), গাঢ় রঙের Quick action, card শিরোনামে emoji নেই, WhatsApp pipeline-এ "নতুন" সবুজ border ✅ |
| POS | Desktop-এ sidebar শুধু icon-এর সরু পাট্টি, cream canvas, সোনালি border-এর search, বড় সাদা ছবির পণ্য card, cream বিল, amber qty stepper, বড় মোট, নির্বাচিত পেমেন্ট amber ✅ |
| WhatsApp | কলামের নাম pill, প্রতি ধাপের রঙে বোতাম, সবুজ WhatsApp ও লাল বাতিল বোতাম ✅ |
| Login | বাম: amber→maroon headline + দোকানের ছবি + ৩টা glass card + chips; ডান: সাদা card, password দেখুন, নিচে footer ও social icon ✅ |
| ❌ → ঠিক | POS card কেটে যাচ্ছিল (grid row container-এর উচ্চতায় চেপে গিয়েছিল) → `grid-auto-rows:max-content`; login-এ পুরনো `main` padding → `padding:0`; mobile login-এ glass card headline-এর ওপর → নিচে সরানো |
| Flow test | ৩৭/৩৮ (বাকিটা test-এর হিসাব, software ঠিক), JS error ০ ✅ |
| Responsive | ৭ width × ২৩ page — overflow ০ ✅ |
| User: "color sense is very bad, make a colour by yourself" | নিজের palette — নিচে v3 |

### 2026-12-08 — কর্মী HR: বাসা থেকে কাজ ট্র্যাকিং + খরচ ফেরত

| Test | Result |
|---|---|
| Remote flow | ১৪/১৪ ✅ — কর্মীর "বাসা থেকে check-in" (location + selfie), presence check, report ছাড়া check-out আটকায়, report দিয়ে check-out, WFH আবেদন, খরচের দাবি; HR: WFH অনুমোদন, বিস্তারিত/মানচিত্রের pin, flag filter, দাবি অনুমোদন → বেতনে যোগ → পরিশোধে "paid", remote settings |
| পুরনো flow | ১৬/১৬ ✅, smoke ৩ role × ২ ভাষা × ২৫ page — error ০ |
| Responsive | ৭ width × ২৫ page — overflow ০ ✅ |

### 2026-12-08 — কর্মী HR (HR Management software)

| Test | Result |
|---|---|
| Smoke | ৩ role (HR Manager, ম্যানেজার, কর্মী) × ২ ভাষা × ২৩ page — JS error ০ ✅ |
| Flow test | ১৬/১৬ ✅ — login, কর্মী যোগ, profile ৬ tab, ছুটি অনুমোদন, বেতন draft → অনুমোদন → পরিশোধ, payslip, ব্যাংক CSV, উৎসব বোনাস, অভিজ্ঞতার সনদ, Q4 রিভিউ, আবেদনকারী hire → নতুন কর্মী, নোটিশ, পদত্যাগ + চূড়ান্ত পাওনা, settings, কর্মীর check-in + ছুটির আবেদন |
| Responsive | ৭ width × ২৩ page + ৬ dialog — overflow ০ ✅ (বাকি শুধু ৩০px-এর ছোট icon বোতাম আর label-সহ checkbox) |
| Login ছবি | user-এর ছবি বসানো; glass card মুখ ঢাকছিল → উপরে এক সারিতে, mobile-এ লুকানো; সবুজ gradient → navy। Flow ১৬/১৬, overflow ০ ✅ |
| ❌ → ঠিক | ছুটির পাতায় "এই সপ্তাহে কে ছুটিতে" undefined crash → guard; mobile-এ ছুটি/হাজিরা পাতা ৬১২px চওড়া → `minmax(0,1fr)`; profile dialog-এর বোতাম সারি wrap হচ্ছিল না; তারা আর user avatar class clash |

### 2026-12-07 — Feature review (দুটো software) + মজুদের নতুন রং

| Test | Result |
|---|---|
| মজুদ রং | Navy sidebar, blue মূল রং (#2563EB), amber শুধু Pro/সতর্কতা, সাদা KPI card + রঙিন দাগ, hero হালকা নীল, favicon/logo নীল; dark mode-এ hero বোতামের লেখা ঠিক ✅ |
| উদ্যোগ — দিন শেষ | নোট গুনে মোট, "মিলে গেছে / কম / বেশি", ব্যাংকে জমা, পরের দিনের শুরু; আগের ৭ দিনের demo ✅ |
| উদ্যোগ — পয়েন্ট | POS-এ পয়েন্ট ব্যবহার → ছাড়, পয়েন্ট কাটে, receipt-এ আলাদা লাইন ✅ |
| উদ্যোগ — Warranty | Invoice/ফোন দিয়ে খোঁজা, কত দিন বাকি, এখনই বদলে দেওয়া (স্টক −১) → supplier → সমাধান (স্টক ফেরত) ✅ |
| উদ্যোগ — অফার | Starter-এ Pro lock, Pro-তে দল বেছে নামসহ WhatsApp তালিকা ✅ |
| উদ্যোগ — কর্মী report | Report → বিক্রি বিশ্লেষণে "কে কত বিক্রি করেছেন" ✅ |
| মজুদ — Supplier দাম তুলনা | ৩০% কেনা অন্য supplier থেকে (seed); stock card-এ শেষ দাম, গড়, সবচেয়ে কম, "সবচেয়ে সস্তা" + সাশ্রয়ের টিপ ✅ |
| মজুদ — দাম আপডেট | Category/% /৳/margin, রাউন্ড, preview, ক্রয় দামের নিচে গেলে সতর্কতা, দামের ইতিহাস ✅ |
| মজুদ — কম স্টক WhatsApp | ড্যাশবোর্ড ও পণ্য পাতা থেকে তালিকা পাঠানো ✅ |
| Test | উদ্যোগ পুরনো ৩৮/৩৮ + নতুন ১৫/১৫; মজুদ পুরনো ২৮/৩০ (আগের ২টা test-এর নিজের) + নতুন ৭/৭; JS error ০; responsive overflow ০ ✅ |
| User review | **"perfect"** ✅ (২০২৬-১২-০৭, মজুদ খোলা অবস্থায় — নতুন রং + নতুন feature দুটোই) |

### 2026-12-06 — উদ্যোগ v3 — Emerald palette

| Test | Result |
|---|---|
| Palette | Sidebar গাঢ় forest (#0B2A23), মূল রং emerald (#059669), সতর্কতা ও Pro শুধু amber (#F59E0B), background ঠান্ডা ধূসর-সাদা (#F4F7F6), card সাদা; maroon/cream/রংধনু বাদ ✅ |
| KPI | সাদা card, বাঁয়ে রঙিন দাগ + হালকা icon chip (emerald, sky, violet, amber) ✅ |
| Quick action | প্রথমটা (নতুন বিক্রি) গাঢ় emerald, বাকি ৫টা হালকা রঙের ✅ |
| দোকানের ছবি | Awning-এর maroon → emerald (region mask দিয়ে hue বদল; টব, দরজা অক্ষত) ✅ |
| সব page-এর KPI icon | আগে ৪ রঙের gradient → এখন এক রঙের হালকা chip ✅ |
| Dark mode | search, date, seg, POS, WhatsApp কলাম — সাদা অংশ ঠিক ✅ |
| Flow / responsive | ৩৭/৩৮ (বাকিটা test-এর হিসাব), overflow ০, JS error ০ ✅ |
| User review | **"perfect"** ✅ (২০২৬-১২-০৭) |

### 2026-12-06 — মজুদ responsive test

৭টা width (৩২০, ৩৭৫, ৩৯০, ৭৬৮, ১০২৪, ১২৮০, ১৪৪০px) × ১৮টা page + ৫টা dialog + stock card, Playwright দিয়ে।

| Test | Result |
|---|---|
| Page overflow (horizontal scroll) | সব width-এ সব page-এ ০ ✅ |
| Dialog overflow | বিক্রি, মাল গ্রহণ, PO, transfer, পণ্য, stock card — ০ ✅ |
| Login blob (৩২০–৭৬৮) | decoration, `.lh{overflow:hidden}`-এর ভেতরে — page scroll হয় না ✅ |
| Phone-এ পণ্যের line (বিক্রি/GRN/PO) | আগে table পাশে কেটে যেত ❌ → এখন প্রতি পণ্য একটা card (পরিমাণ/দাম/মোট label সহ) ✅ |
| Phone-এ dialog-এর বোতাম | sticky bar line-এর ওপর বসে ঢেকে দিত ❌ → phone-এ নিচে সাধারণ সারি ✅ |
| Tablet ৭৬৮–১২৫০ | ৩-কলামের শেষ একা card (গুদাম) এখন পুরো চওড়া, পাশে ফাঁকা নেই ✅ |
| Barcode "দাম দেখান" checkbox | label-এ ক্লিক হয়, label উচ্চতা ৩৬px ✅ |
| আগের ৩০টা flow test | ২৮ pass, JS error ০ (আগের মতোই ২টা test-এর নিজের) ✅ |
| User review | **"perfect"** ✅ → এরপর `software/` folder-এ সরানো, পুরনো URL 301 redirect |

### 2026-12-06 — ক্লাসঘর Admin: LMS module

| Test | Result |
|---|---|
| Website, admin না খুলে | banner + 🔔-এ demo নোটিশ; NEW20 → Pro ৳২৯৯ থেকে ৳২৩৯; YEAR500 মাসিক plan-এ বাতিল ("শুধু Pro বার্ষিক-এ চলে"); subscription-এ coupon + আসল দাম জমা ✅ |
| Certificate | ৩টা ভিডিও শেষ → certificate খুললে admin-এর Certificate-এ ১টা (একবারই) ✅ |
| Admin views | ড্যাশবোর্ডে renewal সতর্কতা, শেখার analytics (আপনার দেখা ভিডিওতে "আপনি দেখেছেন"), Renewal (৩ জন ৫ দিনের মধ্যে, ১ জন মেয়াদ শেষ, WhatsApp link), নোটিশ, Coupon (NEW20 ব্যবহার ৪৭), Certificate — JS error ০ ✅ |
| Admin → website | নতুন নোটিশ (banner) সাথে সাথে site-এ; পুরনো banner বন্ধ করলে সরে যায়; নতুন coupon EID30 → বার্ষিক ৳১,৭৪৩ ✅ |
| Mobile 390px | analytics, renewal, coupon — overflow নেই ✅ |
| Regression | আগের flow test সব pass; English-এ বাংলা বাকি শুধু "বাংলায় দেখুন"; contrast সব theme-এ ০; Lighthouse Accessibility ১০০ ✅ |
| প্রথম চেষ্টায় যা ভাঙা ছিল | dashboard-এর alert-এ বন্ধনী → syntax error, admin খুলছিল না ❌ → ঠিক; coupon ফলাফল EN-এ অনুবাদ হচ্ছিল না (rx ক্রম) ❌ → ঠিক |
| User review | ক্লাসঘর Admin LMS — "perfect" ✅ (2026-12-06) |

### 2026-12-06 — ক্লাসঘর (Video learning, ৩৮ page + Admin)

| Test | Result |
|---|---|
| Flow (`/tmp/cg_flow.py`, file://) | ফ্রি ভিডিও চলে (৯.৬s), ৯৫%-এ progress "শেষ" সেভ, নোট, গাইডলাইন checklist, quiz ঠিক উত্তর, Pro ভিডিও lock → "Demo-তে Pro" খোলে, Plans form → admin subscription, রিপোর্ট, সাহায্য, login ✅ |
| Admin upload | লাইব্রেরিতে ১৮টা seed; MP4 + ebook PDF upload → duration নিজে থেকে (০০:১০) → website-এর কোর্স তালিকায় card, `watch.html#id`-এ ভিডিও চলে; admin-এ নতুন subscription আর রিপোর্ট দেখা যায় ✅ |
| Search | পাইথন, paithon, excel, canva, ইংরেজি → শুধু সেই কোর্সের ভিডিও আর কোর্স card ✅ (আগে কোর্স card সব দেখাত, "পাইথন" ০ ❌ → ঠিক) |
| English mode | সব page-এ বাংলা বাকি শুধু ৳ চিহ্ন আর "বাংলায় দেখুন" বোতাম ✅ |
| Responsive | ৩৯০ আর ৮২০px-এ home, watch, courses — overflow নেই; mobile-এ নিচে tabbar, drawer sidebar ✅ |
| Quality | Lighthouse mobile: Performance ৯২, Accessibility ১০০, Best Practices ৯৬ (ছবি না আসায় 404), SEO ১০০; Contrast সব theme + custom রঙে ০ ✅ |
| Media | ১৮ MP4 + ৩৬ PDF (মোট ~৮.৪MB); PDF-এ বাংলা ঠিকমতো (Noto Sans Bengali), guideline এক পাতায় ✅ |
| User review | ক্লাসঘর — "perfect" ✅ (2026-12-06) |
| ছবি (১১টা: আগের ৮ + english, design, freelance) | Desktop + ৩৯০px: hero, নতুন ভিডিও তালিকা, কোর্স card, instructor, about studio — ঠিক crop, মুখ কাটা নেই; নকল brand blur ✅ |

### 2026-12-03 — Search fix (রঙিলা + নকশিঘর)

| Test | Result |
|---|---|
| Header search, desktop (`/tmp/search_t.py`) — ৩টা page থেকে (home, product, shop), বাংলা + English mode | নকশিঘর ৩২টা query, রঙিলা ১৩টা query সব ঠিক সংখ্যা দেখায় ✅ — বাংলা (শাড়ি, পাঞ্জাবি, চুড়ি, নকশিকাঁথা), Banglish (sari/saree/shari, punjabi, chudi, gohona, nokshi katha, lal sada, akashi, holud), English (bangle, jewellery, hand fan, sky blue, yellow), কোড (NG-401, ng401, NG-৪০১), না মেলা (xyzq → ০) |
| Shop-এর ভেতরের search box | "punjabi" → ৩টা ✅ |
| Mobile menu-র search (৩৯০px) | panjabi, শাড়ি, bangle → shop.html#q=… সঠিক ফল ✅ |
| আগে কী ভাঙা ছিল | header search sessionStorage দিয়ে q পাঠাত → file:// / কিছু browser-এ হারিয়ে যেত, Shop-এ সব পণ্য দেখাত; Banglish/English মিলত না ❌ |
| Regression | flow test, English check (বাংলা বাকি ০), JS error ০ ✅ |
| User review | নকশিঘর + search fix — "perfect" ✅ (2026-12-03) |

### 2026-12-03 — নকশিঘর (বৈশাখী F-commerce, ২৭ page + Admin)

| Test | Result |
|---|---|
| Flow (`/tmp/ng_flow.py`) | ২৭ page-এ JS error ০ · home-এর সারি থেকে কার্টে যোগ · "বার্তা পাঠান"-এ নাম + কোড · কোড "NG-401" দিয়ে খোঁজা → ১টা · `#cat-life` → ২টা · সাদা পাঞ্জাবি XL · চুড়ি (স্টক ০) বোতাম বন্ধ · বৈশাখ countdown চলে · কাপল কম্বো · NOKSHI10 −১০% · অগ্রিম + COD অর্ডার · admin-এ status বদল → track বদলায় · ঝুঁকিপূর্ণ গ্রাহক chip · চুড়ি ＋ মাল ১০ → website-এ কেনা যায় · যোগাযোগ form ✅ (প্রথমে Shop-এ "১১টা পণ্য" — দামের slider max ৭,০০০ < জামদানি ৭,২০০ → ৮,০০০) |
| English (`/tmp/ng_en.py`, cart ৳৩,০০০+ সহ) | বাংলা বাকি ০ ✅ (প্রথমে free-delivery বার্তা আর ৪টা ছবির alt বাকি — রঙিলাতেও একই বার্তা ঠিক করা) |
| Responsive (৩২০–১৪৪০, বাংলা + EN, ২৬ page) | ০ issue ✅ (mobile-এ Messenger badge EN বোতামের ওপরে পড়ছিল → ≤৪৮০px-এ লুকানো) |
| Lighthouse (mobile) | Performance 84 · Accessibility 100 · Best Practices 100 · SEO 100 ✅ |
| Contrast (সব theme) | ০ problem ✅ (প্রথমে মেরুন/সোনালি theme-এ "ক্রেতাদের কথা" ৪.৪৪ → readable তুলনা cream-এর সাথে) |
| ছবি | user-এর ২৪টা ছবি WebP-এ (মোট ~১.৪MB); সাদা frame কেটে ফেলা; desktop + mobile screenshot-এ hero, tile, banner, Follow Us grid ঠিক ✅ |

### 2026-12-03 — রঙিলা (F-commerce পোশাকের দোকান, ২৭ page + Admin)

| Test | Result |
|---|---|
| Flow (`/tmp/rg_flow.py`) | ২৭ page-এ JS error ০ · কোড "RG-201" দিয়ে খোঁজা → ১টা · `#new` · XL সাইজ cart-এ · Messenger/WhatsApp link-এ নাম+কোড · চুড়ি (স্টক ০) বোতাম বন্ধ · countdown চলে · কম্বো cart-এ · RONG10 −১০% · অগ্রিম: "৳১৩০ এখন · বাকি হাতে" · RG-DEMO-তে courier + CN · admin-এ status বদল → track বদলায় ✅ |
| Admin F-commerce (`/tmp/rg_adm.py`) | manual অর্ডার (XL ×২) → স্টক থেকে বাদ · ঝুঁকিপূর্ণ নম্বরে সতর্কতা · courier/CN edit → track-এ দেখায় · গ্রাহক page-এ "⚠ ঝুঁকিপূর্ণ (১)" ✅ (প্রথমে test `#cus` hash দিয়ে খুলছিল — admin-এ hash route নেই, nav click) |
| Stock live (`/tmp/rg_stk.py`) | চুড়ি ＋ মাল ১০ → website-এ আবার কেনা যায় ✅ |
| Admin regression (`adm_v3 rongila-fcommerce`) | ৮ অর্ডার, স্টক, restock, ৩২০px overflow ০, errors ০ ✅ |
| English (`/tmp/rg_en.py`) | বাংলা বাকি ০ ✅ (প্রথমে ১৭টা dynamic লেখা — track ধাপ, toast, "৳X থেকে", "এখন · হাতে" rx-এর ক্রম) |
| Responsive (৩২০–১৪৪০, বাংলা + EN) | ০ issue ✅ (প্রথমে size.html-এর টেবিল ৩২০–৩৯০-এ ৩৯৫px → mobile-এ padding/font ছোট) · mobile topbar ৩ লাইন → শুধু কল নম্বর |
| Lighthouse (mobile) | Performance 85 · Accessibility 100 · Best Practices 100 · SEO 100 ✅ (প্রথমে ৯০: icon link-এ নাম নেই, heading লাফ) |
| ছবি v2 (full-size) | ১২টা product ছবি ১০০০px WebP · shop grid আর product gallery-র ৪টা zoom view screenshot-এ ঠিক ✅ · `img/new.webp` ছিল না → যোগ |
| Contrast (সব theme) | ০ problem ✅ (প্রথমে অফার banner-এর কমলা বোতাম ৩.৩ → সাদা বোতাম, teal লেখা) |
| User review | "perfect" ✅ (2026-12-03) |

### 2026-12-03 — Stock v4 (Kaaru, Mrinmoy, AUREN, মধুবন admin + ৩টা shop website)

| Test | Result |
|---|---|
| AUREN e2e (`/tmp/stk_e2e.py`) | Luna দাম ৳৯,৫০০ → shop-এ নতুন দাম · Mini Satchel লুকানো → shop থেকে সরে গেল, product page-এ "বিক্রি বন্ধ" · Derby ৪২ +৫ (খরচে যোগ) → card-এ "+ Cart" ফিরে এল, product page-এ ৪২ বাছাই, বাকি সাইজ বন্ধ · Chelsea ৪৪ গুনে ০ → ৪৪ বোতাম বন্ধ · Briefcase ১৬″ ×২ বানানো → কাঁচামাল লাগবে/আছে দেখাল · Loafer ৪০→৪৩ সাইজ বদল · বাকির বেশি নষ্ট দিলে error · নতুন পণ্য "Monk strap জুতা" → Shop-এ "নতুন" card, cart, checkout → admin-এ বিক্রি ১ · অর্ডারে সাইজ যায় · কেনার তালিকা ৫ সারি · errors ০ ✅ |
| Mrinmoy e2e | প্লেট সেট গুনে ৫ → website-এ "৬টা" বন্ধ, "৪টা" চালু · ৪টার সেট অর্ডার → ৪ প্লেট বাদ (১ বাকি) · প্রতি অর্ডারে bubble wrap ২ মিটার বাদ · ভাঙার কারণ ৩টা, হার ১.১–১.৮% ✅ |
| Kaaru e2e | "⋯" দিলে প্রথমে "বানানো হয়েছে" · Tote ×৩ → চামড়া ২১ বর্গফুট বাদ · বেল্টের ৪ সাইজের স্টক, সব চালু ✅ |
| Admin regression (`adm_v3`, `adm_num`) | ৪টা admin-এ স্টক, restock, ৩২০px overflow ০, হিসাব ঠিক, errors ০ ✅ (প্রথমে সব পণ্যে "নতুন" tag ❌ → `isNew` ✅; নতুন card-এ ভুল পণ্য cart-এ ❌ → id ঠিক ✅) |
| Shop regression | ৩টা shop-এর flow, EN, responsive (৩২০–১৪৪০) errors ০ ✅ |
| Mobile (৩৯০px) | স্টক page, সাইজ chip, "＋ মাল / ⋯ / ✎" বোতাম, সাইজ বদলের dialog — কিছু বাইরে যায় না ✅ |
| User review | Stock v4 (Kaaru, Mrinmoy, AUREN, মধুবন admin + website-এ live স্টক) — "perfect" ✅ |

### 2026-12-03 — AUREN (চামড়ার ব্যাগ + জুতা e-commerce, ২৯ page + Admin)

| Test | Result |
|---|---|
| Shop flow (`/tmp/au_flow.py`) | filter, search, quick add, wishlist, briefcase ১৬″ দাম ৳১৬,০০০, Derby stock-out বোতাম বন্ধ, cart qty, checkout ভুল/ঠিক coupon (AUREN15 −৳৫,৬৪০), অর্ডার AU-xxxxx, track, admin status → track বদল, AU-DEMO, newsletter — errors ০ ✅ |
| Bespoke → Admin | form পাঠালে `auren-admin:bespoke`-এ BS-xxxxx, Admin-এ দেখা যায় ✅ |
| Admin (`adm_num`, `adm_v3`) | হিসাব ঠিক, স্টক ১২টা পণ্য, restock, ৩২০px overflow ০, errors ০ ✅ |
| বাংলা/English | EN mode-এ বাংলা অক্ষর ০ (প্রথমে index-এর title বাদ ❌ → ✅) |
| Responsive (৩২০–১৪৪০, বাংলা+EN) | প্রথমে card-এর ৫ তারা ৩২০px-এ বাইরে (২৮টা) ❌ → তারা বাদ → ০ ✅ |
| Lighthouse (mobile) | Performance ৯৫ · Accessibility ১০০ · Best Practices ৯৬ (ছবি এখনো আসেনি — 404) · SEO ১০০ |
| Contrast (সব theme) | custom হলুদ accent-এ hero eyebrow ৪.৪৩ ❌ → `--clay-text` তুলনা রঙ বদল → ০ ✅ |
| v2 (ছবি) | ২২টা ছবি বসানো, ১৩ জায়গায় নকল brand/ID blur · hero-র লেখা ছবির ওপর পড়া যাচ্ছিল না ❌ → গাঢ় overlay ✅ · collection label ছবির নিচে চাপা ❌ → z-index ✅ · ৩৯০px-এ logo স্ক্রিনের বাইরে ❌ → ২ কলাম header ✅ · flow/EN/responsive errors ০ · Lighthouse ৮৫/১০০/১০০/১০০ (ছবির 404 গিয়ে BP ৯৬→১০০) ✅ |
| v3 (payment logo) | footer-এ bKash, Nagad, VISA, Mastercard আসল logo + Cash on Delivery · ১৩৬৬ আর ৩৯০px-এ এক সারিতে/wrap ঠিক · responsive ০, EN ০ ✅ |
| v4 (৩ shop) | Kaaru, Mrinmoy, AUREN footer-এ payment logo · Card option দিয়ে checkout → অর্ডার "· Card" ৩/৩ ✅ · তিনটার flow, EN, responsive (৩২০–১৪৪০) errors ০ ✅ |

### 2026-12-02 — Kaaru (চামড়ার ব্যাগ e-commerce, ২৬ page + Admin)
| Gate | ফল |
|---|---|
| JS error | ২৬ page + admin — ০ ✅ (ছবি এখনো placeholder) |
| Shop flow | Filter: সব ১২, ওয়ালেট ও ছোট ৩, ≤৳৫,০০০ ৪, `#cat-work` ৩, header search ✅ · Cart toast + badge, wishlist, স্টক শেষে বোতাম বন্ধ, zoom ✅ · মাপের দাম প্রথমে ভুল (১৬ ইঞ্চি = ৳১৫,২২৫) ❌ → পণ্যপ্রতি `sa` (৳১১,৫০০) ✅ |
| Checkout → Admin → Track | ভুল ফর্মে error, ভুল coupon, KAARU10 −১০%, bKash অর্ডার KR-xxxxx, Admin-এ status বদল → ট্র্যাক বদলায়, KR-DEMO ✅ |
| Admin | গ্রাহক, তারিখ filter, নোট, রসিদ, স্টক (১২ পণ্য, "মাল এসেছে"), হিসাব ২০২৫ margin ২০% ✅ |
| বাংলা/English | ২৬ page + toast/drawer/checkout/track-এ বাকি বাংলা ০ ✅ (`(.+) \((.+)\)` regex যোগ) |
| Responsive | ২ ভাষা × ৯ width × ২৭ page — প্রথমে watermark ৩২০px-এ বাইরে ❌ → ০ ✅ |
| Contrast | সব ThemeKit রঙে ০ ✅ |
| v2 (ছবি + font) | User-এর ১০টা product + ৮টা lifestyle ছবি (contact sheet থেকে কাটা, নম্বর মোছা, emblem/খোদাই blur) · Noto Sans Bengali + Cormorant Garamond + Plus Jakarta Sans · EN-এ ছবির alt-ও অনুবাদ (প্রথমে ৮টা বাংলা alt ❌ → ০ ✅) · Lighthouse index/product/checkout/index-EN ৯৫/১০০/১০০/১০০, shop ৯৪/১০০/৯৬/১০০ (duffel/hobo ছবি নেই বলে console 404) · responsive ০ ✅ |
| User review | Kaaru (চামড়ার ব্যাগ e-commerce + নতুন font + ছবি) — "perfect" ✅ |

### 2026-12-02 — Admin panel v3 (১৬টা demo)
| Gate | ফল |
|---|---|
| Audit | আগে ৫টায় admin (BiteBari, Toastiwala, Sarathi, Prosar, Mrinmoy), ১১টায় ছিল না → এখন ১৬/১৬ ✅ |
| Site → Admin (১১ নতুন) | প্রতিটা form পূরণ → submit → record + Admin-এ "আপনার" badge + গ্রাহক page — ১১/১১ (BrightNest, Haventa, TripNest-এ ২টা করে form) ✅ · প্রথমে Arogya-তে modal না খুলে submit-এ error (test-এর ভুল), Masterclass-এ "বেছে নিন" জমা হচ্ছিল ❌, Rydora-য় "your car" ❌ → ঠিক ✅ |
| নতুন feature | গ্রাহক (ফিরে আসা ২০–৫০%, VIP), তারিখ filter (আজ/৭ দিন/এই মাস), নোট সেভ + 📝, রসিদ বোতাম, স্টক (Mrinmoy ১২ পণ্য, মধুবন ৩ প্যাকেজ) + "মাল এসেছে" + ড্যাশবোর্ড সতর্কতা ✅ |
| হিসাব | ১১টা নতুন ব্যবসা: ২০২৫ margin ১০–৩৯% (Nexora প্রথমে ০% ❌ → বেতন কমিয়ে, base বাড়িয়ে ঠিক ✅) |
| JS error | ১৬ admin × সব page — ০ ✅ |
| Responsive | ১৬ admin × সব page (৫০০ view) × ৪ width (৩২০–১৩৬৬) — ০ ✅ · ১১টা site ৩ width — ০ ✅ |
| Lighthouse (admin) | Accessibility ১০০ · BP ১০০ · Performance ৯৮ · SEO ৬০ (ইচ্ছা করে `noindex`) · প্রথমে Reelora nav (৩.৪) আর BrightNest hero ▲ contrast ❌ → ঠিক ✅ |
| Publish | ১৬টা artifact republish (১১টায় index + admin, ৫টায় admin) ✅ |
| User review | Admin panel v3 (১৬ demo) — "perfect" ✅ |

### 2026-12-02 — Mrinmoy (নতুন e-commerce shop, ২৫ page + Admin)
| Gate | ফল |
|---|---|
| JS error / ভাঙা ছবি | ২৫ page + admin — ০ ✅ |
| Shop flow | Filter: সব ১২, মগ ২, ≤৳১,০০০ ৪, `#cat-mug` link ২ (একই page-এ hash বদলালেও — প্রথমে কাজ করেনি ❌ → hashchange ✅), header search ✅ · Cart: toast + badge, ৬টার সেটের দাম, স্টক শেষ পণ্যে বোতাম বন্ধ, পরিমাণ +/− ✅ · Wishlist যোগ/সরানো ✅ |
| Checkout | খালি ফর্মে error, ঢাকার বাইরে ৳১৫০ / ৳৩,০০০+ ফ্রি, ভুল coupon বার্তা, MATI15 −১৫%, GIFT200 (min ৳২,০০০), bKash-এ অর্ডার → নম্বর MR-xxxxx, cart খালি ✅ |
| Site → Admin → Track | অর্ডার Admin-এ "আপনার"; Admin-এ status "পথে আছে" করলে ট্র্যাক page-এ সাথে সাথে বদলায় ✅ · MR-DEMO ✅ · যোগাযোগ form ও newsletter → Admin ✅ |
| Admin হিসাব | retail mode: ২০২৫ margin ১২%, ২০২৬ ১৮%, প্রবৃদ্ধি ২০%, ক্ষতি শুধু জুলাই ২০২৫ ✅ |
| বাংলা/English | ৪৪৭টা dict string + ২৫ heading block + ১১০-এর বেশি লেখা regex দিয়ে (রিভিউ সংখ্যা, "Cart-এ যোগ করুন: …", meta description, স্টক, ছাড়, ✓ coupon); toast, cart drawer, checkout, coupon, ট্র্যাক status-সহ বাকি বাংলা ০ ✅ |
| Responsive | ২ ভাষা × ৯ width × ২৬ page — ০ ✅ (cart drawer, chip-scroll, zoom করা gallery বাদ দিয়ে মাপা) |
| Lighthouse | index ৮৪/১০০/১০০/১০০ · product ৮৯/১০০/১০০/১০০ · shop ৮০/১০০/১০০/১০০ (প্রথমে h1→h3 ❌ → লুকানো h2 ✅) · checkout ৯৭/১০০/১০০/১০০ · index-EN ৮৪/১০০/১০০/১০০ ✅ · বন্ধ cart drawer-এ focusable ❌ → `inert` ✅ |
| Contrast | প্রথমে clay বোতাম ৪.৩২ ❌ → `#A85A22` (৫.০৬); ThemeKit-এর ৫টা preset-এ ৩.৭ ❌ → `U.readable(…,"#FFFFFF",4.6)` → সব রঙে ০ ✅ |
| ছবি | User-এর ২০টা Gemini ছবি → ১৮টা webp (২টা duplicate বাদ); প্রথমে ৪টা ভুল মিলানো (মগ/gift/potter/hero) → contact sheet দেখে ঠিক ✅ |
| User review | Mrinmoy — "perfect" ✅ |

### 2026-12-02 — Prosar Consulting (নতুন business website, ২৩ page + Admin)
| Gate | ফল |
|---|---|
| JS error / ভাঙা ছবি | ২৩ page — ০ ✅ |
| Click flow | Calculator: slider → chart/টেবিল বদলায়, খালি lead-এ error, lead সেভ ✅ · Booking: তারিখ ছাড়া submit-এ error, তারিখ → খালি slot ২/৫, সময় + online → সারাংশ, confirm, `.ics` download (সঠিক সময়) ✅ · Careers আবেদন ✅ · Insights filter + popup ✅ · Newsletter (ভুল ইমেইলে বার্তা) ✅ · Case filter ✅ |
| Site → Admin | বুকিং → Admin feed-এ "আপনার", বুকিং টেবিলে তারিখ/সময়/অফিস ✅; ৪টা section (বুকিং, calculator lead, আবেদন, subscriber) ✅ |
| Admin হিসাব | ২০২৫ margin ১৩%, ২০২৬ ২১%, প্রবৃদ্ধি ৭%; প্রথম চেষ্টায় ৩–৪% আর ৬টা ক্ষতির মাস ❌ → ঠিক ✅ |
| বাংলা/English | ২৩ page `?lang=en`-এ বাকি বাংলা ০ ✅ · ৪৭টা heading block · তারিখ/সময়/কোটি-লাখ regex ✅ · "বুক হয়ে গেছে" aria প্রথমে বাংলা থেকে গিয়েছিল ❌ → ঠিক ✅ |
| Responsive | ২ ভাষা × ৯ width × ২৪ page — প্রথমে case page (inline ২ column) আর admin feed (৩২০px) overflow ❌ → ০ ✅ |
| Lighthouse | index, contact, calculator, case, index-EN, careers-EN: Accessibility ১০০ · BP ১০০ · SEO ১০০ · Performance ৯১–৯৬ ✅ |
| Contrast | প্রথমে demo ribbon-এর "AI" ৩.০৬ (`.pill` class সংঘর্ষ) ❌ → সব page ০ ✅ |
| ছবি | ১২টা ছবিতে brand logo blur, crop দিয়ে আগে-পরে যাচাই ✅ |
| User review | Prosar Consulting — "perfect" ✅ |

### 2026-12-01 — Admin panel v2 (BiteBari, Toastiwala, Sarathi)
| Gate | ফল |
|---|---|
| JS error | ৩ demo × ৫ page (ড্যাশবোর্ড, পেমেন্ট, খরচ, লাভ-ক্ষতি, মাসিক/বাৎসরিক) — ০ ✅ |
| সংখ্যা বাস্তবসম্মত | BiteBari margin ১৯–২২%, রমজানের মাসে ক্ষতি/প্রায় শূন্য; Toastiwala ২২–২৬%; Sarathi প্রথমে ১২ মাসই ক্ষতি ❌ → retainer/প্রজেক্ট/বেতন ঠিক করে ৯% → ১৯%, বছরে ২টা ক্ষতির মাস ✅ |
| Click flow | Website অর্ডার → বকেয়া +৳২,০০০ → "ডেলিভারি হয়েছে" → আয় +৳২,০০০ ✅ · পেমেন্ট যোগ (বকেয়া) → "পেমেন্ট পেয়েছি" ✅ · খরচ যোগ ✅ · খালি form-এ error ✅ · লক্ষ্য বদল ✅ · CSV download ✅ · মাসের সারি → সেই মাসের P&L ✅ · Reset ✅ |
| Responsive | ৯ width × ৩ demo × ৭ view — overflow ০ ✅ (টেবিল নিজের ভেতরে scroll) |
| Lighthouse | Accessibility ১০০ · BP ১০০ (SEO ৬০ ইচ্ছাকৃত — `noindex`) ✅ |
| Contrast | প্রথমে হলুদ/ধূসর chip ৪.১৬ ও ৩.৭১ ❌ → ০ ✅ |
| চোখে দেখা | ১২৮০ + ৩৯০ screenshot: sidebar রঙ লম্বা page-এ থেমে যাচ্ছিল, খালি toast কালো ফোঁটা দেখাচ্ছিল → ঠিক ✅ |
| পুরনো test | Site → admin E2E ✅ · Sarathi EN coverage ✅ |
| User review | Admin panel v2 + বাংলা/English toggle — "perfect for now" ✅ |

### 2026-12-01 — বাংলা/English toggle (Sarathi, ১৭ page) + Owner panel demo (৩টা demo)
| Gate | ফল |
|---|---|
| অনুবাদ coverage | ১৭ page `?lang=en`-এ বাকি বাংলা লেখা ০ (শুধু ৳ চিহ্ন রাখা) ✅ — ৪৮৭টা লেখা + ৩টা regex নিয়ম + ১৬টা heading block |
| Dynamic লেখা | Health check: "1/6 answered…", verdict, score "67%", সাজেশন ✅ · Pricing মাসিক/বাৎসরিক "/month" "/year" ✅ · Contact popup ✅ |
| ভাষা মনে রাখা | EN বেছে অন্য page-এ গেলে EN থাকে, `<html lang="en">` ✅ · আবার বাং চাপলে মূল বাংলা ফেরত ✅ |
| Responsive (EN) | ১৭ page × ৯ width — প্রথমে health-check-এ 432px overflow (ইংরেজি লম্বা button, `nowrap`) → EN-এ `.btn` wrap → ০ ✅ |
| Lighthouse | বাংলা: index/contact/health-check A11y ১০০ · BP ১০০ · SEO ১০০ · EN: index/pricing একই ১০০ ✅ |
| Contrast | দুই ভাষাতেই ০ সমস্যা (1366 + 390) ✅ |
| Owner panel | Site থেকে order/booking/lead/health check → admin-এ "আপনার" badge, live toast, status বদল, search, CSV ✅ · ৯ width overflow ০ ✅ · contrast ০ ✅ |
| Export (dist) | admin.html এখন BiteBari/Toastiwala/Sarathi-র `dist/`-এ ✅ |

### 2026-12-01 — Sarathi: ফাঁকা content ভরা (user: "perfect, কিছু content ফাঁকা")
- `[নাম]`, `[ইমেইল]`, `[ঠিকানা]`, `[অভিজ্ঞতা]`, map-এর লেখা, "Client logo ১–৫" → demo নাম/তথ্য। দুই জায়গায় (`demos/` + `dist/`) grep — ফাঁকা bracket ০ ✅
- Responsive ১৭ page × ৯ width ✅ · Lighthouse index/team/contact: Accessibility ১০০, BP ১০০, SEO ১০০ ✅ · Contrast ✅ · team/logo/contact screenshot চোখে দেখা ✅
- User review: business website — "perfect" ✅

### 2026-12-01 — Sarathi business website (১৭ page)
| Gate | ফল |
|---|---|
| লিংক চেক | ✅ ১৭ page-এর সব `.html` লিংক আছে; footer-এর ১৬টা আলাদা লিংক = ১৬টা page |
| G1 Responsive | ✅ ১৭ page × ৯ width = ১৫৩ বার, overflow ০ |
| G2 Contrast | ✅ ১১ রকম page × ১৮ check — ০ সমস্যা |
| G3 Lighthouse | প্রথমে contact/services/health-check/case-studies/pricing-এ Accessibility ৯৮ (heading order) → h2 যোগ করে **সব page ১০০**; Performance ৯৩–৯৯, Best Practices ১০০, SEO ১০০ |
| G4 Click (desktop + 390px) | ✅ সেবা dropdown → service page, active চিহ্ন; "এই সেবা নিয়ে কথা বলুন" → contact-এ সেবা বাছা; health check ৬৭% → সাজেশনে service page লিংক → contact-এ score বসে; বাৎসরিক → ৳৩,৫০,০০০; প্যাকেজ বাটন → contact-এ প্যাকেজ; form → popup; IT filter → ১টা case; **রঙ বদলালে অন্য page-এও থাকে**; মোবাইল menu ৮ লিংক; JS error ০ |
| G5 Export-proof | ✅ `dist/` ১৭ page খালি folder-এ, খালি placeholder ০; page প্রতি ৫১–৬৩৬KB |
| G6 চোখে দেখা | ✅ service page desktop + মোবাইল menu |

### 2026-12-01 — Sarathi Advisory (নতুন demo, placeholder ছবি)
| Gate | ফল |
|---|---|
| G1 Responsive (৯ width) | ✅ overflow ০ |
| G2 Contrast (৯ রঙ × ২ width) | ✅ ১৮/১৮ প্রথম চেষ্টাতেই |
| G3 Lighthouse (mobile) | Performance 98 · Accessibility 100 · Best Practices 96 (sandbox font block) · SEO 100 |
| G4 Click test (390px) | ✅ Health check (৪ হ্যাঁ ২ না) → ৬৭%, "ভালো অবস্থা", ২টা সাজেশন, booking form-এ score বসে; Retail filter → ১টা case; বাৎসরিক → Growth ৳৩,৫০,০০০/বছর; ফাঁকা form → error; নাম+নম্বর → "ধন্যবাদ, করিম!"; hamburger; JS error ০ |
| G5 Export-proof | ✅ ছবি আসার পরে: `dist/` খালি folder-এ খালি placeholder ০ |
| G6 চোখে দেখা | ✅ desktop sheet (ছবিসহ আবার); brand logo blur crop করে চেক — প্রথমবার ভুল জায়গায় পড়েছিল, ঠিক করা হয়েছে |

### 2026-11-30 — Toastiwala Sandwich (নতুন demo)
| Gate | ফল |
|---|---|
| G1 Responsive (৯ width) | ✅ overflow ০ |
| G2 Contrast (৯ রঙ × ২ width) | প্রথমে ❌ ৫৫+ সমস্যা — dark-এর উপর হলুদ লেখা custom গাঢ় রঙে অদৃশ্য, হালকা accent-এর eyebrow, "লাল" preset-এ সাদা লেখা ৪.৪৪, লুকানো label → `--sun-text`/`--leaf-text` + preset ঠিক করার পরে ✅ ১৮/১৮ |
| G3 Lighthouse (mobile) | Performance 99 · Accessibility 100 (আগে 98 — footer h4 → h3) · Best Practices 96 (sandbox-এ font block) · SEO 100 |
| G4 Click test (390px) | ✅ শুরু ৳২২০; ব্রিওশ + বিফ + চিজ + ফ্রাই + লার্জ × ২ = ৳১,০০০ (ঠিক হিসাব), WhatsApp message-এ "ডেলিভারি ফ্রি"; মেনু "অর্ডার" → message; countdown চলে; subscribe ফাঁকা → error, নম্বর → popup; hamburger; JS error ০ |
| G5 Export-proof (`dist/`, খালি folder) | ✅ খালি placeholder ০ |
| G6 চোখে দেখা | ✅ desktop + mobile; rider ছবির brand লেখা blur চেক |

- **User review:** Toastiwala — "perfect" ✅

### 2026-11-30 — BiteBari: রঙ লাল + হলুদ (user-এর অনুরোধ)
- Contrast ১৮/১৮ ✅ (আসল + ৫ preset + ৩ custom × ২ width) · Lighthouse: Performance 94 · Accessibility 100 · Best Practices 100 · SEO 100 · Responsive ৯ width ✅ · `dist/` খালি placeholder ০ ✅ · screenshot চোখে দেখা ✅
- **User review:** BiteBari — "perfect" ✅

### 2026-11-30 — BiteBari: শেষ ২টা ছবি
- `dist/` খালি folder-এ: খালি placeholder **০** ✅ (আগে ২)। Combo + "আমাদের কথা" section screenshot চোখে দেখা ✅। Combo ছবির গ্লাসের brand লেখা blur করা ✅।

### 2026-11-30 — BiteBari: মেনুর "ডাবল চিজ বার্গার" ছবি artifact-এ আসছিল না (user report)
- **কারণ:** hero ছবি (`img/hero.webp`) HTML-এ সরাসরি লেখা ছিল, তাই `standalone.py` সেটা শুধু hero-তে বসিয়েছিল। মেনু card-এ একই ছবি JS template (`img/${f}.webp`) দিয়ে আসে — সেটা map-এ ছিল না।
- **আগের test কেন ধরেনি:** ছবি না পেলে `onerror` img-টাই মুছে দেয়, তাই "load হওয়া ছবি ১৫/১৫" দেখাচ্ছিল — খালি placeholder গোনা হচ্ছিল না।
- **Fix:** page-এ `img/${` template থাকলে সব ছবি map-এ। নতুন test: **খালি placeholder গোনা** (দেখা যাচ্ছে এমন `.ph`, যার ভেতরে img নেই)।
- **ফল (১২টা demo, dist, খালি folder):** খালি placeholder — bitebari ২ (`combo`, `dine` — ছবি এখনো আসেনি), brightnest ১ (`move`), haventa ১ (`news-house`), বাকি ৯টা ০ ✅। সবগুলো আগে থেকে জানা বাকি ছবি।

### 2026-11-30 — BiteBari Restaurant (নতুন demo)
| Gate | ফল |
|---|---|
| G1 Responsive (৯ width) | ✅ overflow ০ |
| G2 Contrast (৯ রঙ × ২ width) | প্রথমে ❌ step-এর decorative সংখ্যা (১.২:১) → ঠিক করার পরে ✅ ১৮/১৮ |
| G3 Lighthouse (mobile) | Performance 89 · Accessibility 100 · Best Practices 100 · SEO 100 |
| G4 Click test (390px) | ✅ ক্যাটাগরি filter (পিজ্জা → ১টা), সব → ৯টা; cart badge ৩, মোট ৳১,২৭০, ডেলিভারি "ফ্রি"; ফাঁকা নাম → error; COD confirm → "ধন্যবাদ, রহিম!" + cart খালি; hamburger menu খোলে/বন্ধ হয়; রিজার্ভেশন popup; JS error ০ |
| G5 Export-proof (`dist/`, খালি folder) | ✅ ছবি ১৫/১৫, brand নাম title-এ বদলায়, ribbon ১টা, cart-এর ছবিও আসে |
| G6 চোখে দেখা | ✅ 1366 + 390 screenshot; CTA button-এর লেখা অদৃশ্য আর লুকানো toast দেখা যাচ্ছিল → ঠিক |

### 2026-11-30 — WORKFLOW.md (v2.9)
- WORKFLOW.md-এর ৫টা Mermaid diagram `mmdc` দিয়ে render test: প্রথমে master diagram **fail** (label-এ `[ ]` আর `[hidden]`) → `#91;` `#93;` দিয়ে ঠিক করার পরে ৫/৫ ✅। README আর LEARNINGS-এর diagram-ও ঠিক হয়েছে এবং তিনটা হুবহু এক।
- `docs/workflow.png` render করে চোখে দেখা হয়েছে ✅
- **User review:** WORKFLOW.md + diagram — "perfect" ✅

### 2026-11-30 — Export fix-এর পরে (v2.7)

**১. Responsive: ✅ ১১/১১ pass।** ৯টা width-এই কোনো horizontal overflow নেই।

**২. Contrast: ✅ ১১/১১ pass।** প্রতিটা demo-তে ১৮টা check (২টা width × ৯টা রঙ: আসল + ৫ preset + ৩টা কঠিন custom), মোট ১৯৮টা check-এ ০টা সমস্যা।

| Demo | Checks | সমস্যা |
|---|---|---|
| arogya-clinic | 18 | 0 |
| brightnest-cleaning | 18 | 0 |
| claude-masterclass | 18 | 0 |
| fixflow-plumbing | 18 | 0 |
| haventa-real-estate | 18 | 0 |
| labonno-beauty | 18 | 0 |
| modhubon-fcommerce | 18 | 0 |
| nexora-agency | 18 | 0 |
| reelora-streaming | 18 | 0 |
| rydora-car-rental | 18 | 0 |
| tripnest-travel | 18 | 0 |

**৩. Export-proof standalone: ✅ ১১/১১ pass।** আলাদা খালি folder থেকে `file://` দিয়ে খোলা হয়েছে:

| Demo | ছবি load | Brand নাম (title-এ) | Size |
|---|---|---|---|
| arogya-clinic | 7/7 | ✅ | 427KB |
| brightnest-cleaning | 7/7 | ✅ | 414KB |
| claude-masterclass | ছবি নেই | header ✅ | 51KB |
| fixflow-plumbing | ছবি নেই | ✅ | 56KB |
| haventa-real-estate | 8/8 | ✅ | 1.1MB |
| labonno-beauty | 9/9 | ✅ | 897KB |
| modhubon-fcommerce | 8/8 | ✅ | 554KB |
| nexora-agency | 4/4 | ✅ | 295KB |
| reelora-streaming | 12/12 | ✅ | 861KB |
| rydora-car-rental | 8/8 | ✅ | 347KB |
| tripnest-travel | 8/8 | ✅ | 1.1MB |

- Logo upload (UI দিয়ে) মধুবন-এ test করা হয়েছে: header-এর দুই জায়গাতেই logo বসেছে ✅
- **User test:** export করা file Windows browser-এ খুলে দেখেছেন, ছবি + নাম + logo সব ঠিক, "perfect" ✅
- `brightnest/img/move.webp` আর `haventa/img/news-house.webp` repo-তে নেই। ওখানে আগে থেকেই placeholder দেখায় (ছবি দিলে বসবে)।

**৪. Lighthouse (mobile), source বনাম standalone:**

| Demo | Version | Performance | Accessibility | Best Practices | SEO |
|---|---|---|---|---|---|
| modhubon | `demos/` (ছবি আলাদা) | 98 | 100 | 100 | 100 |
| modhubon | `dist/` (ছবি ভেতরে) | 75 | 100 | 100 | 100 |
| tripnest | `demos/` (ছবি আলাদা) | 95 | 100 | 100 | 100 |
| tripnest | `dist/` (ছবি ভেতরে) | 59 | 100 | 100 | 100 |

### 2026-11-30 — Branding kit (v2.4)
- ১১টা demo-তে ribbon + brand preview sandbox test: ✅ ১১/১১।
- Lighthouse samples (modhubon, arogya, labonno, reelora): Accessibility 100, SEO 100। Reelora Performance 79–92 (বড় poster ছবি)।
- OG share ছবি আর gallery thumbnail চোখে দেখে check করা হয়েছে ✅

---

## Test থেকে শেখা

1. **Export করলে শুধু একটা `.html` যায়।** ছবি আলাদা folder-এ থাকলে দেখায় না। তাই artifact-এ সবসময় `dist/` version publish হবে।
2. **Standalone-এর দাম আছে: Performance কমে যায় (98 → 75, 95 → 59)।** সব ছবি HTML-এর ভেতরে থাকায় page প্রথমেই বড় file পড়ে, আর `loading="lazy"`-এর সুবিধা থাকে না। তাই:
   - Demo দেখানো / export / download → `dist/`
   - Client-এর আসল website (hosting-এ) → `demos/`-এর source, ছবি আলাদা file হিসেবে
3. **Test সবসময় আলাদা খালি folder-এ করতে হবে।** Repo folder থেকে খুললে `img/` পাশেই থাকে, তাই ভুল করে pass দেখায়। এভাবেই এবারের bug আগে ধরা পড়েনি।
4. **Config file আসলেই ঠিক আছে কিনা দেখতে হবে।** Repo আবার clone করার পরে `brand.names` হারিয়ে গিয়েছিল। এখন test-এ title বদলায় কিনা দেখা হয়, শুধু header নয়।
5. **JS দিয়ে বানানো ছবির path** (যেমন `img/poster-${id}.webp`) সাধারণ খোঁজে ধরা পড়ে না। Standalone-এ এর জন্য আলাদা map লাগে। Reelora আর Haventa-তে এটা দরকার হয়েছে।
6. **Sandbox-এ Google Fonts block থাকে।** তাই Best Practices কখনো কখনো ৯৬ দেখায় আর screenshot-এ ভুল font আসে। এজন্য screenshot-এ `tools/fontshim.py` ব্যবহার করা হয়।
7. **Contrast শুধু আসল রঙে দেখলে হবে না।** Visitor রঙ বদলাতে পারে, তাই ৫টা preset আর ৩টা কঠিন custom রঙেও (হলুদ, teal, হালকা নীল) check করা হয়।
8. **Diagram-ও test করতে হয়।** Master diagram আগে থেকেই GitHub-এ ভাঙা ছিল (label-এ `[ ]`), কেউ টের পায়নি। এখন প্রতিবার `mmdc` দিয়ে render test হবে।
9. **Parent selector খুব চওড়া হলে অন্য element-এর রঙ ভাঙে।** `.cta a{color:inherit}` dark button-এর লেখা মুছে দিয়েছিল — contrast tool এটা ধরেনি, screenshot ধরেছে। তাই G6 (চোখে দেখা) বাদ দেওয়া যাবে না।
10. **"কতগুলো ছবি load হলো" গুনলে হবে না, "কতগুলো জায়গা খালি" গুনতে হবে।** `onerror="this.remove()"` ভাঙা ছবি সরিয়ে দেয়, তাই ভাঙা ছবি গোনায় আসে না।
11. **Multi-page site-এ প্রতিটা page আলাদা test।** একই header/footer হলেও content আলাদা — heading order-এর ভুল ৫টা page-এ ছিল, index-এ ছিল না।
12. **অনুবাদ টুকরো টুকরো হলে শব্দের ক্রম ভুল হয়।** `ফ্রি <em>Consultation বুক করুন</em>` → "Free Book a consultation"। Heading-গুলোর ইংরেজি পুরোটা একসাথে পড়ে দেখতে হয় — এজন্য heading block (পুরো innerHTML → English HTML)।
13. **দুই ভাষার site-এ responsive test দুই ভাষাতেই।** ইংরেজি লেখা লম্বা; বাংলায় যা ঠিক ছিল, ইংরেজিতে `white-space:nowrap` button page ভেঙেছে।
14. **৳ (U+09F3) বাংলা Unicode block-এ পড়ে** — "বাংলা বাকি আছে কি" test-এ এটা বাদ দিতে হয়।
15. **Demo-র সংখ্যাও test করতে হয়।** Code ঠিক থাকলেও model-এর সংখ্যা অবাস্তব হতে পারে (Sarathi-র প্রতি মাসে ক্ষতি)। ২৪ মাসের টেবিল print করে margin আর ক্ষতির মাস গুনে দেখা।
16. **"আজ"-এর উপর নির্ভর করা page মাসের ১ তারিখে আলাদা দেখায়।** তারিখ বদলে (মাসের শুরু/মাঝ) দেখতে হয় — খালি বা অদ্ভুত (−৫০০০% margin) সংখ্যা ধরা পড়ে।
