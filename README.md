# BanglaAI Marketplace — Demo Websites

Business promotion আর client showcase-এর জন্য demo landing page-এর সংগ্রহ। প্রতিটা demo একটা single-file `index.html` — কোনো build লাগে না, সরাসরি browser-এ খোলা যায় বা যেকোনো static hosting-এ (GitHub Pages, Netlify) চলে।

> ⚠️ এগুলো **demo only**। Form-এর data কোথাও জমা হয় না — submit করলে শুধু ধন্যবাদ popup দেখায়। Client পছন্দ করলে real-use version আলাদা করে বানানো হবে।

> 🌐 **Live:** প্রতিটা demo নিজের নামে আলাদা path-এ live — `https://demos.banglaai.io/<নাম>/` (যেমন `https://demos.banglaai.io/nexora-agency/`)। Root (`https://demos.banglaai.io/`) হলো সব demo-র portfolio gallery। Cloudflare Pages auto-deploy হয় এই repo-র `main` branch থেকে।
>
> 📁 **Structure:** প্রতিটা demo folder এখন repo-র root-এ (`nexora-agency/`, `kaaru-leather/`…), আর `index.html` হলো gallery landing। **Software project** (website না, কাজের app — যেমন মজুদ) আলাদা `software/` folder-এ: `software/mojud-inventory/` → `demos.banglaai.io/software/mojud-inventory/` (পুরনো link `_redirects` দিয়ে নতুনটায় যায়)। নিচের dev-workflow অংশগুলোতে পুরনো `demos/<নাম>/` path লেখা থাকতে পারে (history reference) — deploy হওয়া repo-তে demo-গুলো root-এ।

## Demos

| Demo | Path |
|---|---|
| Claude মাস্টারক্লাস — BanglaAI course | [`claude-masterclass/`](claude-masterclass/index.html) |
| FixFlow Plumbing — home service | [`fixflow-plumbing/`](fixflow-plumbing/index.html) |
| TripNest Travel — travel agency | [`tripnest-travel/`](tripnest-travel/index.html) |
| BrightNest Cleaning — cleaning service | [`brightnest-cleaning/`](brightnest-cleaning/index.html) |
| Nexora Agency — digital marketing agency | [`nexora-agency/`](nexora-agency/index.html) |
| Rydora Car Rental — car rental | [`rydora-car-rental/`](rydora-car-rental/index.html) |
| Reelora Streaming — movie streaming | [`reelora-streaming/`](reelora-streaming/index.html) |
| Haventa Real Estate — property / builder | [`haventa-real-estate/`](haventa-real-estate/index.html) |
| মধুবন — F-commerce single-product order page (বাংলা) | [`modhubon-fcommerce/`](modhubon-fcommerce/index.html) |
| আরোগ্য — Doctor / Clinic, অনলাইন সিরিয়াল (বাংলা) | [`arogya-clinic/`](arogya-clinic/index.html) |
| লাবণ্য — Beauty Parlor / Salon (বাংলা) | [`labonno-beauty/`](labonno-beauty/index.html) |
| BiteBari — Restaurant / Fast-food, cart + COD + reservation (বাংলা) + **Admin panel** (`admin.html`) | [`bitebari-restaurant/`](bitebari-restaurant/index.html) |
| Toastiwala — Sandwich café, sandwich builder + WhatsApp order + countdown (বাংলা) + **Admin panel** | [`toastiwala-sandwich/`](toastiwala-sandwich/index.html) |
| মজুদ — **Stock & Inventory Management Software**: ৩ গুদাম, ৪০ পণ্য, GRN, POS invoice, FEFO batch ও মেয়াদ, transfer, physical count, adjustment, ফেরত, PO + reorder পরামর্শ, supplier/customer বাকি, EAN-13 barcode, ABC/dead stock/turnover/লাভ report, role, CSV/backup, বাংলা/English · **নতুন:** supplier-দের দাম তুলনা, একসাথে দাম আপডেট + দামের ইতিহাস, কম স্টকের তালিকা WhatsApp-এ; রং: navy + blue | [`software/mojud-inventory/`](software/mojud-inventory/index.html) |
| উদ্যোগ — **Business OS (সব-এক ব্যবসা software)**: BusinessOS-ধাঁচের maroon/amber dashboard, POS billing (hold, ছাড়, change, receipt, F9), WhatsApp অর্ডার board (message paste → পণ্য বসে, কনফার্ম → প্যাক → কুরিয়ার → ডেলিভারি), digital invoice ও বাকি আদায়, খরচ ও মাসিক বিল, আসল লাভ-ক্ষতি, ক্রেতা profile ও পয়েন্ট, inventory, Starter/Pro/Business subscription ও upgrade, দিন শেষের ক্যাশ হিসাব (নোট গোনা), warranty দাবি, POS-এ পয়েন্ট দিয়ে ছাড়, WhatsApp অফার (Pro), কর্মীভিত্তিক বিক্রি, সাহায্য পাতা, বাংলা/English, dark mode; রং: emerald | [`software/udyog-business-os/`](software/udyog-business-os/index.html) |
| কর্মী HR — **HR Management Software**: SARBS-ধাঁচের navy/blue dashboard, ১২০ জন কর্মী (৮ বিভাগ), profile (তথ্য/হাজিরা/ছুটি/বেতন/কাগজ/রিভিউ), org chart, হাজিরা + মাসিক রেজিস্টার (দেরি, OT), ছুটির আবেদন-অনুমোদন-ব্যালান্স-ক্যালেন্ডার, বাংলাদেশি বেতন (মূল/বাড়ি ভাড়া/PF/আয়কর/ঋণ) + payslip + ব্যাংক CSV + উৎসব বোনাস, পারফরম্যান্স রিভিউ, নিয়োগ kanban → hire, onboarding/exit + চূড়ান্ত পাওনা, অফিসের জিনিস, চিঠি (নিয়োগপত্র, অভিজ্ঞতা/বেতন সনদ), রিপোর্ট, নোটিশ, কর্মীর self-service portal (check-in), **বাসা থেকে কাজ ট্র্যাকিং** (WFH আবেদন, GPS + selfie check-in, presence check, দিনের কাজের report, মানচিত্রে মনিটর), **খরচ ফেরত** (বেতনের সাথে), ৪ role, বাংলা/English, dark mode | [`software/kormi-hr/`](software/kormi-hr/index.html) |
| ক্লাসঘর — **রেকর্ড করা ভিডিও ক্লাসের website (৩৯ page)**: বাঁয়ে sidebar, Netflix-ধরনের সারি, ৬টা কোর্স + ১৮টা ভিডিও; প্রতিটা ভিডিওর সাথে ebook PDF + learning guideline (checklist, task, quiz), সময়সহ নোট, resume, ফ্রি/Pro lock, bKash/Nagad subscription + coupon, certificate, বাংলা/Banglish/English search, বাংলা/English + **Admin: ভিডিও upload, শেখার analytics, renewal, নোটিশ, coupon** | [`classghor-learning/`](classghor-learning/index.html) |
| নকশিঘর — **বৈশাখী F-commerce দোকান (২৭ page)**, Rang Bangladesh-এর cream layout: বাঁয়ে logo + Messenger, মাঝখানে script logo, hero + ২টা tile, ৪টা রঙিন banner, ৫টা পণ্যের সারির পাশে Follow Us Instagram grid; তাঁতের শাড়ি, পাঞ্জাবি, দেশি গয়না, নকশিকাঁথা; কোড + Messenger/WhatsApp অর্ডার, বাংলা/Banglish/English search, পহেলা বৈশাখ countdown + কম্বো, অগ্রিম + COD, courier tracking, বাংলা/English + **Admin** | [`nokshighor-fcommerce/`](nokshighor-fcommerce/index.html) |
| রঙিলা — **F-commerce পোশাকের দোকান (২৭ page)**, Rang Bangladesh-ধাঁচের reference: teal topbar + Messenger badge, কমলা search/menubar, slider + "আজকের সেরা দাম", প্রতিটা পণ্যে কোড (RG-201) + Messenger/WhatsApp অর্ডার, ঈদ অফার countdown + কম্বো + coupon, সাইজ চার্ট, ৪ উপায়ে অর্ডার, অগ্রিম ডেলিভারি চার্জ + COD, courier tracking, বাংলা/English + **Admin** (ঝুঁকিপূর্ণ গ্রাহক, manual অর্ডার, courier/CN, সাইজভিত্তিক স্টক) | [`rongila-fcommerce/`](rongila-fcommerce/index.html) |
| AUREN — **Premium চামড়ার ব্যাগ ও জুতা e-commerce (২৯ page)**, VELORA-ধাঁচের reference: কালো header-এ মাঝখানে serif logo + নিচে menu, full-bleed "চিরকালের রুচি" hero, ৪টা collection tile, "+ Cart-এ যোগ করুন" card, Story split, Bespoke CTA, Instagram feed, ৩ কলামের footer + ১৫% sign-up + payment badge · ১২টা product (briefcase ১৪″/১৬″, জুতা EU ৪০–৪৪) · `bespoke.html` form → admin · Journal + ৩টা লেখা · checkout (AUREN15, SAVE1000) · **বাংলা/English** + **Admin panel v3** (Bespoke request, স্টক, গ্রাহক) · ছবি আসার আগে placeholder | [`auren-leather/`](auren-leather/index.html) |
| Kaaru — **Luxury চামড়ার ব্যাগ e-commerce (২৬ page)**, সাদা/ivory handbag reference: বড় "KAARU" watermark hero, Shop by Category, "ট্রেন্ড পেরিয়েও টিকে থাকে", Signature, "বহন করার জন্যই বানানো" mosaic, ১২টা product (রং + মাপ, মাপ অনুযায়ী দাম), cart/wishlist/checkout (KAARU10, GIFT500), অর্ডার ট্র্যাক, যত্নের নিয়ম page — **বাংলা/English** + **Admin panel v3** (স্টক, গ্রাহক, হিসাব) | [`kaaru-leather/`](kaaru-leather/index.html) |
| Mrinmoy — **E-commerce shop (২৫ page)**, crockery reference: All Products (category chip, দাম slider, sort, search), ১২টা product page (রঙ/সেট variant, gallery zoom, stock), cart drawer, wishlist, checkout (এলাকা অনুযায়ী ডেলিভারি, coupon MATI15/GIFT200, COD/bKash/Nagad), অর্ডার ট্র্যাক — **বাংলা/English** + **Admin panel** (অর্ডার status → ট্র্যাক page, retail হিসাব) | [`mrinmoy-crockery/`](mrinmoy-crockery/index.html) |
| Prosar Consulting — **Business website (২৩ page)**, blue corporate reference: Growth Calculator, calendar booking + .ics, case study (আগে-পরে), Insights, Careers, Industries — **বাংলা/English toggle** + **Admin panel** (বুকিং, আবেদন, calculator lead, subscriber + হিসাব) | [`prosar-consulting/`](prosar-consulting/index.html) |
| Sarathi Advisory — **Business website (১৭ page)**: consulting, ৬টা সেবার আলাদা page, health check, case study, pricing, FAQ, contact, privacy/terms — **বাংলা/English toggle** + **Admin panel** | [`sarathi-consulting/`](sarathi-consulting/index.html) |

Root-এর `index.html` হলো সব demo-র একটা gallery page।

### Admin panel — সব ১৬টা demo-তে (v3)

**Stock v4 (e-commerce shop — Kaaru, Mrinmoy, AUREN, রঙিলা, নকশিঘর):** নতুন পণ্য যোগ, দাম/লুকানো, সাইজ-ভিত্তিক স্টক, কাঁচামাল + বানানো, packaging প্রতি অর্ডারে, ফেরত/ভাঙা/গুনে ঠিক/সাইজ বদল, চলাচলের হিসাব, কেনার তালিকা — আর সব website-এ live। বিস্তারিত: `LEARNINGS.md` → 0.15।
প্রতিটা demo-র পাশে `admin.html` (footer-এর "Admin panel (demo)" link, বা form জমা দেওয়ার পর ধন্যবাদ popup-এর "🔐 Admin panel-এ দেখুন")।
Website-এর form/অর্ডার → Admin-এ live ("আপনার" badge)। Page: ড্যাশবোর্ড, প্রতিটা form-এর তালিকা (status, তারিখ filter আজ/৭ দিন/এই মাস, ভেতরের নোট, রসিদ print, CSV), **গ্রাহক** (ফোন দিয়ে এক করা — কতবার, মোট কেনাকাটা, ফিরে আসা/VIP), **স্টক** (Mrinmoy, মধুবন — বিক্রি বাদ দিয়ে বাকি + কম স্টকের সতর্কতা), পেমেন্ট হিস্টরি, খরচ, লাভ-ক্ষতি, মাসিক/বাৎসরিক হিসাব।
নতুন demo-তে যোগ করতে: `admin.config.js` লিখুন (নমুনা: `tools/admin_setup/specs.py`) → `python3 tools/build_admin.py <demo>`।

## GitHub Pages-এ দেখাতে

Settings → Pages → Source: `main` branch, `/ (root)` → Save। তারপর gallery পাওয়া যাবে:
`https://nahidhashik.github.io/BanglaAI-Marketplace-Demo-Website/`

## Responsive check

```bash
pip install playwright && playwright install chromium
python3 tools/responsive_check.py   # কোনো output না এলে সব ঠিক
```

## নিয়ম ও শেখা

নতুন demo বানানোর নিয়ম, bug থেকে শেখা আর change log: [`LEARNINGS.md`](LEARNINGS.md)

প্রতিটা test-এর ফল আর test থেকে শেখা: [`TEST.md`](TEST.md)

**নতুন demo বানাতে চান (মানুষ বা অন্য Claude user)?** পুরো process, diagram, chart আর নিয়ম এক জায়গায়: [`WORKFLOW.md`](WORKFLOW.md)

**Landing page বনাম Business website:** landing page = এক page, সব section একসাথে। Business website = অনেক page (হোম, আমাদের কথা, প্রতিটা সেবার আলাদা page, যোগাযোগ…), footer-এর প্রতিটা লিংক আলাদা page — `src/build.py` একই header/footer দিয়ে সব page বানায় (উদাহরণ: `demos/sarathi-consulting/`)।

## কাজের ধারা (Workflow)

> **স্থায়ী নিয়ম:** প্রতিটা পরিবর্তনের পরে (নতুন demo, ছবি, fix, process বদল) `LEARNINGS.md`, `README.md`, `TEST.md`, `WORKFLOW.md` আর এই workflow diagram — সবগুলো update করে একই commit-এ push করতে হবে। Diagram দুই file-এ হুবহু এক থাকবে।

```mermaid
flowchart TD
    A([User দেয়: reference screenshot<br/>অথবা demand list থেকে ধরন]) --> B

    subgraph PLAN["১. Plan"]
      B[Brand নাম বানানো — fictional<br/>আসল brand/চরিত্র নয়] --> C[নতুন রঙ ও font বাছাই<br/>আগের demo ও reference থেকে আলাদা]
      C --> D[Section তালিকা + মূল feature ঠিক করা<br/>order calc / booking / cart ...]
      D --> D2[এখনই IMAGE_PROMPTS.md লিখে<br/>User-কে Gemini prompt দেওয়া]
    end

    D2 -->|User ছবি বানাতে থাকে| R
    D2 --> E

    subgraph BUILD["২. Build"]
      E[templates/starter/index.html কপি করে শুরু<br/>palette variable বদলানো] --> F[Premium look: dark hero + glow,<br/>display heading, overlap card,<br/>light/dark section পালাক্রমে]
      F --> G[.ph placeholder, inline SVG icon,<br/>Stats unknown হলে #91; #93;, fake review নয়]
      G --> H[Demo popup: type=button + click,<br/>getElementById, CSS #91;hidden#93; rule]
      H --> I[CONFIG phone/WhatsApp,<br/>অর্ডার করতে কল করুন + নম্বর,<br/>social icon + banglaai.io credit]
      I --> I2[ThemeKit v2: themeify.py দিয়ে রঙ variable-এ,<br/>config — ৬ preset + নিজের রঙ + brand নাম,<br/>add_themekit.py — ribbon + আপনার brand সহ]
      I2 -.->|Business website হলে| I2b[src/build.py — একই header/footer-এ<br/>সব page; footer-এর প্রতিটা লিংক = আলাদা page]
      I2b -.-> I3
      I2 -->|সব demo-তে বাধ্যতামূলক| I2c[build_admin.py — Admin panel admin.html<br/>অর্ডার/lead live + গ্রাহক<br/>Shop হলে স্টক v4: পণ্য যোগ, সাইজ, কাঁচামাল, চলাচল → website-এ live<br/>F-commerce হলে — রঙিলা, নকশিঘর: ঝুঁকিপূর্ণ গ্রাহক, manual অর্ডার, courier + CN, search বাংলা/Banglish/English<br/>Video learning হলে — ক্লাসঘর: ভিডিও লাইব্রেরি, video + ebook + guideline upload → IndexedDB → website-এ live, subscription<br/>LMS: শেখার analytics, renewal + WhatsApp, নোটিশ → website banner, coupon → Plans page, certificate<br/>Software হলে — software ফোল্ডারে রাখা — মজুদ: একটা single-page app, login, role, FEFO batch, GRN, POS, transfer, count, PO, barcode, report<br/>উদ্যোগ Business OS: POS billing, WhatsApp অর্ডার board, digital invoice ও বাকি, খরচ, আসল লাভ, Starter/Pro subscription, দিন শেষের ক্যাশ, warranty, পয়েন্ট, অফার<br/>মজুদ: supplier দাম তুলনা, একসাথে দাম আপডেট, কম স্টক WhatsApp-এ<br/>রং: এক মূল রং + এক accent + শান্ত background<br/>পেমেন্ট + খরচ + লাভ-ক্ষতি + মাসিক/বাৎসরিক]
      I2c -.-> I3
      I2b -.->|E-commerce shop হলে| I2e[আগের shop-এর build.py কপি → data + home + style বদল<br/>shop · product · cart · wishlist · checkout + coupon<br/>order track · bespoke/custom form · localStorage → Admin অর্ডার + স্টক]
      I2e -.-> I2c
      I2b -.->|দুই ভাষা চাইলে| I2d[i18n kit — বাংলা/English toggle<br/>i18n_extract.py → i18n.en.json<br/>+ i18n.blocks.json heading → build]
      I2d -.-> I3
      I2 --> I3[brand_assets.py — logo.svg + favicon<br/>make_og.py — share ছবি + gallery thumbnail]
      I3 --> I4[standalone.py — ছবি base64 করে HTML-এর ভেতরে<br/>dist/ — export/download করলেও সব দেখায়<br/>JS দিয়ে ছবি বসানো shop হলে: HTML + img/ copy]
    end

    I4 --> J

    subgraph TEST["৩. Test"]
      J[responsive_check.py<br/>৯টা width — overflow 0] --> K[Sandbox iframe-এ<br/>popup/calculator click test]
      K --> K2[quality_check.py --themes<br/>Lighthouse + সব রঙে contrast 0]
      K2 --> K3[Software হলে: Playwright flow test<br/>সব role × সব page, JS error 0] --> L[Screenshot 1366 / 768 / 390<br/>+ আসল ফোনে একবার দেখা]
      L -->|সমস্যা| F
    end

    L -->|সব ঠিক| M

    subgraph SHIP["৪. Publish + Docs + Git"]
      M[Artifact publish] --> N[Gallery card + README row]
      N --> N2[LEARNINGS + README + TEST + WORKFLOW<br/>+ এই diagram update — প্রতিবার বাধ্যতামূলক]
      N2 --> P[git commit + push]
    end

    subgraph IMG["৫. ছবি বসানো"]
      R[User ছবি পাঠায়] --> S[কোন ছবি কোন file — মিলানো<br/>duplicate বাদ]
      S --> T[আসল brand নাম/লোগো থাকলে crop/blur<br/>দরকারে cutout বা collage slice]
      T --> U[PIL → WebP, 800–1200px<br/>object-position দিয়ে মুখ রক্ষা]
    end

    P --> U
    U --> J2[আবার test → republish → docs → push]
    J2 --> V{User feedback}
    V -->|পরিবর্তন চাই| F
    V -->|perfect| W([Demo শেষ ✅])
    W -.->|Client কিনতে চাইলে| X[[Real-use checklist]]
```

1. **Plan:** fictional brand, নতুন রঙ, section ও মূল feature → **সাথে সাথেই image prompt**।
2. **Build:** `templates/starter/index.html` কপি → palette বদলানো → section বানানো → ThemeKit config (৬ preset + নিজের রঙ + brand নাম) → `brand_assets.py` (logo, favicon) → `make_og.py` (share ছবি)।
3. **Test:** `responsive_check.py` → sandbox click test → `quality_check.py --themes` (Lighthouse + প্রতিটা রঙে contrast) → screenshot + আসল ফোন।
4. **Ship:** artifact → gallery/README row → **LEARNINGS + README + diagram update** → push।
5. **ছবি:** মিলানো → brand সরানো → WebP → আবার test, republish, docs, push → feedback loop।

বিস্তারিত নিয়ম, bug-এর তালিকা ও Real-use checklist: [`LEARNINGS.md`](LEARNINGS.md)

## Public showcase
Repo private, তাই GitHub Pages এখন বন্ধ। Demo দেখানো হয় artifact link দিয়ে। পরে লাগলে Netlify-তে deploy করা যাবে।

## নতুন demo শুরু করা
`templates/starter/index.html` কপি করে `demos/<নাম>/index.html` বানান — palette, CONFIG, popup, footer credit সব আগে থেকেই আছে।

## রঙ বদলানোর toggle (ThemeKit)
Demo-তে visitor নিজে রঙ বদলে দেখতে পারে (৬ preset + নিজের রঙ)। লাগানো: `demos/<নাম>/themekit.config.js` লিখে `python3 tools/add_themekit.py demos/<নাম>/index.html demos/<নাম>/themekit.config.js`। বিস্তারিত: `LEARNINGS.md` → 0.4। এখন আছে: **১৪টা demo-তেই** + starter template। পুরনো page-এর রঙ variable-এ আনতে: `python3 tools/themeify.py demos/<নাম>/index.html --vars=--x,--y --dry`।

## Branding kit
- প্রতিটা demo-র উপরে **BanglaAI demo ribbon** (WhatsApp CTA, demo-র নাম সহ)।
- **রঙ ও brand** বোতাম: রঙ বদলানো + visitor নিজের নাম ও logo দিয়ে page দেখতে পারে।
- প্রতিটা demo-র `logo.svg`, `logo-mark.svg`, favicon (`tools/brand_assets.py`) আর share ছবি `og.jpg` (`tools/make_og.py`)।
- বিস্তারিত: `LEARNINGS.md` → 0.5।
- **Export/download-এর জন্য** `dist/<demo>/index.html` ব্যবহার করুন — সব ছবি HTML-এর ভেতরেই (`python3 tools/standalone.py` দিয়ে বানানো)। বিস্তারিত: `LEARNINGS.md` → 0.6।

## Admin panel (admin.html) — অর্ডার + পুরো হিসাব

Client-কে দেখানো যায় ব্যবসা চালানোর পুরো panel। Login screen আছে; `admin.html#demo` দিয়ে সরাসরি ঢোকা যায় (`#pay`, `#exp`, `#pl`, `#rep` দিয়ে নির্দিষ্ট page)।

| Page | কী আছে |
|---|---|
| ড্যাশবোর্ড | এই মাসের আয় / খরচ / নিট লাভ (গত মাসের একই সময়ের সাথে ▲▼ তুলনা), বকেয়া পাওনা, আজকের আয়, বছরের লাভ, ১২ মাসের আয়-খরচ-লাভ chart (ক্ষতির মাস লাল), মাসিক লক্ষ্য + মাস শেষের forecast, খরচের ভাগ (donut), live feed |
| অর্ডার / রিকোয়েস্ট | Website থেকে live ("আপনার" badge, ৪ সেকেন্ডে toast), status বদল, search, filter, CSV; অর্ডার "ডেলিভারি হয়েছে" করলে আয়ে যোগ হয় |
| পেমেন্ট হিস্টরি | মাস / মাধ্যম (ক্যাশ, bKash, Nagad, কার্ড, ব্যাংক, চেক) / status (পরিশোধিত, বকেয়া, মেয়াদোত্তীর্ণ, রিফান্ড) filter, নতুন পেমেন্ট যোগ, বকেয়া → "পেমেন্ট পেয়েছি", CSV |
| খরচ | খাত অনুযায়ী (কাঁচামাল, বেতন, ভাড়া, বিল …), নতুন খরচ যোগ/মুছে ফেলা, খাতের ভাগ, CSV |
| লাভ-ক্ষতি | মাসিক বা বাৎসরিক P&L বিবরণী: আয় − রিফান্ড − সরাসরি খরচ = Gross profit − পরিচালন খরচ = নিট লাভ/ক্ষতি, আগের মাস/বছরের সাথে তুলনা, "১০০ টাকা আয়ে" ভাগ, Print / PDF |
| মাসিক / বাৎসরিক | বছরের ১২ মাসের টেবিল + chart, সবচেয়ে লাভ/ক্ষতির মাস, Quarter হিসাব, বছর বনাম বছর প্রবৃদ্ধি, বছর শেষের forecast, CSV |

হিসাবের demo data config-এর `finance` থেকে **২৪ মাসের** লেনদেন হিসেবে তৈরি হয় — মৌসুম (রমজানে বিক্রি কম → ক্ষতি, ঈদে বেশি), সপ্তাহের দিন, প্রবৃদ্ধি সহ; একই seed তাই সবসময় একই সংখ্যা। User-এর যোগ করা পেমেন্ট/খরচ localStorage-এ। কোথাও data পাঠানো হয় না।

```
python3 tools/build_admin.py <demo>      # demos/<demo>/admin.config.js → admin.html
```
Engine: `templates/admin/admin-engine.html` (v2)। দুই ধরন: `mode: "retail"` (দোকান/রেস্টুরেন্ট — দৈনিক বিক্রি) আর `mode: "invoice"` (সেবা/consulting — client retainer + প্রজেক্ট বিল)। এখন আছে: BiteBari, Toastiwala (retail), Sarathi (invoice)।

## বাংলা/English toggle (i18n kit)

Header-এ **EN / বাং** বোতাম — পুরো site ইংরেজিতে, ভাষা সব page-এ মনে থাকে (`?lang=en` দিয়েও খোলা যায়)। JS দিয়ে বানানো লেখাও (health check ফল, দাম, popup) বদলায়।

```
python3 tools/i18n_extract.py sarathi-consulting   # নতুন বাংলা লেখা → src/i18n.en.json ("" = অনুবাদ বাকি)
python3 demos/sarathi-consulting/src/build.py      # dict + kit সব page-এ বসে
# heading টুকরো (<em>) হলে পুরো heading-এর অনুবাদ: src/i18n.blocks.json (Prosar)
```
Kit: `templates/i18n/i18n.js` (dict, regex নিয়ম, heading block, বাংলা অঙ্ক → 0-9)।

## Quality check
```bash
python3 tools/responsive_check.py              # ৯টা width-এ overflow
npm i -g lighthouse                            # একবারই
python3 tools/quality_check.py demos/<নাম>      # Lighthouse + contrast (বা --all)
python3 tools/quality_check.py demos/<নাম> --themes   # ThemeKit-এর সব রঙেও contrast
```
