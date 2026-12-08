# LEARNINGS — BanglaAI Marketplace Demo Websites

এই file-টা প্রতিটা কাজের পরে update হয়: কী শিখলাম, কী নিয়ম মানতে হবে, আর কী বদলানো হলো।
নতুন demo বানানোর আগে এটা পড়ে নিতে হবে।

---

## 0. Workflow map — landing page / business website demo কীভাবে বানাই (v3.0)

> **স্থায়ী নিয়ম:** প্রতিটা পরিবর্তনের পরে (নতুন demo, ছবি, fix, process বদল) `LEARNINGS.md`, `README.md`, `TEST.md`, `WORKFLOW.md` আর এই workflow diagram — সবগুলো update করে একই commit-এ push করতে হবে। Diagram দুই file-এ হুবহু এক থাকবে।

নতুন demo শুরুর আগে এই map দেখে ধাপগুলো মিলিয়ে নিন। (GitHub-এ diagram হিসেবে দেখাবে।)
**v2:** ছবির prompt Plan-এর সাথে, Build শুরু `templates/starter/` থেকে, Test-এ Lighthouse + contrast + আসল ফোন। **v2.1:** GitHub Pages ধাপ বাদ (repo private, user-এর সিদ্ধান্ত), Ship-এ docs update বাধ্যতামূলক ধাপ। **v2.2:** Build-এ ThemeKit (রঙ বদলানোর toggle), Test-এ `--themes`। **v2.3:** ThemeKit এখন ১১টা demo-তেই; পুরনো page-এর রঙ variable-এ আনতে `tools/themeify.py`। **v2.4:** Branding kit — BanglaAI demo ribbon, "আপনার brand দিয়ে দেখুন", প্রতিটা demo-র logo + favicon, share ছবি (OG)। **v2.6:** এই project-এ promo video/Reel লাগবে না (user-এর সিদ্ধান্ত) — workflow থেকে বাদ।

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

### সংক্ষেপে ধাপগুলো
1. **Plan:** fictional brand, নতুন রঙ, section ও মূল feature → **সাথে সাথেই image prompt**।
2. **Build:** `templates/starter/index.html` কপি → palette বদলানো → section বানানো → ThemeKit config (৬ preset + নিজের রঙ + brand নাম) → `brand_assets.py` (logo, favicon) → `make_og.py` (share ছবি)।
3. **Test:** `responsive_check.py` → sandbox click test → `quality_check.py --themes` (Lighthouse + প্রতিটা রঙে contrast) → screenshot + আসল ফোন।
4. **Ship:** artifact → gallery/README row → **LEARNINGS + README + diagram update** → push।
5. **ছবি:** মিলানো → brand সরানো → WebP → আবার test, republish, docs, push → feedback loop।

### Quality target (quality_check.py)
| Check | লক্ষ্য |
|---|---|
| Lighthouse Performance (mobile) | ≥ ৮০ |
| Accessibility / SEO | ≥ ৯০ (এখনকার demo-গুলো ১০০) |
| Best Practices | ≥ ৯০ — এই sandbox-এ Google Fonts block হয় বলে "console error" আসে, আসল server-এ আসে না |
| Contrast (WCAG AA) | ০টা সমস্যা — ছোট লেখা ≥ ৪.৫, বড় লেখা ≥ ৩ |

**Contrast rule:** হালকা background-এ ছোট accent লেখার (eyebrow, দাম, tag) জন্য accent-এর গাঢ় version (`--accent-text`) ব্যবহার করুন। উজ্জ্বল coral/rose/gold রঙ button-এর background বা dark section-এ চলে, সাদা background-এ ছোট লেখায় চলে না।

### সব demo-র quality ফল (2026-11-30, quality_check.py)
| Demo | Performance | Accessibility | Best Practices* | SEO | Contrast |
|---|---|---|---|---|---|
| Claude মাস্টারক্লাস | 100 | 100 | 100 | 100 | 0 |
| FixFlow | 100 | 100 | 96 | 100 | 0 |
| TripNest | 96 | 100 | 96 | 100 | 0 |
| BrightNest | 99 | 100 | 96 | 100 | 0 |
| Nexora | 99 | 100 | 96 | 100 | 0 |
| Rydora | 99 | 100 | 96 | 100 | 0 |
| Reelora | 79–87 | 100 | 96 | 100 | 0 |
| Haventa | 99 | 100 | 96 | 100 | 0 |
| মধুবন | 99 | 100 | 96 | 100 | 0 |
| আরোগ্য | 99 | 100 | 96 | 100 | 0 |
| লাবণ্য | 97 | 100 | 96 | 100 | 0 |

\* ৯৬ শুধু এই sandbox-এ Google Fonts block হওয়ার console error-এর জন্য। Reelora-র Performance কম আর প্রতিবার একটু ওঠানামা করে, কারণ অনেক বড় poster ছবি — real use-এ `srcset` দিলে বাড়বে।

ThemeKit লাগানোর পরে (2026-11-30) আবার চালানো: সব demo Accessibility ১০০, আর `--themes` দিয়ে প্রতিটা রঙে contrast ০।

**এই check-এ ধরা পড়া ও ঠিক করা সমস্যা (আগের ৮টা):**
- Claude মাস্টারক্লাস: `.mod span` rule "মডিউল" pill-এর লেখাকে ধূসর করে দিচ্ছিল (কমলা background-এ পড়া যাচ্ছিল না) → `.mod > div span`।
- FixFlow teal `#0E9F8E→#0B7A6D`, TripNest coral `#FF6B4A→#C93E24`, Rydora red `#E11D48→#BE123C`, Haventa terracotta `#E0784E→#B4532E` + তারা `#9A5F08` — সাদা background-এ ছোট লেখা ও button-এর সাদা লেখা পড়ার মতো করা।
- Reelora "Most Popular" tag `#D3166C`; poster button-এ ভুল `role="listitem"` বাদ।
- BrightNest popular plan-এর তালিকার লেখা একটু উজ্জ্বল; Nexora process নম্বর গাঢ় lime `#5C7A00`; Rydora-র বড় "01/02/03" সাজানো সংখ্যা `aria-hidden`।
- সব demo-র footer `<h4>` → `<h3>` (heading-এর ক্রম ঠিক রাখতে); Nexora "Trusted by" h3 → h2।

**নিয়ম:** `.parent span` ধরনের selector দেওয়ার আগে দেখুন ভেতরে অন্য কোনো `span` (pill/badge) আছে কিনা — থাকলে `.parent > div span` বা class দিন।

### আসল ফোনে যা দেখতে হয়
- iPhone Safari: date picker, sticky header, `:has()` selector, bottom bar safe-area।
- Android Chrome: font load, call/WhatsApp link খোলে কিনা।
- ধীর 4G-তে প্রথম স্ক্রিন কত দ্রুত আসে।

## 0.1 Real-use checklist — client কিনলে যা যোগ করতে হবে

Demo-তে এগুলো লাগে না, কিন্তু real use-এর আগে প্রতিটা ✅ হতে হবে।

**Data ও form**
- [ ] Form-এর data আসলে কোথাও যায়: Google Sheet (Apps Script), WhatsApp, email বা database (Supabase)।
- [ ] Phone নম্বর validation (০১ দিয়ে শুরু, ১১ সংখ্যা) আর spam রোধ (honeypot field)।
- [ ] Submit-এর পরে client-কে নোটিফিকেশন (SMS/WhatsApp/email)।

**Tracking (বিশেষ করে F-commerce)**
- [ ] Facebook Pixel + Conversion API (`Lead`, `Purchase` event) — ad থেকে কোন order আসছে বোঝার জন্য।
- [ ] Google Analytics 4 / Tag Manager।
- [ ] Cookie/consent notice দরকার হলে।

**Content**
- [ ] Client-এর আসল ছবি (AI মানুষের মুখ demo-তেই — বিশেষ করে ডাক্তার/স্টাফের ছবি আসল হতে হবে)।
- [ ] আসল দাম, ঠিকানা, ফোন, সময়সূচি; সব `[ ]` placeholder পূরণ।
- [ ] আসল review থাকলে দেওয়া (client-এর অনুমতিসহ), বানানো নয়।
- [ ] Privacy policy / return policy page দরকার হলে।

**Technical**
- [ ] Domain + HTTPS (Netlify/Cloudflare Pages)।
- [ ] SEO: title, description, OG image (Facebook share preview), favicon, `sitemap.xml`।
- [ ] ছবিতে `srcset` (ফোনে ছোট ছবি), hero ছবি `preload`।
- [ ] Font self-host বা `display=swap` (ইতিমধ্যে আছে)।
- [ ] Lighthouse আবার — real server-এ সব ≥ ৯০।
- [ ] Footer credit `Designed & developed by www.banglaai.io` রাখা (চুক্তি অনুযায়ী)।

## 0.2 Starter template ও tools

| File | কাজ |
|---|---|
| `templates/starter/index.html` | নতুন demo-র শুরু। সব নিয়ম আগে থেকেই আছে: palette variable, `[hidden]` rule, `.ph` placeholder, demo popup (`type="button"`), CONFIG, call/WhatsApp FAB, mobile bar, footer credit + social icon, OG tag, favicon, reveal animation, breakpoint। Lighthouse ১০০/১০০/–/১০০। |
| `tools/responsive_check.py` | ৯টা width-এ overflow scan (output খালি = পাস)। |
| `tools/quality_check.py` | Lighthouse (mobile) + WCAG contrast। `python3 tools/quality_check.py demos/x` বা `--all`; `--themes` দিলে ThemeKit-এর প্রতিটা রঙেও। Lighthouse লাগবে: `npm i -g lighthouse`। |
| `tools/add_themekit.py` | ThemeKit বসানো/update (0.4 দেখুন)। |
| `tools/themeify.py` | পুরনো page-এর সরাসরি লেখা রঙকে variable/`color-mix`-এ আনা (0.4 দেখুন)। |
| `tools/brand_assets.py` | প্রতিটা demo-র logo.svg, favicon, header mark, brand target (0.5)। |
| `tools/make_og.py` | Share ছবি og.jpg + meta + gallery thumbnail (0.5)। |
| `tools/fontshim.py` | Sandbox-এ আসল font দিয়ে screenshot (0.5)। |

## 0.3 Public showcase — এখন বন্ধ

- Repo **private**, তাই GitHub free plan-এ Pages চালু হয় না ("Upgrade or make this repository public")।
- User-এর সিদ্ধান্ত (2026-11-30): **এখন না** — client-কে আপাতত artifact link দিয়ে দেখানো হবে।
- পরে লাগলে দুইটা free উপায়: (১) Netlify-তে deploy — repo private থাকে, user-এর Netlify connected; (২) repo public করে GitHub Pages (`.nojekyll` আগে থেকেই আছে)।
- Workflow map-এ "GitHub Pages link" ধাপটা আপাতত বাদ — Ship ধাপ artifact publish + push পর্যন্ত।

## 0.4 ThemeKit — visitor নিজে রঙ বদলে দেখতে পারে

Page-এর বাম কোণায় "রঙ বদলান" বোতাম → ৬টা preset রঙ + **নিজের রঙ** (মূল রঙ + হাইলাইট রঙ বাছলে বাকি shade নিজে হিসাব হয়)। শেষ বাছাই মনে থাকে (localStorage, sandbox-এ নিঃশব্দে বাদ)।

| File | কাজ |
|---|---|
| `templates/themekit/themekit.html` | Kit-এর master copy (CSS + বোতাম + panel + JS)। এটা বদলালে সব page-এ আবার inject করতে হবে। |
| `demos/<নাম>/themekit.config.js` | ওই page-এর preset আর `map(brand, accent, U)` — দুইটা রঙ থেকে page-এর সব CSS variable বানায়। |
| `tools/add_themekit.py` | Config + kit page-এর `</body>`-এর আগে বসায়; বারবার চালালেও একবারই থাকে (`THEMEKIT:START/END` marker)। |

**নতুন demo-তে লাগানোর ধাপ**
1. CSS-এর সব রঙ `:root` variable-এ আনা। হালকা/গাঢ় tint সরাসরি hex-এ না লিখে `color-mix(in srgb, var(--x) 20%, white)` বা `transparent` দিয়ে — তাহলে variable বদলালে tint-ও বদলায়।
2. Button-এর উপরের লেখার রঙও variable (`--on-accent`) — হালকা হাইলাইটে কালো, গাঢ়-তে সাদা (`U.textOn`)।
3. ছোট accent লেখার রঙ `U.readable(accent, bg, 4.8)` দিয়ে — যেকোনো রঙে পড়ার মতো থাকে।
4. SVG pattern (data URI) variable নিতে পারে না → `--hexpat` variable + config-এর `onApply`-এ JS দিয়ে নতুন রঙের SVG বানানো।
5. Preset বাছার সময় ছবির রঙ মাথায় রাখা — ছবি বদলায় না (মধুবনে হাইলাইট সবসময় উষ্ণ/সোনালি)।
6. `python3 tools/quality_check.py demos/<নাম> --themes` — প্রতিটা preset আর ৩টা কঠিন custom রঙে contrast ০ হতে হবে।

**এখন কোথায় আছে:** ১১টা demo + starter template — সবগুলোতে ৬ preset + নিজের রঙ, প্রতিটা preset আর ৩টা কঠিন custom রঙে contrast ০।

**পুরনো page-এ লাগানো (`tools/themeify.py`)**
```bash
python3 tools/themeify.py demos/<নাম>/index.html --vars=--brand,--accent,... [--alias=255,107,74:--coral] --dry   # আগে দেখুন
python3 tools/themeify.py demos/<নাম>/index.html --vars=...                                                        # তারপর লিখুন
```
- সরাসরি লেখা hex/rgba-কে variable-এর `color-mix()`-এ বদলায় (আসল চেহারা প্রায় হুবহু — pixel তুলনায় গড় পার্থক্য < ১.২)।
- যা মেলে না তা রিপোর্ট করে — success-green, social রঙ, illustration-এর রঙ থাকুক; brand-এর রঙ হলে হাতে variable দিন।
- `--alias` লাগে যখন রঙ আগে গাঢ় করা হয়েছিল কিন্তু পুরনো rgba glow-তে আগের মান রয়ে গেছে।
- শেষে পুরনো version-এর সাথে screenshot pixel তুলনা — বড় পার্থক্য থাকলে সেই অংশ চোখে দেখুন (Claude মাস্টারক্লাসে একটা নীল box ধূসর হয়ে গিয়েছিল → নতুন variable `--card2`)।

**Accent রঙের উপর লেখা সবসময় variable** — `--on-orange`, `--on-lime`, `--on-lemon`, `--on-honey`, `--on-mag-deep`। Config-এ `U.textOn(accent)` দিয়ে কালো/সাদা বাছাই হয়। আগে hardcoded কালো লেখা থাকায় নীল custom রঙে button-এর লেখা পড়া যাচ্ছিল না।

**Accent লেখা গাঢ় background-এ** (Nexora, Reelora, BrightNest-এর eyebrow) → `U.readable(accent, darkBg)` — kit এখন গাঢ় bg-তে রঙ হালকা করে, হালকা bg-তে গাঢ় করে।

**মোবাইলে বোতামের জায়গা:** বাম দিকে নিচের mobile bar-এর ঠিক উপরে (ডানে WhatsApp/call FAB-এর সাথে এক লাইনে) — ১১টা demo-তে screenshot দিয়ে যাচাই করা।

**শেখা:** `color-mix()`-এর computed রঙ `color(srgb r g b / a)` আকারে আসে — contrast tool আগে শুধু `rgb()` বুঝত, তাই false alarm দিচ্ছিল; এখন দুটোই বোঝে।

## 0.5 Branding kit — demo থেকে সরাসরি client আনা

| অংশ | কোথায় | কী করে |
|---|---|---|
| **BanglaAI demo ribbon** | ThemeKit v2 (`templates/themekit/themekit.html`) | প্রতিটা demo-র একদম উপরে পাতলা bar: "Demo by BanglaAI · এরকম website চান? · WhatsApp করুন · www.banglaai.io"। WhatsApp message-এ demo-র নাম আগে থেকে লেখা থাকে (config-এর `demo`) — কে কোন demo দেখে এসেছে বোঝা যায়। × চাপলে ওই session-এ বন্ধ থাকে। নম্বর: kit-এর `BAI.wa` (01400857305)। |
| **আপনার brand দিয়ে দেখুন** | ThemeKit panel | Visitor নিজের ব্যবসার নাম লেখে + logo বাছে → header/footer-এর নাম, page-এর লেখায় brand-এর নাম, tab title আর logo বদলায়। Logo canvas দিয়ে ছোট (১৯২px) করে শুধু browser-এ রাখা হয়, কোথাও যায় না। "আগের মতো" সব ফিরিয়ে দেয়। |
| **Target চিহ্ন** | প্রতিটা page | নামের element-এ `data-brand-name`, logo mark-এ `data-brand-logo`। Config-এ `brand: { names: [...] }` — page-এর লেখায় যেসব নাম বদলাবে (লম্বা নাম আগে)। `.mk` না থাকলে logo নামের আগে বসে। |
| **Logo + favicon** | `tools/brand_assets.py` | প্রতিটা fictional brand-এর SVG mark (BRANDS dict) → `logo.svg`, `logo-mark.svg`, inline SVG favicon, header/footer `.mk`। নতুন demo-তে BRANDS-এ entry দিয়ে চালান। |
| **Share ছবি (OG)** | `tools/make_og.py` | 1200×630 `og.jpg` — desktop + mobile screenshot, demo logo, "Demo website by BanglaAI", www.banglaai.io + WhatsApp। `<head>`-এ og/twitter meta (`OG:START/END` marker)। Gallery-র card thumbnail-ও এই ছবি। |
| **Font shim** | `tools/fontshim.py` | Sandbox-এ Google Fonts block — screenshot/OG-তে ভুল font আসত। npm-এর `@fontsource` থেকে font দিয়ে Playwright-এ Google Fonts request পূরণ করে। Install কমান্ড file-এর উপরে। |

**নিয়ম ও শেখা**
- OG ছবিতে font ভুল হলে সেটা ছবিতে স্থায়ী হয়ে যায় — `make_og.py` সবসময় `fontshim` দিয়ে চালান।
- Facebook-এ og:image-এর পুরো URL লাগে; এখন relative (`og.jpg`)। Hosting হলে `make_og.py`-র `OG_BASE` বসিয়ে আবার চালান (Real-use checklist-এ আছে)।
- SVG logo-র লেখায় `&` থাকলে `&amp;` — না হলে পুরো SVG ভাঙে (Haventa, Reelora, TripNest-এ হয়েছিল)।
- Brand নাম বদলানো text node-এ হয় (`textContent`), HTML হিসেবে না — visitor-এর লেখা নিরাপদ।

## 0.6 Export-proof single file (standalone)

**সমস্যা (user report):** Artifact export করে browser-এ খুললে ছবি দেখায়নি, আর custom নাম/logo কাজ করেনি।
- ছবি: export-এ শুধু একটা `.html` যায়, `img/` folder যায় না → `img/hero.webp` খুঁজে পায় না।
- নাম: re-clone-এর পর `themekit.config.js`-এ `demo` আর `brand.names` ছিল না → শুধু header-এর নাম বদলাতো, page-এর ভেতরের লেখা আর title বদলাতো না।

**সমাধান**
- `tools/standalone.py` → `dist/<demo>/index.html`: HTML-এ লেখা সব `img/...` base64 data URI হয়ে যায়; JS template-এ বানানো path (যেমন `img/poster-${id}.webp`) এর জন্য `<head>`-এ ছোট একটা map + MutationObserver।
- **Artifact-এ সবসময় `dist/` version publish হবে**, `demos/`-এর source নয়। Source-এ ছবি আলাদা থাকে (Lighthouse, edit সহজ)।
- ১১টা config-এ `demo` + `brand.names` আবার বসানো; ribbon দুবার তৈরি হবে না (আগেরটা মুছে নতুন)।
- Test: `dist` file আলাদা খালি folder-এ কপি করে `file://` দিয়ে খোলা → সব ছবি load, brand নাম + logo upload কাজ করে (১১/১১)।
- Size: ৫০KB–১.১MB per demo।
- **সাবধান:** standalone-এ Lighthouse Performance কমে (মধুবন 98→75, TripNest 95→59)। তাই `dist/` শুধু demo/export-এর জন্য; client-এর আসল hosting-এ `demos/` source। বিস্তারিত: `TEST.md`।

## 0.7 Business website (multi-page) — landing page থেকে আলাদা

**User-এর কথা:** "এটা landing page-এর মতো, কিন্তু business website হওয়া উচিত — footer-এর প্রতিটা feature একটা linkable আলাদা page।"

| | Landing page | Business website |
|---|---|---|
| Page | ১টা (`index.html`) | অনেক (Sarathi-তে ১৭টা) |
| Footer লিংক | একই page-এর section (`#services`) | আলাদা page (`service-strategy.html`) |
| বানানো | হাতে `index.html` | `demos/<নাম>/src/build.py` → সব page |
| Header | section-এ scroll | page nav + সেবার dropdown + active page চিহ্ন + breadcrumb |

**কীভাবে বানাই (`src/`)**
- `style.css` + `extra.css` (shared CSS) + `build.py` (header, footer, BASE_JS, প্রতিটা page-এর content)। একবার `python3 demos/<নাম>/src/build.py` → সব page লেখে + প্রতিটায় ThemeKit বসায়।
- প্রতিটা page **single-file** (CSS/JS inline) — কোনো shared .css file নেই, তাই artifact বা export-এ ভাঙে না।
- Page-এর মধ্যে তথ্য পাঠানো URL দিয়ে: `contact.html?svc=export` (সেবা আগে থেকে বাছা), `?plan=Growth`, `?msg=...` (health check-এর score)।
- ThemeKit config-এ `site: "নাম"` → রঙ আর "আপনার brand" সব page-এ একই থাকে (আগে page-এর path দিয়ে আলাদা মনে রাখত)।
- Tool-গুলো multi-page বুঝে: `brand_assets.py` (সব .html-এ logo/favicon), `standalone.py` (`src/build.py` থাকলে সব page → `dist/<নাম>/`), `quality_check.py demos/<নাম>/about.html` (নির্দিষ্ট page)।
- **শেখা:** inner page-এ hero-র h1-এর পরে সরাসরি card-এর h3 → Lighthouse "heading order" (৯৮)। প্রতিটা page-এ h1 → h2 → h3 রাখা (দরকারে `.sr-only` h2)।
- **শেখা:** `standalone.py` আগে "HTML-এ নাম নেই এমন সব ছবি" map-এ ঢোকাত → multi-page-এ প্রতিটা page-এ সব ছবি (৯৫৫KB করে)। এখন শুধু `img/...${` template থাকলে map; page প্রতি ৫০–৬৩০KB।

## 0.8 Admin panel (admin.html) — v2, পুরো হিসাবসহ
- User: "Owner panel খুব দুর্বল" → নাম **Admin panel**, আর যোগ হলো পেমেন্ট হিস্টরি, খরচ, লাভ-ক্ষতি, মাসিক/বাৎসরিক হিসাব।
- Engine `templates/admin/admin-engine.html` + প্রতিটা demo-র `admin.config.js` (`window.ADMIN`: sections = website-এর অর্ডার/form; `finance` = হিসাবের demo model) → `tools/build_admin.py <demo>`।
- **Demo ledger:** `finance`-এর base আয়, মাসিক প্রবৃদ্ধি, মৌসুম (১২ মাসের গুণক), সপ্তাহের দিন, পেমেন্ট মাধ্যমের ভাগ, স্থায়ী খরচ (বেতন, ভাড়া…), আয়ের %-এ খরচ (কাঁচামাল, প্যাকেজিং, রাইডার), এককালীন খরচ → ২৪ মাসের লেনদেন। Seed = prefix, তাই প্রতিবার একই সংখ্যা। `retail` (দৈনিক বিক্রি, রিফান্ড) আর `invoice` (client retainer, প্রজেক্ট বিল, বকেয়া → ৩০ দিন পরে মেয়াদোত্তীর্ণ)।
- **হিসাবের নিয়ম (cash basis):** আয় = পরিশোধিত পেমেন্ট − রিফান্ড; সরাসরি খরচ (cogs খাত) বাদ = Gross profit; পরিচালন খরচ বাদ = নিট লাভ/ক্ষতি। বকেয়া আয়ে ধরা হয় না — note-এ লেখা থাকে।
- Website-এর অর্ডার → পেমেন্ট: অর্ডার নতুন/রান্না/পথে = বকেয়া, "ডেলিভারি হয়েছে" = পরিশোধিত (আয়ে যোগ), বাতিল = নেই।
- **বাস্তবসম্মত সংখ্যা:** দোকান margin ২০–৩০%, consulting ৯–১৯%, বছরে ২–৩টা ক্ষতির মাস (রমজান/ঈদের মাস)। প্রথম চেষ্টায় Sarathi-র ১২ মাসই ক্ষতি দেখাচ্ছিল — test-এ ২৪ মাসের টেবিল print করে ধরা পড়ল।
- মাসের ১ তারিখে বেতন দিলে চলতি মাস বিশাল ক্ষতি দেখায় → বেতন ২৮ তারিখে; মাসের প্রথম ৪ দিন পেমেন্ট/খরচ/P&L আগের পুরো মাস দেখায়; চলতি মাস "সবচেয়ে কম মাস" হিসাবে গোনা হয় না; margin অর্থহীন হলে "—"।
- তুলনা সবসময় **একই সময়ের** সাথে: এই মাসের ১–১ তারিখ বনাম গত মাসের ১–১ তারিখ।
- সততা: সব সংখ্যা কাল্পনিক — sidebar-এ লেখা; আসল project-এ backend (Supabase ইত্যাদি) + আসল login লাগবে (Real-use checklist)।

## 0.9 বাংলা/English toggle (i18n kit)
- Kit `templates/i18n/i18n.js`: text node + placeholder/aria-label/alt/title + title + meta description বদলায়; `MutationObserver` দিয়ে JS-এর লেখাও; dict-এ না পেলে regex নিয়ম (সংখ্যা-সহ লেখা), তারপর বাংলা অঙ্ক → 0-9; মূল বাংলা WeakMap-এ, তাই ফেরত যাওয়া যায়।
- **Heading block:** যেখানে `<em>` দিয়ে heading টুকরো, সেখানে পুরো innerHTML → English HTML (শব্দের ক্রম ঠিক রাখতে)।
- ভাষা localStorage-এ (`sarathi-lang`), সব page-এ মনে থাকে; `?lang=en` link দিয়ে client-কে সরাসরি English পাঠানো যায়। Header-এ "EN / বাং" বোতাম (`data-i18n-skip`, নিজে অনুবাদ হয় না)।
- কাজের ধারা: `tools/i18n_extract.py <demo>` (browser-এ render করে সব বাংলা → `src/i18n.en.json`, পুরনো অনুবাদ রাখে) → `""` গুলো অনুবাদ → JS-এ তৈরি লেখা হাতে যোগ → `build.py`।
- Test: দুই ভাষায় coverage (বাকি বাংলা ০), responsive, Lighthouse, contrast, dynamic flow।

## 0.10 Prosar Consulting — দ্বিতীয় business website (light corporate design)
- Reference: সাদা + royal blue corporate consulting template। Sarathi-র (গাঢ় wine) CSS নেওয়া হয়নি — নতুন `style.css` (Plus Jakarta Sans + Hind Siliguri), শুধু tool আর kit একই: ThemeKit, i18n kit, adminSave, Admin engine, standalone।
- **নতুন feature:** Growth Calculator (slider → ৩ বছরের SVG chart + টেবিল + lead form), calendar booking (পরের ১০ কর্মদিবস, রবি–বৃহস্পতি; কিছু slot demo-তে "বুক হয়ে গেছে"; confirm-এ `.ics` file), case study-র আলাদা page (৪ ধাপ + আগে-পরে bar), Insights (filter + পড়ার popup), Careers (আবেদন popup → Admin), footer newsletter → Admin।
- **Class নামের সংঘর্ষ:** ThemeKit-এর demo ribbon `.pill` class ব্যবহার করে — site-এর `.pill b{background:var(--blue)}` ribbon-এর "AI" লেখার পেছনে নীল বসিয়ে contrast ৩.০৬ করেছিল। Site CSS-এ ribbon/ThemeKit-এর class নাম (`pill`, `wa`, `rx`, `hide-sm`) ব্যবহার করবেন না।
- **i18n:** ৪৭টা heading `<em>` দিয়ে টুকরো — সেগুলো `src/i18n.blocks.json`-এ পুরো heading হিসেবে; JS-এর তারিখ/সময়/টাকা regex নিয়মে (`বৃহস্পতিবার, ৩ ডিসেম্বর` → `Thursday, 3 December`, `৳১৭.৩ কোটি` → `৳17.3 crore`)। kit regex-এর group আবার অনুবাদ করে, তাই বার/মাসের নাম dict-এ রাখলেই চলে।
- ছবি: user-এর ১২টা Gemini ছবি — hp/Apple/Dell logo, "MacBook Pro" লেখা আর supermarket কর্মীর apron-এর লেখা blur; crop করে আগে-পরে দেখে নিশ্চিত (প্রথম চেষ্টায় ভুল জায়গায় blur হয়েছিল, ২টা logo বাদ পড়েছিল)।
- Admin `finance` (invoice mode, বড় corporate fee): প্রথম চেষ্টায় margin ৩–৪% আর অর্ধেক মাস ক্ষতি → বেতন/ভাড়া কমিয়ে, প্রজেক্ট base বাড়িয়ে ১৩% → ২১%, ক্ষতি শুধু রমজান/ঈদের মাসে।

## 0.11 Mrinmoy — প্রথম e-commerce shop (multi-page)
- Reference: cream + গাঢ় সবুজ crockery shop-এর "All Products" page (category chip + product grid)। নতুন `style.css` (Fraunces + Hind Siliguri), রঙ: সবুজ `#1F3B2D`, clay `#A85A22`, cream `#F6F1E9`।
- **২৫ page:** home, shop, ১২টা product page, cart, wishlist, checkout, track, gifts, about, contact, faq, shipping, privacy, terms + admin।
- **Shop engine (`window.MR`):** পণ্যের data একবার `build.py`-এ → HTML card আর JS দুটোতেই। Cart `mrinmoy-cart` [{id,q,c,s}], wishlist `mrinmoy-wish` (localStorage); সেটের দাম `p + round(p*0.45*index)`; ৳৩,০০০-এ ফ্রি ডেলিভারি bar; coupon MATI15 (১৫%) / GIFT200 (৳২০০, min ৳২,০০০)।
- **Checkout → Admin → Track:** অর্ডার `adminSave("orders", …)`; ট্র্যাক page Admin-এর status পড়ে timeline দেখায় (new → confirmed → packed → shipped → done; cancel আলাদা)। Client-কে দেখানোর সময় সবচেয়ে বেশি কাজের: অর্ডার দিন → Admin-এ status বদলান → ট্র্যাক page বদলে যায়।
- **শেখা:** (১) একই page-এ `shop.html#cat-x` link চাপলে page reload হয় না → `hashchange` listener লাগে। (২) `.optc span:last-child` দামের জন্য লেখা ছিল, কিন্তু payment option-এ একটাই span → লেখা ডানে সরে গিয়েছিল; `span+span` দিন। (৩) বন্ধ off-canvas drawer-এ `aria-hidden` + ভেতরে বোতাম = Lighthouse fail → `inert`। (৪) ThemeKit-এর হালকা accent-এ সাদা লেখা fail → map-এ `U.readable(accent, "#FFFFFF", 4.6)`।
- **i18n:** কেনাকাটার dynamic লেখা অনেক — product-এর নাম dict-এ রেখে regex দিয়ে জোড়া (`Cart-এ যোগ করুন: (.+)`, `(.+) · (.+)`, `(.+) ×(\S+)`, `✓ (.+)`), meta description-ও regex (`নাম — বিবরণ দাম ৳…`)। Test-এ `৳` (U+09F3) বাংলা block-এ পড়ে — বাকি-বাংলা খোঁজার regex থেকে বাদ দিন। `""` অনুবাদ dict-এ গেলে kit লেখা মুছে দেয় → build-এ খালি value বাদ।
- **dist:** JS দিয়ে বানানো `img/${…}` path base64 হয় না আর প্রতিটা page-এ সব ছবি ঢুকে ৩ MB হয় (মোট ৯৬ MB) → এই shop-এর dist = HTML + `img/` copy (৫.৬ MB), artifact-ও সেভাবে publish।

## 0.13 Kaaru — দ্বিতীয় e-commerce (চামড়ার ব্যাগ), আগের shop-এর engine থেকে
- Reference: সাদা/ivory luxury handbag shop — পেছনে বড় serif watermark, কালো pill বোতাম, Shop by Category, "Designed to Last Beyond Trends", "Signature Pieces", "Crafted to Be Carried", রিভিউ।
- **দ্রুত বানানোর উপায়:** Mrinmoy-র `build.py` একটা script দিয়ে কপি করে শুধু data (পণ্য, category, রং, FAQ, রিভিউ), home page, gifts/about/care page আর লেখা বদল (`/tmp`-এর transform script, assert দিয়ে প্রতিটা replace একবার)। Cart/checkout/track/wishlist JS হুবহু — তাই পুরো flow প্রথম চেষ্টাতেই চলেছে। i18n-এ Mrinmoy-র ২৩৯টা অনুবাদ আবার কাজে লেগেছে।
- Style: CSS variable-এর নাম একই রেখে মান বদল (`--green` = প্রায় কালো, `--clay` = caramel), font Cormorant Garamond; নিচে "Kaaru overrides" অংশ।
- **Font (user-এর নির্দেশ):** বাংলা লেখা সব **Noto Sans Bengali**, display/serif heading **Cormorant Garamond**, English UI **Plus Jakarta Sans** — `--font: 'Plus Jakarta Sans','Noto Sans Bengali'` আর `--serif: 'Cormorant Garamond','Noto Sans Bengali'`; Latin font-এ বাংলা glyph নেই, তাই বাংলা অক্ষর নিজে থেকেই Noto Sans Bengali-তে যায়। Screenshot-এর জন্য `npm i @fontsource/noto-sans-bengali @fontsource/cormorant-garamond`।
- **ছবি:** ১০টা product ছবি আলাদা + lifestyle ছবি একটা contact sheet-এ (নম্বর লেখা tile) — সাদা gutter খুঁজে tile কাটা (প্রতি সারির সাদা কলাম), কোণের নম্বর `cv2.inpaint` দিয়ে মোছা; laptop ব্যাগের emblem, চাবির রিঙের খোদাই আর দেয়ালের poster feathered blur (প্রথমে চৌকো blur দেখা যাচ্ছিল ❌ → gaussian mask ✅)। Duffel আর Hobo-র ছবি আসেনি — placeholder।
- **শেখা:** (১) override-এ `.hero .wrap>*{position:relative}` দিলে watermark-এর `position:absolute`-ও মুছে যায় → `>*:not(.wm)`। (২) override নিচে লিখলে আগের media query হেরে যায় (mobile-এ hero ২ column থেকে যায়) → override-এর জন্য নিজের media query। (৩) মাপ অনুযায়ী দাম আগে "দামের ৪৫% × ধাপ" ছিল (crockery সেটের জন্য) — বেল্টের মাপে ভুল দাম হতো → পণ্যপ্রতি `sa` (প্রতি ধাপে কত টাকা বাড়ে)। (৪) Watermark-এর ছোট font ৩২০px-এ বাইরে যায় → `clamp(60px,…)`।

## 0.21 কর্মী HR — HR Management Software (তৃতীয় software)
- User: SARBS HR dashboard screenshot + "make hr management software, you must add every necessary feature"। Reference-এর layout রাখা: navy sidebar, blue active, welcome + তারিখ chip, ৪টা KPI card + sparkline, কর্মীর সংখ্যার line chart (মোট বনাম নতুন), বিভাগ donut, সামনের ঘটনা, সাম্প্রতিক কর্মী table।
- **Engine:** উদ্যোগের src কপি → `software/kormi-hr/src/` — `data.js` (Nilsagar Technologies (demo), ৮ বিভাগ ও পদ-গ্রেড, ছুটির ধরন, ছুটির দিন, ৫টা পদ) + `01-core` (seed: ১২০ কর্মী, ৬০ দিনের হাজিরা, ছুটি, ঋণ, ৩ মাসের বেতন, রিভিউ, আবেদনকারী; `calcPay` = বাংলাদেশি বেতন) + `02-ui` (role, nav) + `03-pages` (dashboard, কর্মী, profile, org, বিভাগ) + `04-hr` (হাজিরা, রেজিস্টার, ছুটি, বেতন, payslip) + `05-more` (portal, রিভিউ, নিয়োগ, onboarding/exit, জিনিস, চিঠি, রিপোর্ট, নোটিশ, settings) + `06-forms` (১৫টা form, click/change event, CSV)।
- **HR নিয়ম যা code-এ:** grace ১৫ মিনিট, ৩ বার দেরি = ১ দিনের বেতন কাটা, অনুপস্থিত = gross÷৩০, OT = basic÷২০৮×২, PF = basic-এর ১০% (স্থায়ী কর্মী), আয়কর slab (সহজ করা), মাতৃত্বকালীন ছুটি শুধু নারী, পিতৃত্বকালীন শুধু পুরুষ, অর্জিত ছুটি ১ বছর পর, উৎসব বোনাস ৬ মাস চাকরি হলে, চূড়ান্ত পাওনা = শেষ মাসের বেতন + EL টাকা + PF − ঋণ − নোটিশ কম।
- **৪ role:** HR Manager (সব), HR Executive, বিভাগীয় ম্যানেজার (শুধু নিজের দল, অনুমোদন, রিভিউ), কর্মী (শুধু নিজের portal: check-in/out, ছুটির আবেদন, payslip, নোটিশ)।
- **বাসা থেকে কাজ + খরচ ফেরত (২০২৬-১২-০৮, `07-remote.js`):** User: "add more feature, and how to track employee if he/she give present from home"। ট্র্যাকিং ৫ স্তরে, কোনোটাই সারাদিনের নজরদারি না: (১) আগে WFH আবেদন → ম্যানেজার অনুমোদন, মাসে সীমা; (২) check-in-এ GPS — নিবন্ধিত বাসার ঠিকানা থেকে দূরত্ব (৩০০ মি. সীমা, বেশি হলে check-in হয় কিন্তু flag); (৩) selfie (ক্যামেরা, না থাকলে demo ছবি); (৪) দিনে ৩ বার presence check — "হ্যাঁ, কাজে আছি", সাড়া না দিলে flag; (৫) check-out-এর আগে কাজের report (কাজ + প্রজেক্ট + ঘণ্টা)। HR মনিটর পাতায় প্রতীকী ঢাকার মানচিত্র (বাসা সবুজ, দূরে লাল দাগ), flag, সময়রেখা। খরচ ফেরত: কর্মী দাবি (রসিদ) → অনুমোদন → `calcPay`-এ `claim` যোগ, বেতন পরিশোধে দাবি "paid"। **শেখা:** browser GPS শুধু https-এ — `file://`/test-এ demo location; নতুন module আলাদা file-এ রেখে `PAGES.me`-কে wrap করলে পুরনো code কম ছুঁতে হয়; DB-র গঠন বদলালে `v` বাড়ান (১ → ২), নইলে পুরনো localStorage-এ নতুন field থাকে না।
- **Login ছবি (২০২৬-১২-০৮):** user-এর Gemini ছবি (৪ জন বাংলাদেশি কর্মী, ল্যাপটপ ঘিরে) বসানো। Glass card আগে ডানে নিচে ছিল → বসা ছেলের মুখ ঢেকে দিচ্ছিল; এখন ছবির উপরে এক সারিতে ৩টা ছোট card (মাথার উপরে ফাঁকা জায়গায়), mobile-এ card লুকানো। Login panel-এ উদ্যোগের সবুজ gradient রয়ে গিয়েছিল → navy/blue। **নিয়ম:** ছবি বসানোর পর glass card/লেখা কারো মুখে পড়ছে কিনা দুই width-এ screenshot দেখে নিন।
- **শেখা:** (১) উদ্যোগের CSS-এ `.st` (status pill) আগে থেকে ছিল — তারার class `.st` দিলে প্রতিটা তারা pill হয়ে যায় → `.sr`। (২) `.uc2>span{flex:1}` avatar-এর span-কেও টেনে চওড়া করে → `:not(.av)`। (৩) `grid-template-columns:1fr` মানে `minmax(auto,1fr)` — table-এর min-content page চওড়া করে; mobile-এ `minmax(0,1fr)`। (৪) responsive script কপি করলে path বদলাতে ভুলে গেলে অন্য software test হয় — প্রথম লাইন দেখে নিন।

## 0.20 উদ্যোগ — Business OS (দ্বিতীয় software, `software/` folder)
- User: BusinessOS dashboard screenshot (maroon sidebar, amber active, cream) + "make this software … need all necessary feature": inventory, বিক্রি-কেনা-খরচ, লাভ, digital invoice ও বাকি, POS, WhatsApp অর্ডার, ক্রেতা, subscription upgrade। কাল্পনিক brand **উদ্যোগ — Business OS**, ভেতরের demo দোকান "আহমেদ গ্যাজেট হাউস" (মোবাইল অ্যাক্সেসরিজ, WhatsApp অর্ডার বেশি আসে)।
- **Engine:** মজুদের src কপি করে বানানো (`software/udyog-business-os/src/`)। নতুন `js/06-biz.js`: POS, Invoice ও বাকি, খরচ, ক্রেতা profile, WhatsApp board, subscription, সাহায্য। `05-forms.js`-এর শেষের `load()/start()` আলাদা `09-start.js`-এ সরানো — কারণ build সব file এক `<script>`-এ জোড়ে, আর `const FORMS` 05-এ declare; নতুন file 05-এর পরে না এলে TDZ error, আর start আগে চললে নতুন PAGES পাওয়া যায় না।
- `makeSale()` এক জায়গায়: FIFO-তে স্টক কমায়, ক্রেতার বাকি আর পয়েন্ট বাড়ায়; `receivePay()` আগে নির্দিষ্ট invoice, তারপর সবচেয়ে পুরনো বাকিতে বসায় — test-এ প্রতিটা ক্রেতার `due` = তার invoice-গুলোর বাকির যোগফল মেলে।
- WhatsApp: message paste → `parseWa()` পণ্যের বাংলা নাম/keyword, সংখ্যা ("২টা"), ফোন, এলাকা বের করে। কনফার্মে invoice + স্টক কমে, ডেলিভারিতে COD আদায় + কুরিয়ার খরচ নিজে থেকে, বাতিল/ফেরতে স্টক ফেরে আর invoice মোছে।
- Subscription: Starter (সীমা: ৪০ পণ্য, ৬০০ invoice/মাস, ৩ user, ১২০ WhatsApp/মাস), Pro ৳৯৯৯, Business ৳২,৪৯৯; Advanced report blur + upgrade, সবাইকে reminder আর message template Pro-তে; upgrade flow demo bKash/Nagad/Card → বিল ইতিহাস।
- **শেখা:** (১) `.pos` class আগে থেকেই সবুজ লেখার জন্য ছিল (`.pos{color}`) — POS layout-এর জন্য `.pos{display:grid;height:100vh}` দেওয়ায় P&L-এর `dd.pos` ভেঙে card লম্বা হয়ে গেল → `.poswrap`। নতুন layout class-এর নাম আগে grep করে দেখুন। (২) `find(x => x.sku === pick([...]))` — random pick প্রতিটা x-এর জন্য আলাদা হয়ে কিছুই মেলেনি → আগে একবার pick। (৩) FOLD বাংলা কার-চিহ্ন মুছে দেয়, তাই "২টা" হয় "2ট" — qty regex `ট\S*`। (৪) Enter-এ scan করলে আগে দোকানে স্টক আছে এমন মিল। (৫) ৩২০px-এ topbar-এ POS বোতাম যোগ হওয়ায় overflow → ছোট screen-এ icon ৩৬px, user chevron লুকানো। (৬) `.vb` bar chart-এর CSS মজুদেও ছিল না — নতুন করে লেখা।
- **ছবি:** user একটা ছবিতেই ৩টা পাঠালেন (দোকান + login + 4×3 পণ্য)। Gemini "transparent" চাইলে আসল alpha দেয় না, ধূসর-সাদা checkerboard এঁকে দেয় → `rembg` (isnet-general-use) দিয়ে cutout। কিন্তু model সাদা জিনিস (ছাউনির সাদা ডোরা, জানালার সাদা পণ্য) background ভেবে কেটে ফেলে → mask-এ `binary_fill_holes` দিয়ে ভেতরের ফাঁক ভরাট। Grid-এ AI ভুল লেখা বানায় ("ıJJ.E Seze") → সেই লাইন কার্ডের রঙে ঢাকা। Login ছবির package label আর সাইনবোর্ড blur।
- **v2 (user-এর design):** user বললেন "design is not good" → আমি ৫টা screen-এর Gemini prompt দিলাম (এক style block সবগুলোর শুরুতে, mockup-এ English লেখা) → user ৫টা design দিলেন। শুধু CSS আর কিছু markup বদলে মিলিয়েছি, কাজের logic ছুঁইনি। শেখা: (১) KPI card-এ `.kt{display:contents}` দিলে ভেতরের label/মান/% সরাসরি parent grid-এর area-তে বসে — markup না ভেঙেই নতুন layout। (২) `overflow:hidden` card-এর min-content ০ হয়ে যায়, তাই নির্দিষ্ট উচ্চতার grid-এ row চেপে যায় → `grid-auto-rows:max-content`। (৩) নতুন login-এর `main`-এ পুরনো `main{padding}` লেগে যায় — নতুন page-এর root-এ padding ০ দিতে হয়। (৪) Seed সময়ের ওপর নির্ভর করে (`now()`), তাই test-এ স্টক ধরে নেওয়া যায় না — দরকার হলে test নিজে stock যোগ করে।
- **v3 রং (user: "color sense is very bad"):** reference-এর maroon + cream + pastel + রংধনু রঙের solid বোতাম একসাথে ভারী আর এলোমেলো লাগছিল। নিয়ম: **একটা মূল রং** (emerald), **একটা accent** (amber, শুধু Pro আর সতর্কতা), **neutral background** (ঠান্ডা ধূসর-সাদা), সাদা card; বাকি রং শুধু অর্থ বোঝাতে (লাল = বাকি/বাতিল) আর হালকা tint হিসেবে। এক জায়গায় একটাই solid রঙের বোতাম (প্রধান কাজ)। পুরো CSS ও JS-এ hex map দিয়ে রং বদল, শেষে v3 override block। ছবির awning-এর রং hue-shift (region mask + soft blend) দিয়ে মেলানো। **User: "perfect"** — এই রঙের নিয়মই এখন default (মজুদেও প্রয়োগ)।
- **Feature review (২০২৬-১২-০৭):** user "review again … what else feature needed"। দোকানের রোজকার কাজ ধরে ফাঁক খুঁজলাম: পয়েন্ট জমে কিন্তু খরচ করা যায় না, দিন শেষে ড্রয়ার মেলানোর উপায় নেই, gadget-এ warranty, ক্রেতাদের অফার পাঠানো, কর্মীর বিক্রি। মজুদে: একজন supplier থেকেই সব কেনা হচ্ছিল (seed) তাই তুলনা দেখানো যেত না → seed-এ ৩০% অন্য supplier। নতুন module-এর demo data `seedExtra(R)` hook দিয়ে seed-এর শেষে (function declaration hoist হয়, তাই পরের file-এ লেখা যায়)। মজুদের নতুন code `04c-extra.js`-এ — `FORMS` 05-এ `const`, তাই 04c-এ শুধু function আর listener।

## 0.19 মজুদ
- **রং (২০২৬-১২-০৭):** উদ্যোগের emerald নিয়মে user "perfect" দেওয়ায় মজুদেও একই নিয়ম — navy sidebar + blue মূল রং + amber accent; রংধনু gradient KPI বাদ। Hex map + শেষে override block; `.g2/.g3` নাম layout grid আর KPI gradient দুটোতেই ছিল → gradient `none` করে KPI-তে `--k` দাগ। **User: "perfect"** — navy + blue রং আর feature review (supplier দাম তুলনা, একসাথে দাম আপডেট, কম স্টক WhatsApp-এ) দুটোই। — Stock & Inventory Management Software
- User: Nahid's-Kitchen-ধরনের inventory dashboard screenshot + "make this management stock management software … stock and inventory management related all tools add" → কাল্পনিক brand **মজুদ (Mojud) — Stock Manager**, ভেতরের demo ব্যবসা "রহমান ট্রেডার্স" (মুদি পাইকারি)। Reference-এর রং রাখা: বাদামি sidebar, amber active, cream background।
- **Website না, software:** `demos/mojud-inventory/src/` — `data.js` (৪০ পণ্য, ৩ গুদাম, ৮ category, ৫ supplier, ৭ customer) + `js/01-core … 05-forms` + `style.css` → `build.py` একটা self-contained `index.html` (~১৭০KB)। Hash route-এর single-page app, data localStorage (`mojud-db`), বাংলা/English `t(bn,en)` দিয়ে (i18n kit লাগে না, সব লেখা app-এর ভেতরেই দুই ভাষায়)।
- **Tool (১৮ page):** Dashboard (মূল্য, মাসের বিক্রি, কম স্টক, লাভ, ৭/৩০/৯০ দিনের graph, সতর্কতা, movement, category মূল্য) · পণ্য + **stock card** (গুদামভিত্তিক স্টক, batch, running balance খাতা, কত দিন চলবে, অর্ডারে কত) · Stock In/GRN (batch, মেয়াদ, supplier বাকি, PO থেকে গ্রহণ) · বিক্রি/POS (barcode scan বা নাম লিখে Enter, স্টকের বেশি হলে লাল ও আটকায়, বাকির সীমা, VAT, invoice print) · Adjustment (কারণসহ, ক্ষতির হিসাব) · Transfer ("গন্তব্যের কম মাল বসান") · Physical count (draft, পার্থক্যের টাকা, apply) · ফেরত (দুই দিক) · PO (draft → ordered → আংশিক → received, দেরি চিহ্ন, WhatsApp) + **reorder পরামর্শ** (৩০ দিনের গড় × (lead + ১৪) − স্টক − অর্ডারে) · Supplier/Customer বাকি + পেমেন্ট + WhatsApp · Batch ও মেয়াদ (write-off) · Movement খাতা · EAN-13 barcode label (নিজে বানানো encoder, A4 print) · Report (মূল্য FIFO/গড়, ABC, দ্রুত/ধীর/dead, turnover ও কত দিনের স্টক, লাভ, ক্ষতি) · গুদাম/category/unit · Settings (costing, সতর্কতার দিন, VAT, user ও role, CSV, JSON backup/restore, reset) · Activity log · Ctrl+K search · ঘণ্টায় সতর্কতা · Admin/Manager/Staff role (Staff ক্রয় দাম, লাভ, report দেখে না)।
- **Engine:** স্টক = batch-এর যোগফল; বের করার সময় FEFO (আগে মেয়াদ শেষ যেটার), তারপর FIFO; transfer-এ batch-এর দাম ও মেয়াদ সাথে যায়; সব বদল `moves`-এ (কিছুই মোছে না)। ৯০ দিনের ইতিহাস seed RNG দিয়ে simulate — দৈনিক বিক্রি, সপ্তাহে ২ বার transfer, কম হলে GRN, সপ্তাহে মেয়াদ শেষ মাল সরানো।
- **ছবি:** user একটা Gemini ছবিতে ১৪টা packshot পাঠিয়েছেন (২০৪৮px grid) → PIL দিয়ে কেটে ১৩টা ৪৮০px WebP (ঝাপসা noodles বাদ)। লেখা/logo নেই বলে blur লাগেনি। Login-এর গুদামের ছবি বাকি।
- **নতুন design (user: "very poor ui also colour, make it eyecatching and review anything else needed or not"):** বাদামি-cream বাদ → গাঢ় navy-indigo sidebar (রঙিন icon chip, বেগুনি→নীল→cyan gradient active pill), বেগুনি gradient hero (সময়ভিত্তিক শুভেচ্ছা, আজকের সারাংশ, glass quick-action বোতাম, ভাসমান glass cube আর "আজকের বিক্রি" card), চারটা পুরো রঙিন gradient KPI card (বেগুনি / সবুজ-teal / লাল-কমলা / নীল-বেগুনি) sparkline সহ। Emoji icon সরিয়ে নিজস্ব SVG line icon set (`02b-look.js`, ৫০টা); পুরনো page-গুলোর বোতাম আর শিরোনামের শুরুর emoji `iconize()` নিজে থেকে SVG-তে বদলায়। Dashboard-এ নতুন: বিক্রি বনাম কেনা (smooth gradient line + ডটেড কেনা), category donut, সেরা ৫ বিক্রি (ছবি + bar), গুদামের অবস্থা (ring), মেয়াদ শেষের পথে (দিনের ব্যাজ), স্টক সতর্কতায় progress bar। **নতুন যোগ:** Dark mode (🌙 বোতাম, `html.dark` variable), পণ্যের grid view (ছবি, দাম, স্টক bar, গুদামভিত্তিক সংখ্যা; list/grid toggle মনে রাখে), login page-এ gradient + ভাসমান stat card।
- **শেখা (design):** (১) login-এর `<main>`-এও সাধারণ `main{padding}` লাগছিল → mobile-এ hero-র চারপাশে সাদা ফাঁক; `.login{padding:0}`। (২) "কম স্টক" বানানোর বড় বিক্রি সব আজকের দিনে পড়ায় graph-এ অস্বাভাবিক লাফ → আগের কয়েক দিনে ছড়ানো। (৩) chart-এর উচ্চতা পাশের card-এর সমান না হলে নিচে ফাঁকা → h 250 থেকে 330। (৪) Default grid view হওয়ায় পুরনো test `tr[data-open]` খুঁজে পায়নি → test `[data-open]`।
- **শেখা:** (১) প্রথম seed-এ "কম স্টক" ০ — simulation নিজেই আবার কিনে ফেলত; শেষে কয়েকটা পণ্যে বড় পাইকারি বিক্রি দিয়ে কমানো। (২) Opening stock-এর মেয়াদ পেরিয়ে ৪০টা batch "মেয়াদ শেষ" — বাস্তবে সপ্তাহে সরানো হয়, seed-এও তাই। (৩) Seed-এ আজকের দিন না রাখলে graph-এর শেষ বিন্দু ০। (৪) `.ib` পরে লেখা থাকায় `.burger{display:none}` কাজ করেনি → `.top .burger`। (৫) Movement insert-এর ক্রম ≠ সময়ের ক্রম → seed শেষে sort।
- **শেখা (responsive):** (১) Desktop-এর মতো table-এ পণ্যের line phone-এ কাটা পড়ে → ৭০০px-এর নিচে প্রতি সারি card, `td[data-l]::before`-এ label। (২) Dialog-এর sticky action bar phone-এ form ঢেকে দেয় → ছোট screen-এ `position:static`। (৩) ৩-কলাম grid ২-কলামে নামলে শেষ একা card-এর পাশে ফাঁকা → `:last-child:nth-child(odd){grid-column:1/-1}`। (৪) Audit-এ `overflow:hidden` parent-এর ভেতরের decoration-ও "বাইরে" দেখায় — আসল মাপ `scrollWidth`।
- **User: "perfect"** (নতুন design + responsive fix)। এরপর নিয়ম: **software project-গুলো আলাদা `software/` folder-এ** — dev-tools-এ `software/<নাম>/` (src সহ), main-এ `software/<নাম>/`, live `demos.banglaai.io/software/<নাম>/`। Website demo আগের মতো `demos/<নাম>/` → root। `build-manifest.mjs` এখন `software/`-ও scan করে; ভেতরের page-এর সব path relative, তাই folder বদলালেও কিছু ভাঙে না — শুধু gallery link, manifest আর পুরনো URL-এর `_redirects` বদলাতে হয়।

## 0.18 ক্লাসঘর — Video learning website (রেকর্ড করা ক্লাস + ebook + learning guideline)
- User: "make video streaming website, where we upload recorded video user can see, every video will attach ebook and learning guideline" + TeamHost screenshot; তারপর "if you have better design you can do it" → reference-এর শুধু ভাব (বাঁয়ে sidebar, উপরে search, hero + পাশে নতুন ভিডিওর তালিকা, Netflix-ধরনের সারি) রেখে নিজস্ব design: warm paper #F5F3EE + ink navy #17182F + tangerine #CF4410, player/hero রাতের নীল #15162F। Brand fictional: **ক্লাসঘর (Classghor)**।
- **৩৯ page** (`src/build.py` + `data.py` + `app.js` + `pages.js`): হোম, সব কোর্স (filter + search), ৬টা কোর্স page, ১৮টা watch page, upload করা ভিডিওর `watch.html#id`, Ebook লাইব্রেরি, আমার শেখা (progress, certificate, সব নোট), Plan ও দাম, instructor, FAQ, সমস্যা জানান, সাহায্য, আমাদের কথা, login, গোপনীয়তা, শর্তাবলি + Admin।
- **প্রতিটা ভিডিওর সাথে:** সারাংশ + মূল কথা + উদাহরণ + শব্দকোষ, **গাইডলাইন** tab (লক্ষ্য, ধাপের checklist, practice task, quiz), **Ebook** tab (৪ পাতার PDF), **আমার নোট** (সময়সহ, ক্লিক করলে ভিডিও সেই জায়গায়)। গতি ০.৭৫–২×, যেখানে থেমেছিলেন সেখান থেকে চালু, ৯২%-এ "শেষ", প্রতিটা কোর্সের প্রথম ভিডিও ফ্রি, বাকিগুলো Pro lock ("Demo-তে Pro চালু করুন" বোতাম)।
- **Demo media নিজে বানানো** (`src/make_media.py`): Playwright দিয়ে slide PNG → ffmpeg zoompan + নরম chord → ১৮টা ৯.৬ সেকেন্ডের MP4 (৯৬০×৫৪০, ~২০০KB); একই data থেকে ১৮টা ebook (৪ পাতা) + ১৮টা guideline PDF (`page.pdf`)। Bangla font system-এ নেই, Google Fonts block → npm `@fontsource/noto-sans-bengali`-এর woff2 সরাসরি `@font-face` দিয়ে।
- **Admin engine-এ নতুন `A.content` module (ভিডিও লাইব্রেরি):** seed ভিডিওর তালিকা, লুকানো/প্রকাশ, ফ্রি/Pro বদল, নতুন ভিডিও upload — MP4 ফাইল (IndexedDB `classghor-media`-তে blob, duration নিজে থেকে) বা YouTube/link, ebook PDF, সারাংশ, লক্ষ্য, ধাপ, task → `lib-live` snapshot → website-এর সারি, কোর্স page, notification আর `watch.html#id`-এ সাথে সাথে দেখা যায়। Section: Subscription (Trx যাচাই), নতুন শিক্ষার্থী, সমস্যা রিপোর্ট, বার্তা; finance = subscription ব্যবসা।
- **শেখা:** (১) zoompan-এ `-loop 1 -t` দিলে প্রতিটা input frame থেকে আবার d frame হয় → ৯ সেকেন্ডের ভিডিও ৩৮৪ সেকেন্ড; single image input দিতে হয়। (২) Admin chart-এর field array ধরে নিত (`itemsArr`) → string field (plan) হলে crash, পুরো admin ফাঁকা → engine-এ string হলে `[[value,1]]`। (৩) Search-এ শুধু ভিডিও card filter হচ্ছিল, কোর্স card সব দেখাচ্ছিল → কোর্স card-ও লুকায়; "পাইথন"-এর মতো বাংলায় লেখা ইংরেজি নাম kw-তে লাগে। (৪) i18n rx `(.+) নিন → Get $1` বাক্যের মাঝেও লাগত ("Get নোট") → generic rx বাদ, নির্দিষ্ট dict। (৫) White text-এ tangerine #EA5B24 = ৩.৪৯ → #CF4410 (৪.৬৮); হালকা custom brand দিলে hero সাদা হয়ে যেত → ThemeKit map-এ night/ink সবসময় `U.shade(brand, 13, 45)` গাঢ়।
- User: "perfect" (2026-12-06) — নিজস্ব design (reference শুধু layout-এর ভাব) পছন্দ হয়েছে; ভবিষ্যতে user design freedom দিলে এভাবেই করা।
- **Admin-এ LMS module (user: "check admin panel … if needed any option add more")** — engine-এ `A.lms` (config থাকলেই চালু): (১) **শেখার analytics** — প্রতিটা ভিডিওর দেখা, শেষ করেছে %, গড়ে কতটা দেখে, quiz ঠিক %, নোট; কোর্স অনুযায়ী পুরো কোর্স শেষ % আর কোন পর্বের পরে সবচেয়ে বেশি ছেড়ে যায়; "মনোযোগ দরকার" (কম শেষ, quiz খারাপ বা সমস্যা রিপোর্ট) + CSV; demo সংখ্যা seed থেকে deterministic, সাথে এই browser-এর আসল progress/quiz/নোট (admin আর website একই localStorage)। (২) **Renewal** — active subscription + plan-এর দিন থেকে মেয়াদ শেষের তারিখ; ৫ দিনের মধ্যে শেষ / শেষ হয়ে গেছে / চালু; লেখা message সহ WhatsApp বোতাম (BACK20 code সহ); dashboard-এ সতর্কতা + nav badge। (৩) **নোটিশ** → website-এর 🔔 আর সব page-এর উপরে banner (বন্ধ করা যায়)। (৪) **Coupon** — % বা ৳, plan, শেষ তারিখ, সীমা; Plans page-এ code দিলে দাম কমে, ভুল plan/মেয়াদ শেষ/সীমা শেষ বলে দেয়; subscription-এ আসল দাম + coupon জমা হয়, ব্যবহার আর মোট ছাড় হিসাব। (৫) **Certificate** section — learning page-এ certificate খুললে admin-এ আসে। Admin একবারও না খুললেও website-এ demo নোটিশ/coupon কাজ করে (`CG_DATA.NT0/CP0` fallback)।
- **শেখা:** (১) dashboard alert দুই অংশ `+` দিয়ে জোড়ার সময় প্রথম ternary-তে বন্ধনী না দিলে syntax error — পুরো admin ফাঁকা; build-এর পরে `node --check` চালানো দরকার। (২) Engine বদলালে `build_admin.py` সব demo-র admin.html বদলায় — এবার শুধু ক্লাসঘর deploy, বাকিগুলো পরে নিজের পালায়। (৩) i18n rx-এর ক্রম: সাধারণ `(.+) — (.+)` নিয়ম আগে থাকলে নির্দিষ্ট বাক্যের নিয়ম কখনো চলে না → নির্দিষ্টগুলো list-এর শুরুতে।
- User: "perfect" (2026-12-06) — LMS module পছন্দ হয়েছে। এখন থেকে online course / subscription ব্যবসার demo-তে admin-এ শেখার analytics, renewal, নোটিশ, coupon, certificate রাখা।
- ছবি: ১২টার মধ্যে ৮টা এসেছে (Gemini 2752×1536 / 2048²) → WebP (hero ১৮০০, কোর্স ১২৮০, instructor ৬৪০px)। F-commerce কোর্সের ছবিতে phone-এ নকল brand "Stylo Stitch" আর parcel label-এর লেখা → blur। **শেখা:** chat-এ দেখানো ছবি ছোট করে দেখায় (২৫৭৬px) — blur-এর box আসল মাপে (২৭৫২px) scale করতে হয়, নইলে ভুল জায়গায় পড়ে। Design ছবিতে আসল brand (Pantone swatch, drawing tablet-এর লেখা) আর poster-এর logo → blur। User আগের ৩টা ছবি আবার পাঠিয়েছিলেন — নতুন শুধু ২টা, বাকিগুলো বদলানো হয়নি। Freelance-এ বাসায় online class দেখা মেয়ের ছবি — laptop screen-এ নকল site নাম "Online Learning Bangladesh" blur (প্রথম box ছোট ছিল, নিচের অংশ দেখা যাচ্ছিল → crop করে zoom দিয়ে check করা জরুরি)।

## 0.17 নকশিঘর — দ্বিতীয় F-commerce (Rang Bangladesh-এর cream layout, পহেলা বৈশাখ)
- Reference: Rang Bangladesh-এর নতুন layout — cream background, বাঁয়ে logo + Messenger, **মাঝখানে script logo**, ডানে search + Account/Wishlist/Bag; নিচে সাধারণ menu (নতুন আগমন, শাড়ি, পাঞ্জাবি, গয়না, জীবনধারা, বিশেষ সংগ্রহ); বড় hero + পাশে ২টা tile; ৪টা রঙিন banner (teal/green/teal/brown); ৫টা পণ্যের সারি + পাশে **Follow Us** Instagram grid; card-এ "বার্তা পাঠান" pill + পুরো চওড়া "কার্টে যোগ করুন"। Brand fictional: **নকশিঘর (Nokshighor)**, ধানমন্ডির showroom (demo)।
- **রঙিলার `build.py` থেকে** (`tools/shop_clone/nokshi_make.py`): data, header, footer (side widget বাদ), card, home, offers/size/about লেখা বদল + CSS override; admin config (পণ্য, seed অর্ডার, supplier, বৈশাখের season) script দিয়ে তৈরি। একই engine — কোড, Messenger অর্ডার, অগ্রিম + COD, courier tracking, ঝুঁকিপূর্ণ গ্রাহক, manual অর্ডার, সাইজভিত্তিক stock v4, website-এ live স্টক সব কাজ করে।
- ব্যবসা অনুযায়ী: ক্যাটাগরি শাড়ি / পাঞ্জাবি / গয়না / **জীবনধারা** (নকশিকাঁথা, হাতপাখা); countdown পহেলা বৈশাখ (১৪ এপ্রিল) পর্যন্ত; coupon NOKSHI10, BOISHAKH200; কম্বো: বৈশাখী কাপল, জামদানি + গয়না, ঘর সাজানো; FAQ-তে "বৈশাখের আগে পাব তো?"।
- Font: বাংলা Noto Sans Bengali, English UI Plus Jakarta Sans, মাঝের script logo Cormorant Garamond italic।
- ছবি: plan-এর সময় ২৪টা Gemini prompt; placeholder দিয়ে build, তারপর user-এর ২৪টা ছবি বসানো (নকল brand লেখা ছিল না)। ২টা ১:১ ছবির চারপাশে আর শাড়ির ৪টা ছবির দুই পাশে সাদা frame ছিল → কেটে ফেলা।
- **শেখা:** (১) দাম-slider-এর max (৭,০০০) জামদানির দামের (৭,২০০) চেয়ে কম হলে Shop-এ প্রথমবার একটা পণ্য লুকিয়ে যায় ("১১টা পণ্য") → max সবচেয়ে দামি পণ্যের ওপরে। (২) Free delivery-র বার্তা ("🎉 আপনি ফ্রি ডেলিভারি পাচ্ছেন", "ফ্রি") রঙিলার EN test ধরেনি কারণ test cart ৳৩,০০০-এর কম ছিল → test-এ বড় cart দিয়ে চালানো; রঙিলাতেও ঠিক করা। (৩) Theme-এর গাঢ় সোনালি accent cream background-এ ৪.৪৪ → ThemeKit map-এ readable-এর তুলনা রঙ #FAF5EC। (৪) Mobile-এ Messenger badge EN বোতামের ওপরে পড়ছিল → ≤৪৮০px-এ badge লুকানো (fab তো আছেই)। (৫) Responsive check-এ product thumbnail-এর zoom (`transform: scale`) আর scroll হওয়া chip-কে overflow ধরছিল → এগুলো আসলে clip হয়, check থেকে বাদ।
- **Search fix (user: "search button is not working … বাংলা, Banglish, English")** — `tools/shop_clone/search_patch.py`, রঙিলা আর নকশিঘর দুটোতেই: (১) header-এর search আগে `sessionStorage`-এ লিখে shop.html-এ যেত — file:// আর কিছু browser/iframe-এ page বদলালে হারিয়ে যায়, তাই কিছুই খুঁজত না ❌ → এখন `shop.html#q=…` (shop-এ থাকলে শুধু hash বদলায়, `hashchange` ধরে)। (২) আগে শুধু বাংলা নাম/কোড মিলত → প্রতিটা card-এ `data-s`: বাংলা নাম + কোড + English নাম (i18n dict থেকে) + Banglish শব্দ + ক্যাটাগরির শব্দ। (৩) `FOLD()`: ছোট হাতের, বাংলা সংখ্যা → 0-9, ী→ি, ূ→ু, sh→s, ee→i, z→j, y→i, দুটো একই অক্ষর → একটা, space/hyphen বাদ — তাই sari/saree/shari, punjabi/panjabi, chudi/churi, NG-401/ng401/NG-৪০১ সব মেলে; একাধিক শব্দ হলে সব শব্দ মিলতে হয় ("lal sada", "sky blue")।

## 0.16 রঙিলা — প্রথম F-commerce পোশাকের দোকান (Facebook-based shop)
- Reference: Rang Bangladesh-ধাঁচের F-commerce site — teal topbar + Messenger badge, কমলা search বোতাম আর menubar, slider + পাশে "আজকের সেরা দাম" grid, বড় footer + Messenger fab। Brand fictional: **রঙিলা**, নিউ মার্কেটের দোকান (demo)।
- **বিশ্লেষণ (Facebook থেকে বিক্রি করা দোকানের যা লাগে):** প্রতিটা পণ্যে কোড (RG-201) — Messenger/Live-এ কোড লিখে অর্ডার · card আর product page-এ Messenger/WhatsApp বোতাম (নাম + কোড + সাইজ আগে থেকে লেখা) · `order.html` (৪ উপায়: Messenger, WhatsApp, website, Live) · ঈদ অফার countdown + কম্বো + coupon (RONG10, EID200) · `size.html` সাইজ চার্ট · checkout-এ "অগ্রিম ডেলিভারি চার্জ + COD" (ঢাকার বাইরে fake order ঠেকাতে) · track-এ courier + consignment নম্বর।
- **Admin (engine-এ নতুন, config দিয়ে চালু):** `A.risk` — আগে ফেরত/বাতিল থাকা ফোন নম্বর "⚠ ঝুঁকিপূর্ণ" (গ্রাহক page-এ chip, অর্ডারে সতর্কতা) · `section.edit` — অর্ডারে courier, CN, TrxID বদলানো → website-এর track-এ দেখায় · `section.manual` — Messenger/ফোনের অর্ডার হাতে লেখা (পণ্য + সাইজ + পরিমাণ, এলাকার চার্জ, অগ্রিম) → স্টক থেকে বাদ · `stock.notSold:["rto"]` — ফেরত আসা পার্সেল স্টকে ফেরে · stock v4 সাইজ ধরে (M–XXL / S–XXL) + packaging উপকরণ।
- Font: বাংলা Noto Sans Bengali + English Plus Jakarta Sans (mass-market F-commerce-এ serif লাগে না)।
- i18n: ৬২৬টা লেখা — ১৭৪টা আগের shop-এর dict থেকে, ৪৫২টা নতুন; ২৫টা `<em>` heading-এর block অনুবাদ।
- **শেখা:** (১) cut marker "VIEWS = " খুঁজলে "REVIEWS = "-এর ভেতরেও মেলে → marker-এর আগে newline। (২) নতুন class নাম আগের CSS-এর সাথে ধাক্কা খায় (`.mini` = checkout row, `.code` = dashed coupon pill) → `.pcm`, `.sku`। (৩) i18n rx-এর ক্রম জরুরি: সাধারণ `^(.+) · (.+)$` আগে থাকলে "৳X এখন · ৳Y হাতে" অনুবাদ হয় না → নির্দিষ্ট rule আগে। (৪) `</body>` sed দিয়ে বদলালে ThemeKit-এর comment-এর ভেতরের `</body>`-ও বদলায় → শুধু শেষেরটা (`rindex`)। (৫) Lighthouse: label লুকানো icon link-এ `aria-label`, side grid-এর শিরোনাম `<h2>` (h1 → h3 লাফ ছিল)। (৬) Contact sheet থেকে কাটা ছবি ছোট (≈৩০০px) ছিল → user পরে ১২টা full-size (২০৪৮px) ছবি পাঠালেন, ১০০০px WebP-এ বদলানো (নকল brand লেখা ছিল না, blur লাগেনি)। (৭) `img/new.webp` (admin-এ যোগ করা পণ্যের placeholder) AUREN কপির সময় আসেনি → template কপির পর img-এর রেফারেন্স মিলিয়ে দেখা।
- User: "perfect" ✅ — F-commerce shop-এর এই ধরন (পণ্যের কোড + Messenger/WhatsApp অর্ডার, অগ্রিম + COD, courier tracking, admin-এ ঝুঁকিপূর্ণ গ্রাহক + manual অর্ডার) এখন থেকে নতুন F-commerce shop-এর ভিত্তি।

## 0.15 Stock v4 — e-commerce admin-এ পুরো স্টক ব্যবস্থাপনা (ব্যবসা অনুযায়ী)
- User: "স্টক যোগ করার ব্যবস্থা নেই, প্রতিটা ব্যবসার আলাদা tool লাগে — আগে বিশ্লেষণ করুন"। আগে শুধু "＋ মাল এসেছে" ছিল।
- **সব shop-এ (engine-এ, config দিয়ে চালু):** নতুন পণ্য যোগ · দাম/কেনা দাম/সর্বনিম্ন সীমা বদল · website-এ লুকানো · মাল এসেছে (supplier, কেনা দাম, চাইলে খরচে যোগ → লাভ-ক্ষতি) · ফেরত · নষ্ট/ভাঙা (কারণসহ, বাকির বেশি বাদ দেওয়া যায় না) · গুনে ঠিক করা (গোনা সংখ্যা দিলে পার্থক্য লেখা হয়) · চলাচলের হিসাব (history, filter, CSV) · স্টকের মূল্য (কেনা দামে আর বিক্রয়মূল্যে) · কেনার তালিকা print (কম স্টক + প্রস্তাবিত পরিমাণ) · CSV।
- **ব্যবসা অনুযায়ী (বিশ্লেষণ):**
  - Kaaru — নিজের atelier-এ বানায় → কাঁচামাল (চামড়া বর্গফুট, lining, hardware, zipper, সুতা, dust bag, বাক্স) + "বানানো হয়েছে" (রেসিপি/BOM অনুযায়ী কাঁচামাল বাদ, লাগবে/আছে দেখায়) · ল্যাপটপ ব্যাগ আর বেল্টের মাপ ধরে স্টক · বেল্টের সাইজ বদল · প্রতি অর্ডারে dust bag + বাক্স নিজে থেকে বাদ।
  - Mrinmoy — কারিগরের কাছ থেকে কেনা crockery → ভাঙা/নষ্টের হার (লক্ষ্য ৩%-এর নিচে) · সেট বিক্রি হলে পিস হিসেবে বাদ (৬টার সেট = ৬ প্লেট; ৫টা থাকলে website-এ "৬টা" সেট বন্ধ) · মাপ-ভিত্তিক স্টক (ডাচ ওভেন, গ্লাস সেট, প্লেটার, ফুলদানি) · packaging উপকরণ (bubble wrap, carton, foam, "ভঙ্গুর" sticker) প্রতি অর্ডারে বাদ।
  - AUREN — জুতার সাইজ (৪০–৪৪) ধরে স্টক + সাইজ বদল · কাঁচামাল (sole, elastic gusset-সহ) + বানানো · bespoke "বানানো চলছে" হলে চামড়া বাদ · প্রতি অর্ডারে dust bag + বাক্স।
  - মধুবন (F-commerce) — একই engine-এ চলাচল/history পেয়েছে (দাম না থাকায় মূল্যের card-এর বদলে "নতুন মাল")।
- **Website-এ live:** admin `<prefix>-admin:live` snapshot লেখে; shop পড়ে — স্টক শেষ হলে "স্টক শেষ/শীঘ্রই আসছে", আবার মাল এলে বোতাম ফিরে আসে; শেষ সাইজ বন্ধ ("শেষ"), অন্য সাইজ বেছে নেয়; দাম বদল; লুকানো পণ্য সরে যায়; admin-এ যোগ করা পণ্য Shop-এ "নতুন" card (cart/checkout-এ কেনা যায়)। অর্ডারে এখন সাইজও যায় (`[নাম, পরিমাণ, সাইজ]`) আর snapshot থেকে বিক্রি বাদ যায়।
- **শেখা:** (১) row object-এ `added` নামে দুটো জিনিস (নতুন মালের যোগফল আর "admin-এ যোগ করা পণ্য") রাখায় সব পণ্যে "নতুন" ট্যাগ দেখাচ্ছিল ❌ → flag-এর নাম `isNew`। (২) নতুন পণ্যের card আগের card clone করে বানালে `data-add` পুরনো id থেকে যায় — cart-এ ভুল পণ্য ঢুকছিল ❌ → clone-এর বোতামে নতুন id। (৩) ভাঙার হার শুধু demo অর্ডার দিয়ে ২০% দেখাচ্ছিল (অর্ডার কম) ❌ → `soldBefore` (৩ মাসের বিক্রি) যোগ করে বাস্তব হার। (৪) সেটের পণ্যে বিক্রয়মূল্যে স্টকের হিসাব পিস × সেটের দাম হয়ে ফুলে যাচ্ছিল ❌ → দাম ÷ সেটের পিস।
- User: "perfect" ✅ — নতুন e-commerce shop-এ এখন থেকে stock v4 (ব্যবসা অনুযায়ী বিশ্লেষণ করে) বাধ্যতামূলক।
- Tool: `tools/shop_clone/stock_v4_config.py` (প্রতি shop-এর stock config) আর `tools/shop_clone/live_stock_patch.py` (website অংশ) — `dev-tools` branch-এ।

## 0.14 AUREN — তৃতীয় e-commerce (চামড়ার ব্যাগ + জুতা), VELORA-ধাঁচের reference
- Reference: কালো header-এ মাঝখানে serif logo + নিচে menu, full-bleed lifestyle hero ("TIMELESS ELEGANCE"), ৪টা collection tile কালো label-সহ, "+ Add to Cart" card, Story split ("Crafted in Italy"), Instagram feed, ৩ কলামের কালো footer + "Sign up for 15% off" + payment badge। Brand fictional: **AUREN**, ঢাকার workshop।
- **Kaaru-র `build.py` কপি** (`tools/shop_clone/auren_make.py` + `auren_data.py`) — header/footer/card/home/about নতুন; gifts → **`bespoke.html`** (form → `MR.adminSave("auren-admin:bespoke")` → Admin-এ "Bespoke request" section, status নতুন → মাপ নেওয়া → বানানো → ডেলিভারি); care → **Journal** + ৩টা লেখা। জুতার সাইজ EU ৪০–৪৪ (দাম একই), briefcase ১৪″/১৬″ (`sa`=১৫০০)।
- Font একই নিয়মে: বাংলা Noto Sans Bengali, heading Cormorant Garamond, English UI Plus Jakarta Sans।
- i18n: Mrinmoy + Kaaru-র dict থেকে ২৫৩টা অনুবাদ আবার কাজে লেগেছে, বাকি ~১৯০টা নতুন; নতুন rx: Instagram post, "— AUREN Journal।", "পড়তে N মিনিট"।
- **শেখা:** (১) card-এ "★ ৪.৯ (… রিভিউ)" লাইন আর পাশে ৫টা তারা — দুটো একসাথে দ্বিগুণ লাগে আর ৩২০px-এ তারাগুলো বাইরে যায় → তারা বাদ, রিভিউ লাইন রাখা। (২) ThemeKit custom হলুদ accent-এ hero-র ছোট লেখা placeholder-এর গাঢ় ivory (#EFEAE3)-এ ৪.৪৩ → `--clay-text` readable-এর তুলনা রঙ #EAE4DC। (৩) Raw string-এর ভেতরে `\"…\"` বা `\\D` লিখলে generate করা script ভাঙে → curly quote আর `\D`।
- **ছবি (v2):** user-এর ১২টা product + ১০টা lifestyle বসানো (WebP, মোট ~১.৫MB)। Gemini নিজে থেকে নকল brand নাম লিখে দেয় (AURORA, MAVEN, KINGSLEY & CO., KASPER & SONS, A.R.L.E.T., ALEXANDER WEST, ATELIER No.7, ট্রেনের GWR) — সব feathered blur। Wallet-এর ভেতরে মানুষের মুখসহ নকল driving licence ছিল → পুরো card window blur। Holdall ছবির কোণে studio-র softbox দেখা যাচ্ছিল → সারি ধরে background রঙের gradient দিয়ে ভরাট। Group shot → insta5।
- **শেখা (ছবি আসার পর):** (১) আসল ছবিতে হালকা (cream) gradient-এর ওপর কালো লেখা পড়া যায় না → reference-এর মতো গাঢ় overlay + সাদা লেখা, সাদা/outline বোতাম। (২) `.ph img{z-index:1}` overlay (`::after`) আর collection label-এর ওপরে উঠে যায় → `.hbg{z-index:0}`, label-এ `z-index:2`। (৩) Mobile header-এ ৩ কলাম grid (`1fr auto 1fr`)-এ icon-এর ঘর চওড়া হয়ে logo স্ক্রিনের বাইরে চলে যায় → ≤৯৬০px-এ ২ কলাম, logo বাঁয়ে, search লুকানো।

## 0.12 Admin panel v3 — সব demo-তে, নতুন feature
- User: "সব demo-তে admin panel আছে কিনা দেখুন, না থাকলে বানান; আগেরগুলো বিশ্লেষণ করে দরকারি feature যোগ করুন।" Audit: ১৬টার মধ্যে ৫টায় ছিল, ১১টায় ছিল না।
- **বিশ্লেষণে যা কম ছিল → যোগ হলো (engine v3, সব admin-এ একসাথে):** (১) **গ্রাহক** page — সব section ফোন নম্বর দিয়ে এক করে কতবার, মোট কেনাকাটা, নতুন/ফিরে আসা/VIP, history + কল/WhatsApp, CSV। (২) তালিকায় **তারিখ filter** (আজ / ৭ দিন / এই মাস) আর সেই সময়ের মোট। (৩) প্রতিটা record-এ **ভেতরের নোট** (📝 চিহ্ন)। (৪) টাকার section-এ **রসিদ print** (`#prt` + `body.printing`)। (৫) config-এ `stock` থাকলে **স্টক** page — শুরু + নতুন মাল − website বিক্রি, "＋ মাল এসেছে", কম স্টকের সতর্কতা ড্যাশবোর্ডে। (৬) মাসের প্রথম ৬ দিন ড্যাশবোর্ডের KPI-তে গত পুরো মাস (আগে ২ তারিখে "খরচ ৳০, margin ১০০%" দেখাত)।
- ১১টা single-page demo: `tools/admin_setup/specs.py` দিয়ে config (প্রতিটা ব্যবসার নিজস্ব খরচের খাত, মৌসুম, retail/invoice), `wire.py` দিয়ে form → `adminSave`। Seed-এ কয়েকজন ফিরে আসা গ্রাহক (`tools/seed_repeat.py`), নইলে গ্রাহক page-এ "ফিরে আসা ০%"।
- **শেখা:** (১) select-এর placeholder ("বেছে নিন") value "" হলে record-এ "—" রাখুন (`fv`)। (২) Admin-এর accent-এর ওপর লেখার রং luminance threshold দিয়ে নয়, সাদা আর কালো দুটোর contrast তুলনা করে বাছুন (Reelora-র গোলাপিতে সাদা ৩.৪ ছিল)। (৩) Hero KPI-র সবুজ/লাল ▲▼ হালকা বেগুনি (BrightNest) background-এ fail → সাদা। (৪) Form submit `setTimeout`-এ `form.reset()` করে — তাই `adminSave` click-এর শুরুতেই। (৫) Dialog খোলা থাকলে পেছনের বোতাম click হয় না (test-এ আগে বন্ধ করুন)।

## 1. Project-এর উদ্দেশ্য

- এই landing page-গুলো **শুধু demo** — business promotion আর client-দের showcase করার জন্য।
- Client পছন্দ করলে তখন আলাদা করে **real-use version** বানানো হবে (আসল form backend, payment, আসল link, ছবি)।
- User reference design (screenshot) দেয় → একই ধরনের, কিন্তু **নিজস্ব brand নাম ও আলাদা রঙে** page বানাতে হবে।

## 2. প্রতিটা demo-র নিয়ম (Checklist)

- [ ] Single-file `index.html` (HTML + CSS + JS এক file-এ), কোনো build step নেই। ছবি থাকলে পাশে `img/` folder-এ।
- [ ] Reference-এর layout ও section-এর ধরন মানা, কিন্তু brand নাম বানানো (যেমন FixFlow, TripNest) — আসল কোম্পানির নাম/logo কপি নয়।
- [ ] **রঙ reference থেকে আলাদা** রাখতে হবে, আর আগের demo-গুলোর থেকেও আলাদা।
- [ ] Hero, services/features, pricing বা destinations, steps, FAQ, CTA, footer।
- [ ] Footer-এর copyright line-এ **credit বাধ্যতামূলক**: `Designed & developed by www.banglaai.io` (link সহ, `target="_blank"`)।
- [ ] Footer-এ social media **icon only** (নাম নয়), brand রঙের গোল circle-এ।
- [ ] Responsive: phone ও desktop — horizontal scroll নেই; phone-এ hamburger menu + নিচে sticky CTA bar।
- [ ] **Responsive check বাধ্যতামূলক — শুধু 390 আর 1366 নয়**: `python3 tools/responsive_check.py` চালিয়ে **320, 360, 390, 414, 768, 834, 1024, 1280, 1920** — ৯টা width-এ overflow scan (output খালি হতে হবে), তারপর 768 ও 1024-এ screenshot দেখে layout চোখে দেখা।
- [ ] Grid-এ `minmax(Npx,1fr)` কখনো একা নয় → `minmax(min(Npx,100%),1fr)` (না হলে 320px-এ card বাইরে যায়)।
- [ ] ৪টা item-এর grid-এ auto-fit নয় → নির্দিষ্ট `repeat(4)` → ≤980px `repeat(2)` → ≤520px ১টা (না হলে 768/1024-এ ৩+১ অনাথ card)। ৩টা item হলে `repeat(3)` → phone-এ ১টা।
- [ ] Decorative glow/blob (`right:-120px` ইত্যাদি) যে section-এ, সেই container-এ `position:relative; overflow:hidden` — body-র `overflow-x:hidden` যথেষ্ট নয় (mobile Safari-তে page পাশে সরে)।
- [ ] Form/popup **demo only**: submit করলে কোনো data পাঠানো হয় না, সরাসরি "Thank you, [নাম]!" popup।
- [ ] "Trusted by" brand logo দরকার হলে **বানানো নাম** (আসল কোম্পানির logo নয়) আর `IMAGE_PROMPTS.md`/notes-এ লিখে রাখা যে এগুলো sample।
- [ ] **Copyright**: reference-এ আসল সিনেমা/চরিত্র/brand (Marvel, Spider-Man, IMDb logo ইত্যাদি) থাকলে layout নেওয়া যাবে, কিন্তু content নিজের বানানো — fictional title, নিজের poster prompt, generic ★ rating badge।
- [ ] বানানো review/testimonial দেওয়া যাবে না। অজানা সংখ্যা/দাম `[ ]` placeholder বা "sample" লেখা।
- [ ] Photo না থাকলে SVG illustration দিয়ে hero/card বানানো — কিন্তু travel/lifestyle ধরনের page-এ illustration যথেষ্ট নয়; আগেই user-কে image prompt দেওয়ার প্রস্তাব করা।
- [ ] Publish করার আগে browser-এ test (desktop, mobile, sandboxed preview-তে popup)।

## 3. Bug থেকে শেখা (অবশ্যই মানতে হবে)

| সমস্যা | কারণ | সমাধান |
|---|---|---|
| Submit-এর পরে popup আসছিল না (preview window-তে) | Sandboxed iframe (`allow-forms` ছাড়া) form submit ব্লক করে | Submit button `type="button"` + `click` handler; form-এর `submit` শুধু `preventDefault` |
| ধন্যবাদ message form-এর নিচে সবসময় দেখাচ্ছিল | `.done{display:flex}` CSS `hidden` attribute-কে override করছিল | CSS-এ `[hidden]{display:none!important}` রাখতে হবে |
| "ধন্যবাদ, !" — নাম খালি | `form.name` input না, form-এর নিজের `name` attribute ফেরত দেয় | Input সবসময় `getElementById` দিয়ে পড়া |
| Popup আসছিল না যখন phone-এ "ddd" লেখা | Demo-তে strict validation submit আটকে দিচ্ছিল, error স্ক্রিনের বাইরে ছিল | Demo-তে validation নেই — সবসময় popup |
| Logo-তে "Fix Flow" / "Trip Nest" ফাঁক | `display:flex; gap` text node আর `<b>`-কে আলাদা item বানায় | Logo text `<span>`-এ wrap করা বা flex সরানো |
| কিছু heading serif font-এ দেখাচ্ছিল | `font-family:'Plus Jakarta Sans'` fallback ছাড়া | সবসময় fallback: `'Font',Inter,sans-serif` |
| Mobile-এ "Trusted by" logo row-এর উপরে বড় ফাঁক | `.hero .wrap` selector hero-র ভেতরের অন্য `.wrap`-কেও (brands strip) ধরে ফেলেছিল | Section-এর নিজের container-এ child selector: `.hero > .wrap` |
| Mobile sticky bar-এর button-এর লেখা দুই লাইনে ভেঙে যাচ্ছিল | লম্বা label ("Free Consultation") | ছোট label ("Book a Call") + `white-space:nowrap` |
| Form card-এ পাশাপাশি দুটো date ঘর card-এর বাইরে বেরিয়ে যাচ্ছিল | `1fr 1fr` grid-এ date input-এর নিজস্ব min-width | `grid-template-columns:minmax(0,1fr) minmax(0,1fr)` + `input[type=date]{min-width:0}` |
| Transparent (background কাটা) ছবির পেছনে placeholder-এর রেখা দেখা যাচ্ছিল | `.ph .pi` placeholder icon ছবির নিচে থেকেই যায়, transparent অংশ দিয়ে দেখা যায় | `.ph:has(img) .pi{display:none}` — ছবি থাকলে placeholder লুকানো |
| Hero-র লেখা mobile-এ ডানে কেটে যাচ্ছিল, desktop-এ logo-র সাথে align হচ্ছিল না | `display:flex; flex-direction:column` parent-এ `.wrap{margin:0 auto}` child shrink-to-content হয়ে যায় (রেল/carousel যত চওড়া তত চওড়া) | Flex column-এর ভেতরের `.wrap`-এ `width:100%` |
| Mobile-এ hero-র উপরের padding হারিয়ে লেখা fixed header-এর নিচে ঢুকে যাচ্ছিল | Media query-তে `.wrap{padding:0 18px}` shorthand আগের `padding-top`-কে মুছে দেয় | Media query-তে শুধু `padding-left/right` লেখা |
| Spec label-এ emoji (⚙ 👤 ❄) | দ্রুত লিখতে গিয়ে | সবসময় ছোট inline SVG icon — emoji নয় |
| Claude মাস্টারক্লাস সব width-এ ১২০px পাশে বাড়তি | Hero-র glow `right:-120px` main-এর বাইরে | `<main style="position:relative;overflow:hidden">` |
| 320px-এ card ৪px বাইরে (Claude, FixFlow, TripNest), BrightNest quote form ১px বাইরে | `minmax(300px,1fr)` + padding; flex-basis 440px form-এর min-content | `minmax(min(300px,100%),1fr)`; form-এ `min-width:0` |
| Tablet-এ ৩+১ অনাথ card (TripNest services, Claude "কাদের জন্য", Nexora process, Rydora features) | auto-fit width অনুযায়ী ৩ কলাম বানায় | নির্দিষ্ট 4→2→1 / 3→1 breakpoint |
| Demo-তে WhatsApp button দেখে user বিভ্রান্ত | Real-use flow demo-তে ঢুকিয়ে দেওয়া হয়েছিল | Demo-তে শুধু simple thank-you, extra step নয় |

### ছবি নিয়ে কাজ (workflow)
1. User-কে page-এর palette মিলিয়ে image prompt দেওয়া (`IMAGE_PROMPTS.md`) — file নাম + ratio সহ।
2. ছবি পেলে: `PIL` দিয়ে 1200px max, **WebP quality ~78** (প্রতিটা ~50–130 KB)।
3. Hero-তে মানুষের ছবি: plain background-এ চাওয়া → `rembg` (`isnet-general-use` model) দিয়ে background কেটে transparent WebP, `getbbox()` দিয়ে crop।
4. সব `<img>`-এ `alt`, `width/height`, card ছবিতে `loading="lazy"`।
5. **ছবির আগেই page বানানো যায়**: প্রতিটা ছবির জায়গা `.ph` container (branded gradient + icon) আর ভেতরে `<img src="img/x.webp" onerror="this.remove()">` — ছবি না থাকলে placeholder দেখায়, ছবি দিলে code না বদলেই বসে যায়।
6. People photo-তে uniform/রঙ page-এর palette মিলিয়ে prompt-এ লিখে দেওয়া (যেমন indigo apron + lemon gloves)।
7. **Full-width background hero-তে মানুষ থাকলে mobile-এ ছবিটা লেখার পেছনে না রেখে লেখার নিচে আলাদা block হিসেবে** (`flex-direction:column-reverse`), না হলে overlay-তে মুখ ঝাপসা হয়।
8. Gemini কখনো গোল frame-এর ছবি আগে থেকেই circle করে দেয় (কোণা সাদা) — তখন চারদিক থেকে ~3.5% crop করে বসানো, না হলে circle-এর কিনারায় সাদা রেখা আসে।
9. **যে ছবি এখনো আসেনি তার fallback chain**: backdrop না থাকলে poster ডানে (mask দিয়ে বামে মিলিয়ে), poster-ও না থাকলে gradient — `onerror`-এ একবার `src` বদলে (`data-f` flag), দ্বিতীয়বার fail হলে remove।
10. Gemini অনেক সময় poster-এর উপর নাম লিখে দেয় — তখন সেই movie-তে `titled:true` রেখে page-এর নিজের title overlay বন্ধ, যাতে নাম দুবার না দেখায়।
11. User কখনো অনেকগুলো ছবি **একটা collage-এ** পাঠায় (সাদা gutter সহ grid) — numpy দিয়ে সাদা column/row খুঁজে প্রতিটা tile আলাদা করে কাটা।
12. Cutout-এর জন্য চাওয়া ছবি যদি পুরো দৃশ্যসহ আসে, জোর করে background না কেটে layout বদলানো (যেমন hero-তে গোলাকার photo card) — দেখতে বেশি ভালো লাগে।
13. **Mobile-এ ভাসমান card যেন মুখ না ঢাকে** — 390px-এ screenshot নিয়ে check করে card-এর জায়গা বদলানো।

## 4. User-এর পছন্দ

- উত্তর Banglish-এ (technical শব্দ English-এ)।
- প্রতিবার user-এর English grammar আগে ঠিক করে দেখানো।
- রঙ বদলাতে বললে পুরনো version backup রাখা (যেমন `index-blue.html`)।
- প্রতিটা পরিবর্তন এই repo-তে push করা + এই file update করা।

## 5. Demo তালিকা

| Demo | Folder | Reference | রঙ | অবস্থা |
|---|---|---|---|---|
| Claude মাস্টারক্লাস (BanglaAI course) | `demos/claude-masterclass/` | নিজস্ব design (Design canvas থেকে) | Navy + orange (BanglaAI brand) | ✅ Approved ("Perfect") |
| FixFlow Plumbing | `demos/fixflow-plumbing/` | Plumbing service template | Teal + amber (blue backup: `index-blue.html`) | ✅ Approved ("perfect") |
| TripNest Travel | `demos/tripnest-travel/` | Travel agency hero (Jadoo-style) | Plum + coral + sand | ✅ আসল ছবি সহ, credit যোগ |
| BrightNest Cleaning | `demos/brightnest-cleaning/` | Cleaning service template (green) | Indigo + lemon | ✅ ৭টা আসল ছবি বসানো; শুধু `move.jpg` বাকি (placeholder) |
| Nexora Agency | `demos/nexora-agency/` | Dark digital-agency template (Canvix-style, teal) | Charcoal + electric lime, serif heading | ✅ ৪টা আসল ছবি বসানো |
| Rydora Car Rental | `demos/rydora-car-rental/` | Car rental template (violet + orange) | Crimson red + graphite | ✅ ৬ গাড়ি + about ছবি বসানো; hero-তে আপাতত সাদা Axio (cutout) — লাল SUV এলে বদলানো যাবে |
| Haventa Real Estate | `demos/haventa-real-estate/` | Builder/real-estate template (pastel teal) | Forest green + terracotta + cream, Poppins | ✅ hero, ৬ project (collage থেকে কাটা), about বসানো; শুধু `news-house` বাকি; ৯ width scan পাস |
| মধুবন F-commerce | `demos/modhubon-fcommerce/` | নিজস্ব (market demand list-এর #১) | Forest green + honey + cream, Hind Siliguri | ✅ ৮টা ছবি বসানো (WebP), order calculator ও popup টেস্ট পাস; ৯ width scan পাস |
| আরোগ্য ক্লিনিক | `demos/arogya-clinic/` | নিজস্ব (market demand list-এর #৩) | Royal navy + blue + coral, Anek Bangla heading + Hind Siliguri | ✅ ৭টা ছবি বসানো (WebP, মোট ~২৬০KB), booking popup টেস্ট পাস; ৯ width scan পাস |
| লাবণ্য বিউটি লাউঞ্জ | `demos/labonno-beauty/` | নিজস্ব (market demand list) | Plum + rose + rose-gold, Tiro Bangla (serif, italic accent) + Hind Siliguri | ✅ ৯টা ছবি বসানো (WebP, মোট ~৬২০KB), cart ও booking টেস্ট পাস; ৯ width scan পাস |
| Reelora Streaming | `demos/reelora-streaming/` | Movie streaming hero (Spider-Man reference — copyrighted, তাই fictional movies) | Midnight + magenta/violet, Bebas Neue titles | ✅ ৬টা poster বসানো (সব)। Backdrop ঐচ্ছিক — এখন poster-ই hero-তে দেখায় |
| BiteBari | `demos/bitebari-restaurant/` | লাল fast-food landing page | লাল + হলুদ (reference-এর মতো — user-এর পছন্দ) | ✅ শেষ — user: "perfect" |
| Toastiwala | `demos/toastiwala-sandwich/` | হলুদ sandwich landing page | হলুদ + charcoal + সবুজ (reference-এর রঙ) | ✅ শেষ — user: "perfect" |
| Sarathi Advisory | `demos/sarathi-consulting/` | Reference নেই — user বেছেছেন "Corporate / Consulting" | wine + champagne gold + ivory | ✅ শেষ — business website, ১৭ page, user: "perfect" |
| ক্লাসঘর Video learning | `classghor-learning/` | TeamHost (dark gaming dashboard) — শুধু layout-এর ভাব, design নিজস্ব | Paper #F5F3EE + ink #17182F + tangerine #CF4410 | ✅ শেষ — user: "perfect"; ৩৯ page + Admin (ভিডিও upload); ১১টা ছবি বসানো (hero, studio, ৪ instructor, python, fbmarketing, english, design, freelance); শুধু excel-এর ছবি বাকি |
| নকশিঘর F-commerce (artifact `136c3364`) | `nokshighor-fcommerce/` | Rang Bangladesh-এর cream layout (মাঝখানে script logo, Follow Us grid) | Cream #FAF5EC + teal #1F6E6E + কমলা #E2622B + বাদামি #5A3A26 | ✅ শেষ |
| রঙিলা F-commerce (artifact `cbb5e281`) | `rongila-fcommerce/` | Rang Bangladesh-ধাঁচের F-commerce পোশাকের দোকান | Teal #0C6F73 + কমলা #E8632A + Messenger নীল | ✅ শেষ |
| AUREN Leather (artifact `019ad3a1`) | `auren-leather/` | VELORA leather e-commerce (কালো header, full-bleed hero) | Charcoal #2B2A28 + caramel, Cormorant Garamond + Noto Sans Bengali + Plus Jakarta Sans | ✅ ২৯ page + Admin (Bespoke) + ২২টা ছবি বসানো (logo blur) |

## 6. Change log

### 2026-11-29
- Haventa: ছবি বসানো — ৬টা project একটা collage থেকে কেটে আলাদা; hero ছবি পুরো দৃশ্যসহ আসায় cutout না করে hero-তে ডানপাশে full-height photo card (mobile-এ লেখার নিচে)।
- Haventa Real Estate (নতুন): gradient hero card + email CTA + cutout house, "Everything should be this easy" ৩ ধাপ, ৬ project carousel (JS array, arrow), brokerage + stats placeholder, FAQ, newsletter; site-visit popup-এ project নাম। Explicit grid breakpoint (1020/900/640/420) — auto-fit ব্যবহার করা হয়নি।
- মধুবন F-commerce (নতুন): পুরো বাংলা single-product order page — package card-এর `data-pick` order form-এ package বেছে scroll করে; zone radio (৳৬০/৳১২০), qty stepper, `calc()` দিয়ে live total, ২ কেজিতে ফ্রি ডেলিভারি; দাম বাংলা সংখ্যায় (`bn()`/`tk()`); thank-you popup-এ order summary; mobile-এ কল/অর্ডার bar order section-এ গেলে লুকায়। `CONFIG`-এ phone/WhatsApp বসাতে হয়।
- Reelora: Sky Riders poster যোগ (`titled:true`) — ৬টা poster সম্পূর্ণ।
- **Responsive audit (সব ৭টা demo)**: ৯টা width-এ scan + tablet screenshot; glow overflow, 320px grid overflow, ৩+১ grid ঠিক করা; `tools/responsive_check.py` যোগ।
- Reelora: ৫টা poster বসানো (station/ashen/shadow-এ নাম ছবিতেই — `titled:true`); backdrop না থাকায় hero-তে poster ডানে mask-fade দিয়ে fallback।
- Reelora Streaming (নতুন): full-bleed hero, ৬টা fictional movie (JS array), poster rail-এ click করলে hero বদলায় + ৮ সেকেন্ডে auto-rotate (user click করলে বন্ধ), trailer popup, free-trial signup popup (plan preset), genres, top-5, plans, devices, FAQ। ছবি ছাড়া প্রতিটা movie নিজস্ব gradient poster দেখায়।
- Rydora: user-এর ছবি বসানো (৬ গাড়ি, about); hero-র লাল SUV আসেনি, তাই সাদা Axio rembg দিয়ে কেটে hero-তে; fleet card-এ `object-fit:cover` (ছবিতে নিজস্ব grey background)।
- Rydora Car Rental (নতুন): dark-red hero panel + hero booking form card, ৩ feature, why-us numbered points, filter tab সহ ৬ গাড়ির fleet (Sedan/SUV/Microbus/Luxury), 3 steps, CTA, FAQ; "View Details" চাপলে popup-এ সেই গাড়ির নাম; ৮টা image prompt (সব গাড়ি একই angle ও background)।
- Nexora: user-এর ৪টা ছবি বসানো (hero circle — আগে থেকে গোল ছিল, তাই inner crop; ৩টা portfolio)।
- Nexora Agency (নতুন): dark hero + circle photo + ঘুরন্ত dashed ring, fictional "Trusted by" brands, ৬ service card (hover-এ dark highlight), 4-step process, 3 portfolio card, pricing, FAQ, CTA, consultation popup; ৪টা image prompt।
- BrightNest: user-এর ৭টা ছবি বসানো (hero, home, office, deep, kitchen, bathroom, about); mobile-এ hero ছবি লেখার নিচে আলাদা block। `move.jpg` এখনো আসেনি।
- BrightNest Cleaning (নতুন): hero, service carousel (arrow button সহ), about, 3 steps, pricing, inline free-quote form + booking popup, FAQ; ছবির জন্য ৮টা prompt; ছবি ছাড়াই placeholder দিয়ে চলে। Floating button-এ WhatsApp icon না দিয়ে calendar icon, কারণ এটা booking খোলে।
- তিনটা demo-র footer-এ (FixFlow-এর blue backup সহ) "Designed & developed by www.banglaai.io" credit link যোগ; এখন থেকে প্রতিটা demo-তে বাধ্যতামূলক।
- TripNest: user-এর দেওয়া ৭টা Gemini ছবি বসানো — hero (background কাটা), ৬ destination, trip card; mobile-এ ভাসমান card মুখ ঢাকছিল → নিচে সরানো।
- TripNest: user SVG ছবি পছন্দ করেননি → `demos/tripnest-travel/IMAGE_PROMPTS.md`-এ ৭টা image prompt (hero + ৬ destination) যোগ; ছবি পেলে বসানো হবে।
- Repo set up: তিনটা demo, gallery `index.html`, `README.md`, এই `LEARNINGS.md`।
- Claude মাস্টারক্লাস: footer-এ brand রঙের social icon; Enroll popup form (demo only); popup bug fix (sandbox, hidden, নাম)।
- FixFlow Plumbing: প্রথম version blue → user-এর অনুরোধে teal + amber; font fallback fix।
- TripNest Travel: প্রথম version — hero, services, ৬ destination, steps, FAQ, subscribe, booking + Play Demo popup।


**F-commerce rule:** বাংলা order page-এ দাম, পরিমাণ সব বাংলা সংখ্যায়; "অর্ডার করতে কল করুন" + নম্বর hero, form ও footer-এ রাখতে হবে; COD কথাটা topbar ও summary-তে স্পষ্ট।
- মধুবন: Gemini থেকে ৯টা ছবি এসেছিল (২ কেজির ছবি duplicate) — ৮টা WebP করে বসানো; hero/collect 1200px, বাকি 800px, মোট ~৩৬০KB।
- মধুবন redesign (user: "concept okay, not looking good"): পুরো cream/flat ডিজাইন বাদ দিয়ে premium look — গাঢ় সবুজ hero + honeycomb hex pattern + honey glow, gold-ring গোল product ছবি, honey-drip SVG divider, trust card hero-র উপর overlap, hexagon icon, Noto Serif Bengali heading, dark package section, dark order summary card, honey CTA band। আগের version `/tmp`-এ ছিল, git history-তে আছে।

**Design rule:** F-commerce/product page শুধু হালকা এক রঙে বানালে 'সস্তা' লাগে — dark brand-color hero + গ্লো, serif display heading, overlap card আর section-গুলোর মধ্যে light/dark alternation দরকার।
- আরোগ্য ক্লিনিক (নতুন): navy hero + arch-shape ডাক্তার ছবি + floating chip, hero-র নিচে overlap করা quick booking bar, ৮ বিভাগ (JS array থেকে render, click করলে সেই বিভাগ preselect), ৪ ডাক্তার card (দিন/সময়/ফি), ৩ ধাপ, ৩ চেকআপ প্যাকেজ, টেলিমেডিসিন, ক্লিনিক সুবিধা, FAQ, ইমার্জেন্সি band। Booking dialog: বিভাগ বদলালে ডাক্তার list filter হয়, তারিখ min=আজ, সময় slot button (aria-pressed), confirm-এ সিরিয়াল নম্বর + summary। Stats `[ ]` placeholder। Mobile-এ ডাক্তার card horizontal (ছবি বামে) — নাহলে page অনেক লম্বা হয়ে যায়।

**Mobile rule:** ৪+ card-এর grid mobile-এ এক column-এ বড় ছবিসহ রাখলে page খুব লম্বা হয় — horizontal compact card বা ২ column ব্যবহার করুন।
- আরোগ্য: ৭টা ছবি বসানো; ডাক্তার ছবিতে `object-position:50% 18%` আর hero-তে `50% 25%` — যাতে crop হলেও মুখ না কাটে।
- লাবণ্য বিউটি (নতুন): plum hero + arch ছবি, offer ribbon (marquee, reduced-motion-এ বন্ধ), ৬ সার্ভিস photo card (click → সেই tab), ট্যাব করা দামের তালিকা (JS CATS array) প্রতিটিতে "+" — বাছাই করা সার্ভিস floating cart pill-এ আনুমানিক মোট দেখায়; ব্রাইডাল প্যাকেজ (একটাই রাখা হয়), কেন লাবণ্য, সময়সূচি, FAQ, CTA। Booking dialog-এ সার্ভিস chip (× দিয়ে বাদ), হোম সার্ভিস +৳৫০০, সময় slot। Mobile-এ cart দেখালে mbar ও FAB লুকায়।

**Bug:** `.svc span{display:none}` mobile-এ পুরো text wrapper (`span.tx`) লুকিয়ে ফেলেছিল — wrapper আর ভেতরের element একই tag হলে child selector (`.tx > span`) দিন।
**Bug:** translate দিয়ে লুকানো fixed element full-page screenshot-এ দেখা যায় — `:not(.show){visibility:hidden}` যোগ করুন।
- লাবণ্য: ৯টা ছবি বসানো। Makeup ছবির palette-এ একটা আসল brand-এর নাম লেখা ছিল — ছবির নিচের ৩০% crop করে বাদ দেওয়া হয়েছে।

**Image rule:** Gemini ছবিতে আসল brand-এর নাম/লোগো (palette, বোতল, সাইনবোর্ড) এলে crop বা blur করে সরিয়ে তারপর বসাতে হবে।

### 2026-11-30 — Process v2
- Workflow map v2: image prompt Plan-এ সরানো, Test-এ Lighthouse + contrast + আসল ফোন, Ship-এ GitHub Pages।
- নতুন: `templates/starter/index.html`, `tools/quality_check.py`, Real-use checklist (0.1), `.nojekyll`।
- quality_check-এ ধরা পড়া contrast সমস্যা ঠিক: মধুবন amber `#B8650A→#9A5208`, আরোগ্য coral `#FF6A55→#C2412F`, লাবণ্য rose `#D4567F→#B83A66` + eyebrow/logo gold `#8C5E44`; আরোগ্য quick-bar heading h3→h2; মধুবন call icon-এ aria-label। তিনটাই এখন Accessibility ১০০।

### 2026-11-30 — Process v2.1
- আগের ৮টা demo-তে quality_check চালানো; সব contrast ও heading সমস্যা ঠিক — এখন ১১টা demo-ই Accessibility ১০০, contrast ০।
- Workflow diagram v2.1: GitHub Pages ধাপ বাদ, Ship-এ "LEARNINGS + README + diagram update" বাধ্যতামূলক ধাপ; diagram এখন README-তেও।

### 2026-11-30 — ThemeKit (v2.2)
- নতুন: রঙ বদলানোর toggle — `templates/themekit/`, `tools/add_themekit.py`, `quality_check.py --themes`।
- Starter template আর মধুবনে লাগানো। মধুবনের সব hardcoded রঙ variable/`color-mix`-এ আনা; লাল `--red` একটু গাঢ় `#C4201A` (হালকা নীল custom রঙেও দাম পড়া যায়)।
- মধুবন preset: আসল, রয়্যাল, মেরুন, চকলেট, টিল, কালো-সোনা + নিজের রঙ — সব রঙে contrast ০, Accessibility ১০০।
- বাকি ১০টা demo-তে লাগানো বাকি (user-এর অনুমোদনের অপেক্ষায়)।

### 2026-11-30 — ThemeKit সব demo-তে (v2.3)
- User মধুবনের toggle দেখে "perfect" বলায় বাকি ১০টাতে লাগানো — প্রতিটার নিজস্ব ৬ preset (ছবির সাথে মিলিয়ে) + নিজের রঙ।
- নতুন tool `tools/themeify.py` (রঙ → variable); kit-এর `U.readable` এখন গাঢ় bg-তে হালকা করে।
- নতুন variable: `--card2` (মাস্টারক্লাস), `--on-orange` (FixFlow), `--lime-text`/`--on-lime` (Nexora), `--on-lemon` (BrightNest), `--mag-deep` (Reelora), `--gold-text` (লাবণ্য)।
- যাচাই: ৯ width scan, sandbox click test (১১/১১), Lighthouse Accessibility ১০০ (১১/১১), সব রঙে contrast ০, পুরনো version-এর সাথে pixel তুলনা।

### 2026-11-30 — Branding kit (v2.4)
- User-এর বাছাই: ১ (আপনার brand দিয়ে দেখুন), ২ (BanglaAI ribbon + WhatsApp CTA), ৩ (share ছবি), ৫ (logo + favicon), ৭ (Reels video — আগে একটা sample)।
- ThemeKit v2: ribbon + brand preview; বোতামের নাম "রঙ ও brand"।
- নতুন tool: `brand_assets.py`, `make_og.py`, `fontshim.py`; gallery thumbnail এখন og.jpg।
- যাচাই: ৯ width scan, contrast ০ (১১/১১), sandbox-এ ribbon + brand test (১১/১১), Lighthouse Accessibility/SEO ১০০।

### 2026-11-30 — Promo Reel sample (v3.0)
- মধুবন sample Reel (৩০s, music, voice ছাড়া) — `tools/reel/`; VO script user-কে দেওয়া হয়েছে।

### 2026-11-30 — Promo video বাদ (v3.0)
- User: এই project-এ promotional video লাগবে না। `tools/reel/` আর diagram-এর Reel ধাপ সরানো হয়েছে। Demo-র কাজ শেষ হয় artifact link + share ছবি (OG) দিয়ে।

### 2026-11-30 — Export fix (v3.0)
- Export করলে ছবি/brand কাজ করছিল না → `tools/standalone.py` + `dist/`; config-এ brand names ফেরত; artifact-এ এখন standalone version।
- User test: export করা file browser-এ খুলে ছবি + নাম/logo সব ঠিক — "perfect" ✅

### 2026-11-30 — TEST.md (v3.0)
- নতুন `TEST.md`: test command, প্রতিটা run-এর result (responsive ১১/১১, contrast ১৯৮/১৯৮, standalone ১১/১১, Lighthouse source বনাম dist) আর test থেকে শেখা। এখন থেকে প্রতি পরিবর্তনে update বাধ্যতামূলক।

### 2026-11-30 — WORKFLOW.md (v3.0)
- নতুন `WORKFLOW.md` = master playbook: Claude-কে দিয়ে শুরুর prompt, master diagram, ৫ phase, ধাপে ধাপে input/output, tool chain, repo map, decision chart, quality gate, কোন পরিবর্তনে কোন file update, brand নিয়ম, image prompt template, version history। লক্ষ্য: পরে এই repo অন্য Claude user-রা skill-এর মতো ব্যবহার করবে। প্রতি পরিবর্তনে update বাধ্যতামূলক।
- Master diagram GitHub-এ ভাঙা ছিল (Mermaid label-এ `[ ]`) → `#91;` `#93;` দিয়ে ঠিক; `docs/workflow.png` যোগ।
- User: WORKFLOW.md — "perfect" ✅

### 2026-11-30 — BiteBari Restaurant (১২ নম্বর demo)
- Reference: লাল fast-food landing page → fictional **BiteBari**, রঙ cocoa-brown + আগুন-কমলা + mustard (Rydora-র লাল থেকে আলাদা), font Baloo Da 2 + Hind Siliguri।
- Feature: ৬টা গোল ক্যাটাগরি (চাপলে মেনু filter), মেনু tab, ৯টা খাবার, **cart drawer** (পরিমাণ +/−, ৳৬০ ডেলিভারি, ৳১,০০০+ ফ্রি, browser-এ মনে রাখে), COD checkout → অর্ডার নম্বর popup, ৩টা কম্বো, টেবিল রিজার্ভেশন, ডেলিভারি এলাকা, মোবাইলে hamburger menu + নিচে "কার্ট · ৳মোট" bar।
- শেখা: CTA box-এর `.cta a{color:inherit}` dark button-এর লেখাও অদৃশ্য করেছিল → `.cta p a`-তে সীমিত। Toast লুকানো অবস্থায় full-page screenshot-এ দেখা যাচ্ছিল → `visibility:hidden`। Step-এর বড় decorative সংখ্যা contrast fail → `--accent-text` রঙ।
- `responsive_check.py` এখন demo নাম দিলে শুধু সেটাই চেক করে (`python3 tools/responsive_check.py bitebari-restaurant`)।
- ছবি: ৯টা এসেছে (hero, burger, beef-burger, pizza, chicken, wings, pasta, dessert, drinks); `combo` আর `dine` বাকি — placeholder দেখাচ্ছে।
- Fix: hero ছবি মেনু card-এ (JS template দিয়ে) standalone-এ আসছিল না → `standalone.py`: `img/${` থাকলে সব ছবি map-এ; test-এ খালি placeholder গোনা।
- BiteBari: শেষ ২টা ছবি (`combo`, `dine`) বসানো। Combo ছবির এক গ্লাসে "Cola" লেখা ছিল → গ্লাসের উপর নরম (feathered) blur, শক্ত চারকোনা blur নয় (চোখে পড়ে)।
- **User-এর সিদ্ধান্ত:** BiteBari-র রঙ reference-এর মতো **লাল + হলুদ** (`--dark #7A0F0B`, `--accent #FFB81C`, highlight লেখা লাল `#B3170F`)। "Reference থেকে আলাদা রঙ" নিয়মের চেয়ে user-এর স্পষ্ট পছন্দ আগে। আগের cocoa + কমলা এখন ThemeKit-এর "কোকো" preset। ThemeKit map-এ highlight লেখা এখন brand রঙ থেকে (`readable(brand)`)।
- User: BiteBari — "perfect" ✅

### 2026-11-30 — Toastiwala Sandwich (১৩ নম্বর demo)
- Reference: হলুদ sandwich landing page → fictional **Toastiwala**। BiteBari-তে user reference-এর রঙ চেয়েছিলেন, তাই এবার শুরু থেকেই reference-এর রঙ (হলুদ), font Atma + Hind Siliguri।
- BiteBari থেকে আলাদা feature: **sandwich builder** (রুটি/ফিলিং/extra/সাইজ chip → live দাম, পরিমাণ), **WhatsApp অর্ডার preview popup** (message আগে থেকে লেখা, তারপর wa.me), সপ্তাহের অফার **countdown** (বৃহস্পতিবার রাত ১১:৫৯), subscribe → popup।
- শেখা: হালকা brand রঙে (হলুদ) "dark-এর উপর brand রঙের লেখা" custom গাঢ় রঙে অদৃশ্য হয়ে যায় → আলাদা variable `--sun-text` = `readable(brand, dark)`; eyebrow-এর জন্য `--leaf-text` = `readable(accent, white)`। Hero-র সাদা highlight box-এর লেখা `--ink` (fixed গাঢ়)।
- শেখা: ছবিতে আসল brand (scooter/jacket-এ লেখা, হেলমেটের logo) → feathered blur, কাছ থেকে crop করে চেক।
- Duplicate ছবি `cmp` দিয়ে ধরা (chicken ছবি দুবার এসেছিল)।
- User: Toastiwala — "perfect" ✅

### 2026-12-01 — Sarathi Advisory, Business Consulting (১৪ নম্বর demo)
- Reference ছাড়া অনুরোধ ("business site") → একটা প্রশ্নে ধরন জানা হলো (Corporate / Consulting)। Reference না থাকলে রঙ নতুন: wine + gold (আগের ১৩টার কোনোটার সাথে মেলে না), font Noto Serif Bengali + Hind Siliguri (Tiro Bangla লাবণ্যতে আছে)।
- Feature: **Business Health Check** (৬ প্রশ্ন হ্যাঁ/না → conic-gradient ring score + "না"-গুলো থেকে সেবা সাজেশন → booking form-এ আগে থেকে লিখে দেয়), case study industry filter, **মাসিক/বাৎসরিক toggle** (বাৎসরিক = ১০ মাসের দাম), প্যাকেজ বাটন form-এ প্যাকেজের নাম বসায়, consultation booking popup।
- সততা: client logo = placeholder বাক্স, case study-তে "উদাহরণ", team নাম `[নাম]`, দাম "উদাহরণ হিসেবে" — কোনো বানানো review/সংখ্যা নেই।
- প্রথম চেষ্টাতেই contrast ১৮/১৮ — Toastiwala-র শেখা (`readable()` দিয়ে dark-এর উপর লেখার আলাদা variable) শুরু থেকেই config-এ রাখায়।
- Sarathi: ৯টা ছবি বসানো। আসল brand blur: hero-র laptop-এ Apple logo, factory ছবির সেলাই মেশিনে "JUKI" লেখা (৪ জায়গা)। শেখা: blur-এর জায়গা ঠিক করতে আগে crop করে দেখা — প্রথম চেষ্টায় ভুল জায়গায় blur পড়েছিল, crop check-এ ধরা পড়ল।

### 2026-12-01 — Sarathi → multi-page business website (v3.0)
- User: landing page নয়, business website — footer-এর প্রতিটা লিংক আলাদা page। ১৭ page: হোম, আমাদের কথা, টিম, সেবা + ৬টা সেবার page, Health Check, Case Study, প্যাকেজ (তুলনা টেবিল), FAQ (৮টা), যোগাযোগ (map জায়গা), গোপনীয়তা নীতি, শর্তাবলি।
- নতুন: `src/build.py`, ThemeKit `site` key, tool-গুলো multi-page। Diagram-এ "Business website হলে" শাখা।
- User: "perfect, কিছু content ফাঁকা — demo নাম দিয়ে ভরে দিন"। **নতুন নিয়ম:** demo-তে `[নাম]`, `[ঠিকানা]`, "Client logo ১"-এর মতো ফাঁকা জায়গা রাখা যাবে না — কাল্পনিক নাম/ঠিকানা/ইমেইল দিয়ে ভরা, আর পাশে ছোট করে "(demo)" / "কাল্পনিক" লেখা। Team: আরিফুর রহমান, নুসরাত জাহান FCA, তানভীর হাসান, সাবরিনা আক্তার; client wordmark: Kashful Textiles, Jhinuk Foods, Dheu Retail, Shalik IT, Nokshi Exports; ঠিকানা ধানমন্ডি; info@ / careers@sarathiadvisory.com। ফোন নম্বর placeholder (01XXX) থাকে — আসল কারো নম্বর যেন না হয়।

### 2026-12-01 — Admin panel + বাংলা/English toggle (v3.1)
- User-এর বাছাই: Owner panel — BiteBari, Toastiwala, Sarathi; ভাষা toggle — Sarathi business website।
- নতুন: `templates/admin/`, `tools/build_admin.py`, `templates/i18n/i18n.js`, `tools/i18n_extract.py`; standalone-এ admin.html; ThemeKit-এর মতো দুইটাই reusable।
- শেখা: টুকরো অনুবাদে heading-এর ক্রম ভুল → heading block; ইংরেজি লম্বা তাই EN-এ button wrap; admin status chip-এর রঙ `color-mix()` দিয়ে contrast ঠিক।

### 2026-12-01 — Admin panel v2: হিসাব (v3.2)
- User: "owner panel-এর বদলে admin panel লিখুন, খুব দুর্বল — লাভ, ক্ষতি, খরচ, payment history, মাসিক, বাৎসরিক হিসাব যোগ করুন"।
- নতুন page: ড্যাশবোর্ড (KPI + ১২ মাসের chart + লক্ষ্য/forecast + donut), পেমেন্ট হিস্টরি, খরচ, লাভ-ক্ষতি, মাসিক/বাৎসরিক (Quarter, প্রবৃদ্ধি, forecast)। পেমেন্ট/খরচ যোগ, বকেয়া পরিশোধ, লক্ষ্য বদল, CSV, Print/PDF।
- শেখা: হালকা রঙের status chip (হলুদ, ধূসর)-এ contrast fail → chip-এর লেখা `color-mix(var(--c) 60%, black)`।
- User: Admin panel v2 (হিসাবসহ) + বাংলা/English toggle — "perfect for now" ✅

### 2026-12-03 — Search fix: বাংলা + Banglish + English (v4.1)
- User: "search button is not working, make sure it works for Bangla, Banglish and English" → `search_patch.py` রঙিলা + নকশিঘরে; ৪৫টা query × ২ ভাষা × desktop/mobile test pass।
- User: নকশিঘর + search fix — "perfect" ✅ — নতুন F-commerce shop-এ এখন থেকে নকশিঘরের মতো বাংলা/Banglish/English search বাধ্যতামূলক।

### 2026-12-03 — নকশিঘর F-commerce (v4.0)
- User: Rang Bangladesh-এর নতুন screenshot + "now make this website" → নকশিঘর (২৭ page, Admin)। Plan-এ ২৪টা Gemini prompt, placeholder দিয়ে build, তারপর user-এর ২৪টা ছবি বসানো। রঙিলায় free-delivery বার্তার English অনুবাদ যোগ। Artifact `136c3364`।

### 2026-12-03 — রঙিলা F-commerce পোশাকের দোকান (v3.9)
- User: "now i will make ecommerce site for f commerce based business" + Rang Bangladesh screenshot → রঙিলা (২৭ page): কোড + Messenger/WhatsApp অর্ডার, অফার countdown, কম্বো, সাইজ চার্ট, অগ্রিম + COD, courier tracking; Admin-এ ঝুঁকিপূর্ণ গ্রাহক, manual অর্ডার, courier/CN edit, সাইজভিত্তিক stock v4। Artifact `cbb5e281`।
- User ১২টা full-size product ছবি পাঠালেন → সব product ছবি বদলানো (ঝাপসা contact-sheet ছবি বাদ)।
- User: রঙিলা — "perfect" ✅

### 2026-12-03 — Stock v4: e-commerce admin-এ পুরো স্টক ব্যবস্থাপনা (v3.8)
- User: "e-commerce admin panel আরও সমৃদ্ধ করুন, স্টক যোগের ব্যবস্থা নেই, প্রতিটা ব্যবসা আলাদা — আগে বিশ্লেষণ করে যোগ করুন" → Kaaru, Mrinmoy, AUREN (আর মধুবন)-এ stock v4 + website-এ live স্টক।
- User: Stock v4 — "perfect" ✅

### 2026-12-03 — AUREN চামড়ার ব্যাগ + জুতা e-commerce (v3.7)
- User: "yes do it" → একই payment logo Kaaru আর Mrinmoy-র footer-এও; footer-এ card logo থাকায় তিনটা shop-এর checkout-এ নতুন "Card (Visa / Mastercard)" option (card নম্বর নেওয়া হয় না — অর্ডারের পর payment link, demo)।
- User: "add footer" + bKash/Nagad/Visa/Mastercard logo → AUREN footer-এ লেখার badge-এর বদলে আসল payment logo (সাদা chip, ২৪px উঁচু), COD লেখা রাখা।
- User ২২টা ছবি পাঠালেন → বসানো, নকল brand লেখা blur, hero গাঢ় overlay + সাদা লেখা, mobile header ঠিক।
- User: VELORA leather e-commerce reference দিয়ে "make this ecommerce site" → AUREN, ২৯ page + Admin (Bespoke request + স্টক) + বাংলা/English; ২২টা Gemini prompt দেওয়া, ছবি আসার আগে placeholder।

### 2026-12-02 — Kaaru চামড়ার ব্যাগ e-commerce (v3.6)
- User: Kaaru (ছবি + Noto Sans Bengali / Cormorant Garamond / Plus Jakarta Sans) — "perfect" ✅
- User: সাদা luxury handbag reference দিয়ে "now make this type of e-commerce site" → ২৬ page shop + Admin (স্টক) + বাংলা/English; Gemini prompt দেওয়া হয়েছে, ছবি আসার আগে placeholder দিয়ে বানানো।

### 2026-12-02 — Admin panel v3 সব demo-তে (v3.5)
- User: "সব demo-তে admin panel দিন, আগেরগুলো বিশ্লেষণ করে আরও feature যোগ করুন" → ১১টা নতুন admin + engine v3 (গ্রাহক, স্টক, তারিখ filter, নোট, রসিদ)।
- User: Admin panel v3 সব demo-তে — "perfect" ✅

### 2026-12-02 — Mrinmoy crockery e-commerce (v3.4)
- User: crockery shop "All Products" reference দিয়ে "now make this type of e commerce site" → ২৫ page shop + cart/checkout/track + Admin + বাংলা/English; ২০টা Gemini ছবি বসানো।
- শেখা: hashchange, `inert` drawer, ThemeKit accent readable, shop-এর dist-এ base64 নয়।
- User: Mrinmoy (২৫ page shop + Admin + বাংলা/English) — "perfect" ✅

### 2026-12-02 — Prosar Consulting (v3.3)
- User: blue consulting reference দিয়ে "make this type of business site" → ২৩ page business website + Admin panel + বাংলা/English।
- শেখা: ThemeKit class নামের সংঘর্ষ (`.pill`); inline `style="grid-template-columns:…"` media query-কে আটকে দেয় → class দিয়ে; Admin feed-এর grid-এ `minmax(0,1fr)` না দিলে ৩২০px-এ overflow (সব demo-র admin-এ ঠিক করা)।
- User: Prosar Consulting (২৩ page + Admin + বাংলা/English) — "perfect" ✅
