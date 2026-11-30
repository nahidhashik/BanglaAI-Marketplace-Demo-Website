# BanglaAI Marketplace — Demo Websites

Business promotion আর client showcase-এর জন্য demo landing page-এর সংগ্রহ। প্রতিটা demo একটা single-file `index.html` — কোনো build লাগে না, সরাসরি browser-এ খোলা যায় বা যেকোনো static hosting-এ (GitHub Pages, Netlify) চলে।

> ⚠️ এগুলো **demo only**। Form-এর data কোথাও জমা হয় না — submit করলে শুধু ধন্যবাদ popup দেখায়। Client পছন্দ করলে real-use version আলাদা করে বানানো হবে।

## Demos

| Demo | Path |
|---|---|
| Claude মাস্টারক্লাস — BanglaAI course | [`demos/claude-masterclass/`](demos/claude-masterclass/index.html) |
| FixFlow Plumbing — home service | [`demos/fixflow-plumbing/`](demos/fixflow-plumbing/index.html) |
| TripNest Travel — travel agency | [`demos/tripnest-travel/`](demos/tripnest-travel/index.html) |
| BrightNest Cleaning — cleaning service | [`demos/brightnest-cleaning/`](demos/brightnest-cleaning/index.html) |
| Nexora Agency — digital marketing agency | [`demos/nexora-agency/`](demos/nexora-agency/index.html) |
| Rydora Car Rental — car rental | [`demos/rydora-car-rental/`](demos/rydora-car-rental/index.html) |
| Reelora Streaming — movie streaming | [`demos/reelora-streaming/`](demos/reelora-streaming/index.html) |
| Haventa Real Estate — property / builder | [`demos/haventa-real-estate/`](demos/haventa-real-estate/index.html) |
| মধুবন — F-commerce single-product order page (বাংলা) | [`demos/modhubon-fcommerce/`](demos/modhubon-fcommerce/index.html) |
| আরোগ্য — Doctor / Clinic, অনলাইন সিরিয়াল (বাংলা) | [`demos/arogya-clinic/`](demos/arogya-clinic/index.html) |
| লাবণ্য — Beauty Parlor / Salon (বাংলা) | [`demos/labonno-beauty/`](demos/labonno-beauty/index.html) |

Root-এর `index.html` হলো সব demo-র একটা gallery page।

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

## Public showcase
GitHub Pages চালু থাকলে সব demo এক link-এ: https://nahidhashik.github.io/BanglaAI-Marketplace-Demo-Website/
(চালু করা: Settings → Pages → Deploy from a branch → `main` / root)

## নতুন demo শুরু করা
`templates/starter/index.html` কপি করে `demos/<নাম>/index.html` বানান — palette, CONFIG, popup, footer credit সব আগে থেকেই আছে।

## Quality check
```bash
python3 tools/responsive_check.py              # ৯টা width-এ overflow
npm i -g lighthouse                            # একবারই
python3 tools/quality_check.py demos/<নাম>      # Lighthouse + contrast (বা --all)
```
