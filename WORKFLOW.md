# WORKFLOW.md — BanglaAI landing page demo বানানোর পুরো workflow

> **এই file কার জন্য:** যে কেউ (মানুষ বা অন্য Claude user) এই repo দিয়ে একই মানের landing page demo বানাতে চান।
> এটা এই repo-র **"master playbook"**: diagram, ধাপ, চার্ট, command, gate আর নিয়ম সব এক জায়গায়।
> প্রতিটা পরিবর্তনের পরে এই file update হয় (নিয়ম §৯)।
>
> **Workflow version:** v4.5 · **শেষ update:** 2026-12-06

---

## সূচি

1. [Claude-কে দিয়ে শুরু করবেন কীভাবে](#১-claude-কে-দিয়ে-শুরু-করবেন-কীভাবে)
2. [Master workflow diagram](#২-master-workflow-diagram)
3. [এক নজরে: ৫টা phase](#৩-এক-নজরে-৫টা-phase)
4. [ধাপে ধাপে: input → কাজ → output](#৪-ধাপে-ধাপে-input--কাজ--output)
5. [Tool chain: কোন tool কখন](#৫-tool-chain-কোন-tool-কখন)
6. [Repo map](#৬-repo-map)
7. [Decision chart](#৭-decision-chart)
8. [Quality gates: pass না করলে publish নয়](#৮-quality-gates-pass-না-করলে-publish-নয়)
9. [কোন পরিবর্তনে কোন file update](#৯-কোন-পরিবর্তনে-কোন-file-update)
10. [Brand ও content-এর স্থায়ী নিয়ম](#১০-brand-ও-content-এর-স্থায়ী-নিয়ম)
11. [Image prompt template (Gemini)](#১১-image-prompt-template-gemini)
12. [Workflow version history](#১২-workflow-version-history)

---

## ১. Claude-কে দিয়ে শুরু করবেন কীভাবে

Repo-টা Claude-এর session-এ যোগ করে প্রথম message-এ এটা দিন:

```text
Read WORKFLOW.md, LEARNINGS.md and TEST.md in this repo and follow them exactly.
Build a new landing page demo for: <ব্যবসার ধরন, যেমন "Hajj–Umrah travel agency">.
Reference screenshot attached (optional).
Start with the Plan phase and give me the Gemini image prompts first.
```

Claude তখন:
1. Plan দেবে (fictional brand নাম, রঙ, section, feature) + Gemini image prompt।
2. আপনি ছবি বানাতে বানাতে Claude page build করবে।
3. Test চালাবে → artifact link দেবে → docs update করে push করবে।
4. আপনি ছবি পাঠালে বসিয়ে আবার test → republish।

---

## ২. Master workflow diagram

> এই diagram `README.md`, `LEARNINGS.md` আর এই file-এ **হুবহু এক**। একটায় বদলালে তিনটাতেই বদলাতে হবে।
> Mermaid না দেখালে (GitHub ছাড়া অন্য জায়গায়) ছবি: [`docs/workflow.png`](docs/workflow.png)। Diagram বদলালে ছবিও আবার বানাতে হবে:
> `mmdc -i diagram.mmd -o docs/workflow.png -w 1400 -b white`
> Mermaid label-এ `[` `]` সরাসরি লেখা যায় না; `#91;` `#93;` লিখতে হয়।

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

---

## ৩. এক নজরে: ৫টা phase

| Phase | কে করে | সময় (আনুমানিক) | শেষে যা পাওয়া যায় |
|---|---|---|---|
| **১. Plan** | Claude প্রস্তাব দেয়, User হ্যাঁ বলে | ১০–১৫ মিনিট | Brand নাম, রঙ, section তালিকা, `IMAGE_PROMPTS.md` |
| **২. Build** | Claude | ৩০–৬০ মিনিট | `demos/<নাম>/index.html` + ThemeKit + logo + OG + `dist/` |
| **৩. Test** | Claude (tool দিয়ে) | ১০–১৫ মিনিট | সব gate pass (§৮), `TEST.md`-এ result |
| **৪. Publish + Docs + Git** | Claude | ৫–১০ মিনিট | Artifact link, docs update, GitHub push |
| **৫. ছবি বসানো** | User ছবি দেয়, Claude বসায় | ২০–৩০ মিনিট | WebP ছবি, আবার test + republish |

```mermaid
flowchart LR
    P1[১. Plan] --> P2[২. Build] --> P3[৩. Test] --> P4[৪. Publish + Docs + Git]
    P1 -. image prompt .-> P5[৫. ছবি বসানো]
    P4 --> P5 --> P3
    P3 -. fail .-> P2
```

---

## ৪. ধাপে ধাপে: input → কাজ → output

### Phase ১ — Plan
| # | Input | কাজ | Output |
|---|---|---|---|
| 1.1 | Reference screenshot বা ব্যবসার ধরন | Layout আর section-এর ধরন বোঝা | Section তালিকা |
| 1.2 | — | **Fictional** brand নাম (আসল কোম্পানি নয়) | যেমন মধুবন, FixFlow, Haventa |
| 1.3 | আগের demo-গুলোর রঙ | নতুন palette + font (reference আর আগের demo থেকে আলাদা) | CSS variable তালিকা |
| 1.4 | ব্যবসার ধরন | মূল feature: order calculator / booking / cart / filter | Feature তালিকা |
| 1.5 | Section তালিকা | `IMAGE_PROMPTS.md` লেখা, user-কে Gemini prompt দেওয়া (§১১) | User ছবি বানাতে শুরু করে |

### Phase ২ — Build
| # | কাজ | Command / file |
|---|---|---|
| 2.1 | Starter কপি | `cp -r templates/starter demos/<নাম>` |
| 2.2 | Palette, font, section, feature লেখা | `demos/<নাম>/index.html` (single file: HTML+CSS+JS) |
| 2.3 | ছবির জায়গায় `.ph` placeholder + `<img onerror="this.remove()">` | ছবি না থাকলেও সুন্দর দেখায় |
| 2.4 | Form/popup: `type="button"` + click handler, শুধু thank-you popup | কোনো data কোথাও যায় না |
| 2.5 | CTA: "অর্ডার করতে কল করুন" + নম্বর, WhatsApp, social **icon only**, footer credit | §১০ |
| 2.6 | রঙ variable-এ আনা (পুরনো page হলে) | `python3 tools/themeify.py demos/<নাম>/index.html --vars=--x,--y --dry` |
| 2.7 | ThemeKit config (৫ preset + `demo` + `brand.names`) লিখে inject | `python3 tools/add_themekit.py demos/<নাম>/index.html demos/<নাম>/themekit.config.js` |
| 2.8 | Logo + favicon (`BRANDS`-এ entry দিয়ে) | `python3 tools/brand_assets.py` |
| 2.9 | Share ছবি + gallery thumbnail | `python3 tools/make_og.py <নাম>` |
| 2.10 | Export-proof single file | `python3 tools/standalone.py <নাম>` → `dist/<নাম>/index.html` |

### Phase ৩ — Test
বিস্তারিত command আর আগের result: [`TEST.md`](TEST.md)। Gate-এর তালিকা: §৮।

### Phase ৪ — Publish + Docs + Git
| # | কাজ |
|---|---|
| 4.1 | **`dist/<নাম>/index.html`** artifact-এ publish (source নয়, কারণ export করলে ছবি হারায়) |
| 4.2 | Root `index.html` gallery-তে card + `README.md`-তে row |
| 4.3 | `LEARNINGS.md`, `README.md`, `TEST.md`, `WORKFLOW.md` + diagram update (§৯) |
| 4.4 | `git commit` + `git push` (একই commit-এ সব docs) |

### Phase ৫ — ছবি বসানো
| # | কাজ |
|---|---|
| 5.1 | User-এর পাঠানো ছবি কোনটা কোন file-এর জন্য মিলানো; duplicate বাদ |
| 5.2 | ছবিতে আসল brand/logo থাকলে crop বা blur |
| 5.3 | PIL দিয়ে WebP, 800–1200px; `object-position` দিয়ে মুখ যেন না কাটে |
| 5.4 | `demos/<নাম>/img/`-এ রাখা → standalone আবার বানানো → test → republish → docs → push |

---

## ৫. Tool chain: কোন tool কখন

```mermaid
flowchart LR
    S[demos/নাম/index.html<br/>source] --> T1[themeify.py<br/>রঙ → variable]
    T1 --> T2[add_themekit.py<br/>রঙ panel + ribbon + brand]
    T2 --> T3[brand_assets.py<br/>logo.svg + favicon]
    T3 --> T4[make_og.py<br/>og.jpg + thumbnail]
    T4 --> T5[standalone.py<br/>dist/নাম/index.html]
    T5 --> Q1[responsive_check.py]
    T5 --> Q2[quality_check.py --themes]
    Q1 --> PUB[Artifact publish<br/>dist version]
    Q2 --> PUB
    F[fontshim.py] -. screenshot-এ সঠিক font .-> T4
    F -.-> Q2
```

| Tool | কাজ | কখন চালাবেন |
|---|---|---|
| `tools/themeify.py` | Hard-coded রঙকে CSS variable / `color-mix()`-এ বদলায় | পুরনো page-এ ThemeKit লাগানোর আগে |
| `tools/add_themekit.py` | `templates/themekit/themekit.html` + config page-এ বসায় (রঙ panel, BanglaAI ribbon, "আপনার brand দিয়ে দেখুন") | Config বা kit বদলালে **সব demo-তে আবার** |
| `tools/brand_assets.py` | প্রতিটা demo-র `logo.svg`, `logo-mark.svg`, inline favicon | নতুন demo বা logo বদলালে |
| `tools/make_og.py` | 1200×630 `og.jpg` (share preview + gallery thumbnail) | Design বদলালে |
| `tools/standalone.py` | সব ছবি base64 করে `dist/`-এ single file | **প্রতিবার publish-এর আগে** |
| `tools/responsive_check.py` | ৯টা width-এ overflow scan (`responsive_check.py <demo>` = শুধু একটা) | প্রতিবার |
| `tools/quality_check.py` | Lighthouse + WCAG contrast (`--themes` = সব রঙে) | প্রতিবার |
| `demos/<নাম>/src/build.py` | Business website-এর সব page একই header/footer/CSS দিয়ে বানায় + ThemeKit বসায় | Multi-page site-এ content বদলালে |
| `tools/build_admin.py` | `admin.config.js` থেকে Admin panel `admin.html` — অর্ডার + পেমেন্ট, খরচ, লাভ-ক্ষতি, মাসিক/বাৎসরিক (engine v2: `templates/admin/`; config-এর `finance` = demo হিসাব) | Order/booking/lead আছে এমন demo-তে; config বদলালে |
| `tools/i18n_extract.py` | Browser-এ render করে সব বাংলা লেখা → `src/i18n.en.json` (পুরনো অনুবাদ রাখে) | দুই ভাষার site-এ content বদলালে, তারপর `""` গুলো অনুবাদ |
| `templates/i18n/i18n.js` | বাংলা/English toggle kit — build.py নিজেই বসায় | — |
| `tools/fontshim.py` | Sandbox-এ Google Fonts block থাকলে local font দেয় | Screenshot/OG/test-এ (ভেতরে নিজেই ব্যবহার হয়) |

---

## ৬. Repo map

```mermaid
flowchart TD
    R[repo root] --> IDX[index.html<br/>gallery — সব demo-র card]
    R --> D[demos/]
    R --> DI[dist/<br/>export-proof single file — artifact-এ এটাই যায়]
    R --> TP[templates/]
    R --> TL[tools/]
    R --> DOC[docs: README · LEARNINGS · TEST · WORKFLOW]
    D --> D1[নাম/index.html — source]
    D --> D2[নাম/img/*.webp — ছবি]
    D --> D3[নাম/themekit.config.js — preset + brand নাম]
    D --> D4[নাম/logo.svg · logo-mark.svg · og.jpg]
    D --> D5[নাম/IMAGE_PROMPTS.md]
    TP --> TP1[starter/ — নতুন demo শুরুর template]
    TP --> TP2[themekit/themekit.html — রঙ + brand + ribbon kit]
```

| File | কী আছে | কে পড়বে |
|---|---|---|
| `README.md` | Demo তালিকা, link, সংক্ষেপে সব feature | সবাই, প্রথমে |
| `WORKFLOW.md` | এই file: পুরো process, chart, নিয়ম | যে নতুন demo বানাবে |
| `LEARNINGS.md` | Bug থেকে শেখা, checklist, change log | Build-এর সময় |
| `TEST.md` | Test command, প্রতিটা run-এর result, test থেকে শেখা | Test-এর সময় |

---

## ৭. Decision chart

### কোন version কোথায়?
```mermaid
flowchart TD
    Q{কী করবেন?} -->|Client-কে demo দেখানো / artifact / export / download| A[dist/নাম/index.html<br/>সব ছবি ভেতরে]
    Q -->|Client-এর আসল website hosting| B[demos/নাম/ source<br/>ছবি আলাদা file — দ্রুত load]
    Q -->|Edit / নতুন feature| C[demos/নাম/index.html edit করে<br/>তারপর standalone.py আবার]
```

### কখন user-কে জিজ্ঞেস করবেন, কখন নিজে করবেন?
| পরিস্থিতি | কী করবেন |
|---|---|
| ব্যবসার ধরন পরিষ্কার | নিজেই Plan দিয়ে শুরু, সাথে image prompt |
| "Business website" / "company website" চাইলে | **Multi-page** (`src/build.py`) — footer-এর প্রতিটা লিংক আলাদা page; শুধু "landing page" বললে এক page |
| ধরন অস্পষ্ট (যেমন শুধু "business site"), reference নেই | **একটা** প্রশ্ন — ৪টা option দিয়ে ধরন জানা; তারপর নতুন রঙ |
| Brand নাম / রঙ | নিজে প্রস্তাব দিন; user বদলাতে চাইলে বদলান |
| ছবি এখনো আসেনি | Placeholder দিয়ে build চালিয়ে যান, থামবেন না |
| Test fail | নিজে ঠিক করুন, user-কে শুধু ফল জানান |
| Public hosting / domain / খরচ আছে এমন কিছু | **আগে user-কে জিজ্ঞেস** |
| User "perfect" বললে | TEST.md + LEARNINGS-এ লিখে push |
| Client-কে "order কোথায় যায়" / ব্যবসার হিসাব দেখাতে চাইলে | Admin panel (`build_admin.py`) — config-এ `finance` দিন (দোকান = `retail`, সেবা = `invoice`); site-এর success popup-এ `admin.html#demo` লিংক; সংখ্যা বাস্তবসম্মত কিনা (margin, ক্ষতির মাস ২–৩টা) test-এ দেখুন |
| বিদেশি client / দুই ভাষা চাইলে | i18n kit — `i18n_extract.py` → অনুবাদ → build; দুই ভাষাতেই test |

---

## ৮. Quality gates: pass না করলে publish নয়

| Gate | Tool | Pass শর্ত |
|---|---|---|
| G1 Responsive | `responsive_check.py` | ৯টা width (320–1920), overflow ০ |
| G2 Contrast | `quality_check.py --all --no-lighthouse --themes` | আসল + ৫ preset + ৩ custom রঙে ০টা সমস্যা |
| G3 Lighthouse | `quality_check.py demos/<নাম>` | Accessibility / Best Practices / SEO ১০০ (sandbox-এ font block-এর জন্য BP ৯৬ চলবে) |
| G4 Click test | Playwright / sandbox | Popup, calculator, menu, form → thank-you |
| G5 Export-proof | `dist/` file **আলাদা খালি folder-এ** `file://` দিয়ে খোলা, পুরো scroll | খালি placeholder শুধু বাকি ছবির জন্য, brand নাম + logo বদলায়, ribbon একটা |
| G6 চোখে দেখা | Screenshot 1366 / 768 / 390 | Layout ঠিক, কিছু কাটা বা ঢাকা নেই |

Result সবসময় `TEST.md`-এ সবার উপরে লেখা হবে।

---

## ৯. কোন পরিবর্তনে কোন file update

**নিয়ম:** যেকোনো পরিবর্তনের পরে এই ৪টা file + diagram update করে **একই commit-এ** push।

| পরিবর্তন | README | LEARNINGS | TEST | WORKFLOW | Diagram |
|---|---|---|---|---|---|
| নতুন demo | ✅ row + link | ✅ demo তালিকা + change log | ✅ result | ✅ version history | দরকার হলে |
| Bug fix | দরকার হলে | ✅ "bug থেকে শেখা" | ✅ result + শেখা | process বদলালে | process বদলালে |
| নতুন tool / ধাপ | ✅ | ✅ | ✅ test command | ✅ §৪, §৫ | ✅ (তিন file-এ এক) |
| শুধু ছবি বসানো | — | ✅ change log | ✅ result | — | — |
| User "perfect" বললে | — | ✅ | ✅ user test | — | — |

---

## ১০. Brand ও content-এর স্থায়ী নিয়ম

**BanglaAI branding**
- Footer credit সবসময়: `Designed & developed by www.banglaai.io` (link)।
- উপরে BanglaAI demo ribbon: WhatsApp `01400-857305` + banglaai.io (ThemeKit নিজেই বসায়)।
- Order/CTA লেখা: **"অর্ডার করতে কল করুন"** + নম্বর।
- Social media: শুধু **icon** (আসল logo), platform-এর নাম লেখা নয়।

**Content**
- Brand নাম **fictional**। রঙ: **reference-এর রঙই রাখা** (user-এর পছন্দ — BiteBari লাল, Toastiwala হলুদ); তবে আগের কোনো demo-র সাথে হুবহু এক হলে font/accent দিয়ে আলাদা করা।
- আসল কোম্পানির নাম, logo, সিনেমা, চরিত্র নয়। Layout নেওয়া যায়, content নিজের।
- বানানো review বা testimonial নয়। **ফাঁকা `[ ]` রাখা নয়** — নাম, ঠিকানা, ইমেইল, client wordmark কাল্পনিক demo তথ্য দিয়ে ভরা, পাশে "(demo)"; ফোন নম্বর placeholder (01XXX)।
- Form demo only: কিছু পাঠায় না, শুধু thank-you popup।

**Technical**
- Single-file `index.html`, কোনো build step নেই; ছবি `img/`-এ WebP।
- Popup: `type="button"` + click (sandbox-এ form submit block থাকে); CSS-এ `[hidden]{display:none!important}`।
- Grid: `minmax(min(Npx,100%),1fr)`; decorative glow-এর section-এ `overflow:hidden`।
- এই project-এ **promo video / Reel লাগবে না** (user-এর সিদ্ধান্ত)।

---

## ১১. Image prompt template (Gemini)

Plan phase-এই `demos/<নাম>/IMAGE_PROMPTS.md`-এ লিখে user-কে দিন। প্রতিটা ছবির জন্য:

```text
File: img/<নাম>.webp   (মাপ: hero 1200×1200 / card 800×600 / portrait 800×1000)
Prompt: <বিষয়>, <ব্যবসার ধরন> in Bangladesh, <আলো/মুড>, <ক্যামেরা: close-up / wide>,
clean premium commercial photography, natural colors matching <palette>,
no text, no logo, no brand names, no watermark.
```

- আসল brand-এর বোতল/লেবেল/logo যেন না আসে ("plain unlabeled jar" ইত্যাদি লিখুন)।
- মানুষের মুখ থাকলে লিখুন এটা demo; real use-এ client-এর আসল ছবি লাগবে।
- User ছবি পাঠালে Phase ৫ অনুযায়ী বসান।

---

## ১২. Workflow version history

| Version | তারিখ | কী বদলালো |
|---|---|---|
| v4.10 | 2026-12-08 | কর্মী HR-এ **বাসা থেকে কাজ ট্র্যাকিং** (WFH আবেদন, GPS দূরত্ব, selfie, presence check, দিনের report, মানচিত্র মনিটর) আর **খরচ ফেরত** (বেতনের সাথে) — `07-remote.js`, DB v2। |
| v4.9 | 2026-12-08 | **কর্মী HR** — তৃতীয় software `software/kormi-hr/`: উদ্যোগের engine + HR module (হাজিরা, ছুটি, বাংলাদেশি payroll, নিয়োগ, রিভিউ, onboarding/exit, চিঠি, রিপোর্ট, self-service portal)। Test diagram-এ নতুন ধাপ: software হলে Playwright flow test (সব role × সব page)। |
| v4.8 | 2026-12-07 | **রঙের নিয়ম** (উদ্যোগ-এ user "perfect"): এক মূল রং + এক accent (amber, শুধু Pro/সতর্কতা) + শান্ত background + সাদা card; এক জায়গায় একটাই solid বোতাম। মজুদ → navy + blue। **Feature review:** উদ্যোগ-এ দিন শেষের ক্যাশ, warranty, পয়েন্ট ব্যবহার, অফার (Pro), কর্মীভিত্তিক বিক্রি; মজুদ-এ supplier দাম তুলনা, একসাথে দাম আপডেট, কম স্টক WhatsApp-এ। |
| v4.7 | 2026-12-06 | **উদ্যোগ Business OS** — দ্বিতীয় software `software/udyog-business-os/`: মজুদের engine + `06-biz.js` (POS, WhatsApp board, invoice ও বাকি, খরচ, ক্রেতা, subscription, সাহায্য), start আলাদা `09-start.js`-এ; reference-এর maroon/amber রং। |
| v4.6 | 2026-12-06 | **`software/` folder** — software project (inventory, POS, CRM…) আর root-এ না: dev-tools-এ `software/<নাম>/src`, main-এ `software/<নাম>/` → `demos.banglaai.io/software/<নাম>/`। `build-manifest.mjs` `software/`-ও scan করে (`folder: "software"`), পুরনো URL-এর জন্য `_redirects` 301। মজুদ সরানো হলো; responsive fix (phone-এ পণ্যের line card, dialog bar static, tablet grid)। |
| v4.5 | 2026-12-06 | **মজুদ নতুন design** — vivid indigo/violet gradient, SVG icon set + `iconize()` (emoji → icon), dark mode, পণ্যের grid view, dashboard-এ donut/সেরা ৫/গুদাম ring; software demo-তে emoji icon না ব্যবহার করা |
| v4.4 | 2026-12-06 | **Software demo ধরন** — মজুদ: website-এর বদলে single-page app (`src/js/*` → `build.py` → এক `index.html`), login + role, data localStorage, `t(bn,en)` দিয়ে দুই ভাষা, seed RNG দিয়ে ৯০ দিনের ইতিহাস |
| v4.3 | 2026-12-06 | **Admin LMS module** (`A.lms`) — শেখার analytics, renewal + WhatsApp, নোটিশ → website banner, coupon → Plans page, certificate; online course/subscription ব্যবসার demo-তে বাধ্যতামূলক |
| v4.2 | 2026-12-06 | **ক্লাসঘর** — video learning website (৩৯ page): admin engine-এ `A.content` ভিডিও লাইব্রেরি (video + ebook upload → IndexedDB → website-এ live); `make_media.py` দিয়ে demo MP4 + ebook/guideline PDF; Bangla font npm fontsource থেকে |
| v4.1 | 2026-12-03 | **Search fix** — F-commerce shop-এ header search `shop.html#q=` দিয়ে (sessionStorage নয়); বাংলা + Banglish + English + কোড মেলে (`search_patch.py`, `FOLD()`); নতুন shop-এ বাধ্যতামূলক |
| v4.0 | 2026-12-03 | **নকশিঘর** — দ্বিতীয় F-commerce (২৭ page): রঙিলার engine থেকে `nokshi_make.py`, cream layout + script logo + Follow Us grid, পহেলা বৈশাখ theme; F-commerce shop বানানোর নিয়ম: রঙিলা ভিত্তি |
| v3.9 | 2026-12-03 | **রঙিলা** — প্রথম F-commerce shop (২৭ page): পণ্যের কোড + Messenger/WhatsApp অর্ডার, অফার/কম্বো, অগ্রিম + COD, courier tracking; admin engine-এ `risk`, `edit`, `manual`, `notSold` |
| v3.8 | 2026-12-03 | **Stock v4** — e-commerce admin-এ পণ্য যোগ/দাম/লুকানো, সাইজ-ভিত্তিক স্টক, সেট = পিস, কাঁচামাল + বানানো (BOM), packaging প্রতি অর্ডারে, ফেরত/ভাঙা/গুনে ঠিক/সাইজ বদল, চলাচলের হিসাব, কেনার তালিকা; website-এ live স্টক; diagram-এর Admin node-এ "Shop হলে স্টক v4" |
| v3.7 | 2026-12-03 | **AUREN** — তৃতীয় e-commerce (ব্যাগ + জুতা, ২৯ page): Kaaru-র engine কপি; নতুন header/footer/home; **Bespoke form → Admin section**; Journal; card-এ দ্বিগুণ তারা বাদ; diagram-এর e-commerce শাখায় "bespoke/custom order form → Admin" |
| v3.6 | 2026-12-02 | **Kaaru** — দ্বিতীয় e-commerce (চামড়ার ব্যাগ, ২৬ page): Mrinmoy-র shop engine কপি করে data/home/style বদল; পণ্যপ্রতি মাপের দাম (`sa`); যত্নের নিয়ম page; diagram-এর e-commerce শাখায় "কপি → বদল" ধাপ |
| v3.5 | 2026-12-02 | **Admin panel v3, সব ১৬ demo-তে:** গ্রাহক page, স্টক page, তারিখ filter, নোট, রসিদ print, মাসের শুরুতে গত পুরো মাসের KPI; ১১টা নতুন admin (`tools/admin_setup/`); diagram-এ Admin এখন বাধ্যতামূলক ধাপ |
| v3.4 | 2026-12-02 | **Mrinmoy** — প্রথম e-commerce shop (২৫ page): shop filter, product variant, cart drawer, wishlist, checkout + coupon, অর্ডার ট্র্যাক ↔ Admin status; diagram-এ "E-commerce shop" শাখা; shop-এর dist = HTML + img/ |
| v3.3 | 2026-12-02 | **Prosar Consulting** (২৩ page, light/blue design): Growth Calculator, calendar booking + .ics, case detail page; i18n-এ `i18n.blocks.json`; admin feed overflow fix; ThemeKit ribbon-এর `.pill` class-এর সাথে নাম মিলে যাওয়ার শিক্ষা |
| v3.2 | 2026-12-01 | **Admin panel v2** (নাম Owner → Admin): পেমেন্ট হিস্টরি, খরচ, লাভ-ক্ষতি (P&L), মাসিক/বাৎসরিক হিসাব, লক্ষ্য + forecast, ২৪ মাসের demo ledger (`finance` config, retail / invoice) |
| v3.1 | 2026-12-01 | **Admin panel** (`build_admin.py`, BiteBari/Toastiwala/Sarathi) + **বাংলা/English toggle** (i18n kit, Sarathi); standalone-এ admin.html; diagram-এ দুইটা নতুন শাখা |
| v3.0 | 2026-12-01 | **Business website (multi-page)** শাখা: `src/build.py`, ThemeKit `site` key, tool-গুলো multi-page, প্রতিটা page আলাদা test |
| v2.9.3 | 2026-12-01 | ১৪ নম্বর demo Sarathi (reference ছাড়া); অস্পষ্ট অনুরোধে একটা প্রশ্নের নিয়ম |
| v2.9.2 | 2026-11-30 | ১৩ নম্বর demo Toastiwala; রঙের নিয়ম: reference-এর রঙ রাখা; হালকা brand রঙে `readable()` দিয়ে আলাদা text variable |
| v2.9.1 | 2026-11-30 | ১২ নম্বর demo BiteBari এই workflow মেনে বানানো; responsive_check-এ demo নাম দেওয়ার সুবিধা |
| v2.9 | 2026-11-30 | `WORKFLOW.md` তৈরি: পুরো diagram, phase, tool chain, repo map, decision chart, gate, update matrix |
| v2.8 | 2026-11-30 | `TEST.md`: test result + test থেকে শেখা |
| v2.7 | 2026-11-30 | `standalone.py` + `dist/`: export করলেও ছবি, নাম, logo কাজ করে |
| v2.6 | 2026-11-30 | Promo Reel ধাপ বাদ (user-এর সিদ্ধান্ত) |
| v2.4 | 2026-11-30 | Branding kit: ribbon, "আপনার brand দিয়ে দেখুন", logo + favicon, OG ছবি |
| v2.3 | 2026-11 | ThemeKit ১১টা demo-তে, themeify tool |
| v2.2 | 2026-11 | ThemeKit রঙ toggle |
| v2.0–2.1 | 2026-11 | Image prompt Plan phase-এ, starter template, quality tools |
