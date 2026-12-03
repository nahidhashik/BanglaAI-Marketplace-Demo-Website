// AUREN admin panel — website-এর অর্ডার (checkout), যোগাযোগের বার্তা আর newsletter subscriber + পুরো হিসাব
window.ADMIN = {
  brand: "AUREN", prefix: "auren", site: "index.html",
  colors: { line: "#0F766E", p: "#2B2A28", p2: "#45433F", a: "#8A5530", onA: "#FFFFFF" },
  mark: '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 19 12 5l6 14"/><path d="M8.6 13.5h6.8"/></svg>',
  chart: { section: "orders", field: "itemsArr", title: "কোন পণ্য বেশি বিক্রি" },
  // স্টক: [পণ্য, শুরুর স্টক, সর্বনিম্ন সীমা] — website অর্ডারের itemsArr থেকে বিক্রি বাদ যায়
  stock: {
    section: "orders",
    field: "itemsArr",
    catalog: true,
    live: true,
    hint: "Workshop-এর স্টক — শুরুর স্টক + বানানো/কেনা মাল − website বিক্রি (বাতিল বাদে)। জুতার স্টক সাইজ ধরে; কোনো সাইজ শেষ হলে website-এ সেই সাইজ বন্ধ হয়ে যায়।",
    cats: [["women", "নারীদের ব্যাগ"], ["men", "পুরুষদের ব্যাগ"], ["acc", "Accessories"], ["shoes", "জুতা"]],
    exchange: true,
    expCat: "leather",
    matLabel: "কাঁচামাল ও packaging",
    newHint: "যেমন Monk strap জুতা",
    suppliers: ["হাজারীবাগ ট্যানারি (demo)", "সাভার চামড়া শিল্পনগরী (demo)", "চকবাজার hardware (demo)", "ভৈরব sole কারখানা (demo)"],
    dmgReasons: ["সেলাইয়ে ত্রুটি", "sole খুলে গেছে", "রঙে দাগ", "গুদামে নষ্ট"],
    retReasons: ["মাপ মেলেনি", "রং পছন্দ হয়নি", "অর্ডার বাতিল"],
    materials: [["Full-grain চামড়া", 600, 150, "বর্গফুট", 420, "leather"], ["Waxed চামড়া", 220, 60, "বর্গফুট", 480, "leather"], ["Cotton twill lining", 160, 40, "গজ", 180, "leather"], ["Brass hardware সেট", 300, 80, "সেট", 90, "leather"], ["Zipper", 150, 40, "পিস", 60, "leather"], ["চামড়ার sole", 70, 20, "জোড়া", 650, "leather"], ["রাবারের sole", 40, 15, "জোড়া", 420, "leather"], ["Elastic gusset", 18, 12, "জোড়া", 120, "leather"], ["মোমের সুতা", 30, 8, "রোল", 350, "leather"], ["Dust bag", 220, 60, "পিস", 45, "packaging"], ["জুতা/ব্যাগের বাক্স", 180, 50, "পিস", 70, "packaging"]],
    bom: {"Classic Briefcase": [["Full-grain চামড়া", 9], ["Cotton twill lining", 1.5], ["Brass hardware সেট", 1], ["Zipper", 2], ["মোমের সুতা", 0.25]], "Luna Crossbody": [["Full-grain চামড়া", 3], ["Cotton twill lining", 0.5], ["Brass hardware সেট", 1], ["মোমের সুতা", 0.1]], "চামড়ার Folio": [["Waxed চামড়া", 1.5], ["Zipper", 1], ["মোমের সুতা", 0.05]], "Signature Loafer": [["Full-grain চামড়া", 2.5], ["চামড়ার sole", 1], ["মোমের সুতা", 0.1]], "City Tote": [["Full-grain চামড়া", 7], ["Cotton twill lining", 1.2], ["Brass hardware সেট", 1], ["মোমের সুতা", 0.2]], "Chelsea Boot": [["Full-grain চামড়া", 3], ["রাবারের sole", 1], ["Elastic gusset", 1], ["মোমের সুতা", 0.1]], "Weekender Holdall": [["Waxed চামড়া", 14], ["Cotton twill lining", 2], ["Brass hardware সেট", 2], ["Zipper", 1], ["মোমের সুতা", 0.4]], "Mini Satchel": [["Full-grain চামড়া", 4], ["Cotton twill lining", 0.6], ["Brass hardware সেট", 1], ["মোমের সুতা", 0.12]], "Messenger ব্যাগ": [["Waxed চামড়া", 8], ["Cotton twill lining", 1.2], ["Brass hardware সেট", 1], ["মোমের সুতা", 0.2]], "Bifold ওয়ালেট": [["Full-grain চামড়া", 0.8], ["মোমের সুতা", 0.04]], "Derby জুতা": [["Full-grain চামড়া", 2.6], ["চামড়ার sole", 1], ["মোমের সুতা", 0.1]], "Travel Pouch": [["Full-grain চামড়া", 1.5], ["Cotton twill lining", 0.3], ["Zipper", 1], ["মোমের সুতা", 0.05]]},
    perOrder: [["Dust bag", 1], ["জুতা/ব্যাগের বাক্স", 1]],
    sectionUse: [{"section": "bespoke", "status": ["making", "done"], "use": [["Full-grain চামড়া", 6], ["Cotton twill lining", 1], ["Brass hardware সেট", 1], ["মোমের সুতা", 0.2]], "label": "Bespoke request \"বানানো চলছে\" হলে তার চামড়া আলাদা করে বাদ যায়"}],
    seedMv: [{"ago": 14000, "k": "m", "name": "Full-grain চামড়া", "type": "buy", "q": 250, "sup": "হাজারীবাগ ট্যানারি (demo)", "cost": 105000, "note": "Invoice HT-2231"}, {"ago": 12500, "name": "Signature Loafer", "v": "৪২", "type": "make", "q": 6, "note": "ব্যাচ #১৮"}, {"ago": 11000, "name": "Classic Briefcase", "v": "১৪ ইঞ্চি", "type": "make", "q": 4, "note": "ব্যাচ #১৯"}, {"ago": 8600, "k": "m", "name": "চামড়ার sole", "type": "buy", "q": 40, "sup": "ভৈরব sole কারখানা (demo)", "cost": 26000}, {"ago": 6100, "name": "Chelsea Boot", "v": "৪৩", "type": "dmg", "q": -1, "note": "sole খুলে গেছে"}, {"ago": 4000, "name": "City Tote", "type": "ret", "q": 1, "note": "রং পছন্দ হয়নি · AU-04417"}, {"ago": 1800, "name": "Signature Loafer", "v": "৪১", "type": "xch", "q": 1, "note": "ফেরত এল"}, {"ago": 1800, "name": "Signature Loafer", "v": "৪২", "type": "xch", "q": -1, "note": "বদলে দেওয়া হলো"}],
    items: [
      {"id": "briefcase", "name": "Classic Briefcase", "cat": "men", "price": 14500, "cost": 6520, "min": 6, "unit": "পিস", "vars": [["১৪ ইঞ্চি", 14], ["১৬ ইঞ্চি", 10]]},
      {"id": "luna", "name": "Luna Crossbody", "cat": "women", "price": 8900, "cost": 4000, "min": 8, "unit": "পিস", "start": 30},
      {"id": "folio", "name": "চামড়ার Folio", "cat": "acc", "price": 3500, "cost": 1580, "min": 10, "unit": "পিস", "start": 40},
      {"id": "loafer", "name": "Signature Loafer", "cat": "shoes", "price": 7800, "cost": 3510, "min": 10, "unit": "জোড়া", "vars": [["৪০", 5], ["৪১", 8], ["৪২", 10], ["৪৩", 8], ["৪৪", 5]]},
      {"id": "tote", "name": "City Tote", "cat": "women", "price": 9800, "cost": 4410, "min": 6, "unit": "পিস", "start": 26},
      {"id": "chelsea", "name": "Chelsea Boot", "cat": "shoes", "price": 11500, "cost": 5180, "min": 6, "unit": "জোড়া", "vars": [["৪০", 2], ["৪১", 4], ["৪২", 5], ["৪৩", 4], ["৪৪", 3]]},
      {"id": "holdall", "name": "Weekender Holdall", "cat": "men", "price": 15800, "cost": 7110, "min": 4, "unit": "পিস", "start": 12},
      {"id": "satchel", "name": "Mini Satchel", "cat": "women", "price": 7200, "cost": 3240, "min": 6, "unit": "পিস", "start": 22},
      {"id": "messenger", "name": "Messenger ব্যাগ", "cat": "men", "price": 10500, "cost": 4720, "min": 5, "unit": "পিস", "start": 18},
      {"id": "wallet", "name": "Bifold ওয়ালেট", "cat": "acc", "price": 2800, "cost": 1260, "min": 15, "unit": "পিস", "start": 70},
      {"id": "derby", "name": "Derby জুতা", "cat": "shoes", "price": 9200, "cost": 4140, "min": 6, "unit": "জোড়া", "vars": [["৪০", 0], ["৪১", 0], ["৪২", 0], ["৪৩", 0], ["৪৪", 0]]},
      {"id": "pouch", "name": "Travel Pouch", "cat": "acc", "price": 2400, "cost": 1080, "min": 10, "unit": "পিস", "start": 40}
    ] },
  finance: {
    mode: "retail", months: 24, base: 2200000, growth: 0.022, inflation: 0.004, target: 3200000, avgOrder: 9500,
    // ঈদ আর বিয়ের মৌসুমে (শীত) বিক্রি বেশি; বর্ষায় কম
    season: [1.15, 1.05, 0.95, 1.3, 0.95, 1.15, 0.75, 0.8, 0.9, 1.0, 1.15, 1.35],
    week: [1, 0.95, 0.95, 1, 1.05, 1.25, 1.2],
    dayLabel: "Website + showroom", revName: "ব্যাগ ও চামড়াজাত পণ্য বিক্রি", cogsName: "চামড়া, hardware ও কারিগরের মজুরি", unit: "অর্ডার",
    payHint: "Cash on Delivery (courier থেকে), bKash, Nagad আর showroom-এর বিক্রি — প্রতিদিনের সব টাকা এক জায়গায়।",
    expHint: "চামড়া, কারিগরের মজুরি, packaging, courier, বিজ্ঞাপন, ভাড়া — প্রতিটা খরচ লিখুন, লাভ-ক্ষতি নিজে থেকে হিসাব হবে।",
    methods: [["cod", "Cash on Delivery", 0.5], ["bkash", "bKash", 0.28], ["nagad", "Nagad", 0.12], ["card", "Showroom (কার্ড/ক্যাশ)", 0.1], ["bank", "ব্যাংক ট্রান্সফার", 0]],
    refundRate: 0.15, refundWhy: ["রং পছন্দ হয়নি", "মাপ মেলেনি", "অর্ডার বাতিল"],
    cats: [["leather", "চামড়া ও hardware কেনা", "#B45309", 1], ["craft", "কারিগরের মজুরি", "#92400E", 1], ["packaging", "Dust bag ও উপহারের বাক্স", "#CA8A04", 1], ["courier", "Courier চার্জ", "#7C3AED", 1], ["salary", "স্টাফ বেতন", "#1B1917"], ["rent", "Atelier ও showroom ভাড়া", "#1D4ED8"], ["marketing", "Facebook / Instagram বিজ্ঞাপন", "#DB2777"], ["utility", "বিদ্যুৎ, ইন্টারনেট", "#0E7490"], ["other", "অন্যান্য", "#9CA3AF"]],
    fixed: [["salary", 210000, 28, "৯ জন স্টাফের বেতন (বিক্রি, অফিস)"], ["rent", 110000, 5, "Workshop (হাজারীবাগ) + showroom (ধানমন্ডি) ভাড়া"], ["utility", 12000, 10, "বিদ্যুৎ + ইন্টারনেট বিল"], ["other", 8000, 20, "Website, SMS, অন্যান্য"]],
    variable: [["leather", 0.24, "ট্যানারি থেকে চামড়া, brass hardware", 14], ["craft", 0.18, "কারিগরদের সাপ্তাহিক মজুরি", 7], ["packaging", 0.03, "Dust bag, বাক্স, কার্ড", 14], ["courier", 0.06, "Courier চার্জ (ঢাকা + বাইরে)", 7], ["marketing", 0.08, "Facebook / Instagram বিজ্ঞাপন", 7]],
    oneOff: [[9, "other", 180000, "নতুন সেলাই মেশিন ও edge-paint টেবিল"], [20, "marketing", 90000, "শীতের collection photoshoot"]],
    source: { section: "orders", amount: "total", paid: ["done"], due: ["new", "confirmed", "packed", "shipped"], method: "cod" }
  },
  sections: [
    { id: "orders", key: "auren-admin:orders", prefix: "AU", emoji: "🛍️", label: "অর্ডার", kpiLabel: "আজকের অর্ডার", title: "name", amount: "total", amountLabel: "আজকের অর্ডারের মূল্য", cancel: "cancel",
      hint: "Website-এর checkout থেকে আসা অর্ডার — কল করে নিশ্চিত করুন, প্যাক করুন, courier-এ দিন। Status বদলালে ক্রেতার tracking page-এও বদলায়।",
      statuses: [["new", "নতুন", "#1D4ED8"], ["confirmed", "নিশ্চিত", "#B45309"], ["packed", "প্যাক হয়েছে", "#7C3AED"], ["shipped", "পথে", "#0E7490"], ["done", "ডেলিভারি হয়েছে", "#15803D"], ["cancel", "বাতিল", "#6B7280"]],
      cols: [["id", "নং", ""], ["name", "ক্রেতা", ""], ["items", "পণ্য", "", 1], ["area", "এলাকা", "", 1], ["total", "মোট", "money"], ["pay", "Payment", "", 1]],
      detail: [["name", "ক্রেতা"], ["phone", "ফোন"], ["area", "এলাকা"], ["address", "ঠিকানা"], ["items", "পণ্য"], ["sub", "পণ্যের দাম", "money"], ["disc", "ছাড়", "money"], ["ship", "ডেলিভারি", "money"], ["total", "মোট", "money"], ["pay", "Payment"], ["coupon", "Coupon"], ["note", "নির্দেশনা"]],
      seed: [
        { ago: 18, status: "new", name: "রুবিনা ইয়াসমিন", phone: "01712000001", area: "ঢাকার ভেতরে", address: "বাড়ি ৪, রোড ২, মোহাম্মদপুর", items: "Classic Briefcase (Cognac) ×1", itemsArr: [["Classic Briefcase", 1]], sub: 14500, disc: 2175, ship: 0, total: 12325, pay: "bKash", coupon: "AUREN15" },
        { ago: 95, status: "confirmed", name: "আসিফ মাহমুদ", phone: "01712000002", area: "ঢাকার বাইরে", address: "কাজীপাড়া, রাজশাহী", items: "Bifold ওয়ালেট (Black) ×1, Signature Loafer (৪২) ×1", itemsArr: [["Bifold ওয়ালেট", 1], ["Signature Loafer", 1]], sub: 10600, disc: 1000, ship: 0, total: 9600, pay: "Cash on Delivery", coupon: "SAVE1000" },
        { ago: 380, status: "packed", name: "শারমিন আক্তার", phone: "01712000003", area: "ঢাকার ভেতরে", address: "সেক্টর ৭, উত্তরা", items: "Luna Crossbody (Tan) ×1", itemsArr: [["Luna Crossbody", 1]], sub: 8900, disc: 0, ship: 0, total: 8900, pay: "Nagad", coupon: "—" },
        { ago: 1500, status: "shipped", name: "রুবিনা ইয়াসমিন", phone: "01712000001", area: "ঢাকার বাইরে", address: "আগ্রাবাদ, চট্টগ্রাম", items: "চামড়ার Folio (Olive) ×2", itemsArr: [["চামড়ার Folio", 2]], sub: 7000, disc: 0, ship: 0, total: 7000, pay: "Cash on Delivery", coupon: "—" },
        { ago: 2900, status: "done", name: "ফারিহা চৌধুরী", phone: "01712000005", area: "ঢাকার ভেতরে", address: "গুলশান-১", items: "Messenger ব্যাগ (Dark Brown) ×1", itemsArr: [["Messenger ব্যাগ", 1]], sub: 10500, disc: 0, ship: 0, total: 10500, pay: "bKash", coupon: "—" },
        { ago: 4300, status: "done", name: "আসিফ মাহমুদ", phone: "01712000002", area: "ঢাকার বাইরে", address: "জিন্দাবাজার, সিলেট", items: "City Tote (Black) ×1", itemsArr: [["City Tote", 1]], sub: 9800, disc: 0, ship: 0, total: 9800, pay: "Cash on Delivery", coupon: "—" },
        { ago: 6100, status: "cancel", name: "তাহসিন আলম", phone: "01712000007", area: "ঢাকার ভেতরে", address: "মিরপুর-১০", items: "Weekender Holdall (Tan) ×1", itemsArr: [["Weekender Holdall", 1]], sub: 15800, disc: 0, ship: 0, total: 15800, pay: "Cash on Delivery", coupon: "—" }
      ] },
    { id: "bespoke", key: "auren-admin:bespoke", prefix: "BS", emoji: "📐", label: "Bespoke request", kpiLabel: "আজকের bespoke request", title: "name",
      hint: "Bespoke page-এর request — কল করে মাপ নিন, নকশা ঠিক হলে অগ্রিম নিয়ে \"বানানো চলছে\"।",
      statuses: [["new", "নতুন", "#1D4ED8"], ["call", "মাপ নেওয়া হয়েছে", "#B45309"], ["making", "বানানো চলছে", "#7C3AED"], ["done", "ডেলিভারি হয়েছে", "#15803D"], ["lost", "বাদ", "#6B7280"]],
      cols: [["id", "নং", ""], ["name", "নাম", ""], ["kind", "কী", ""], ["leather", "চামড়া", "", 1], ["budget", "বাজেট", ""], ["t", "সময়", "time", 1]],
      detail: [["name", "নাম"], ["phone", "ফোন"], ["kind", "কী বানাতে চান"], ["leather", "চামড়া"], ["color", "রং"], ["budget", "বাজেট"], ["note", "বিস্তারিত"]],
      seed: [
        { ago: 40, status: "new", name: "রাশেদ আহমেদ", phone: "01713000001", kind: "Briefcase / অফিস ব্যাগ", leather: "Full-grain (মসৃণ)", color: "Cognac", budget: "৳১৫,০০০ – ২৫,০০০", note: "১৬″ ল্যাপটপ, অক্ষর: R.A." },
        { ago: 900, status: "call", name: "সামিয়া হক", phone: "01713000002", kind: "জুতা (মাপে)", leather: "Full-grain (মসৃণ)", color: "Dark Brown", budget: "৳১০,০০০ – ১৫,০০০", note: "Loafer, সাইজ ৩৯.৫ — মাঝামাঝি" },
        { ago: 4300, status: "making", name: "তাহমিদ রহমান", phone: "01713000003", kind: "ভ্রমণের ব্যাগ", leather: "Waxed (রুক্ষ, পুরনো ধাঁচ)", color: "Tan", budget: "৳২৫,০০০+", note: "হানিমুনের আগে লাগবে, ২০ ডিসেম্বর" }
      ] },
    { id: "msgs", key: "auren-admin:msgs", prefix: "MS", emoji: "💬", label: "ক্রেতার বার্তা", kpiLabel: "আজকের বার্তা", title: "name",
      hint: "যোগাযোগ page-এর বার্তা — নাম খোদাই, মেরামত আর corporate gift-এর প্রশ্ন।",
      statuses: [["new", "নতুন", "#1D4ED8"], ["replied", "উত্তর দেওয়া হয়েছে", "#15803D"]],
      cols: [["id", "নং", ""], ["name", "নাম", ""], ["topic", "বিষয়", ""], ["msg", "বার্তা", "", 1], ["t", "সময়", "time", 1]],
      detail: [["name", "নাম"], ["phone", "ফোন"], ["topic", "বিষয়"], ["msg", "বার্তা"]],
      seed: [
        { ago: 70, status: "new", name: "কামরুন নাহার", phone: "01812000001", topic: "Corporate / বিয়ের উপহার", msg: "অফিসের ৬০ জনের জন্য মগ gift set চাই — নাম লেখা যাবে?" },
        { ago: 1900, status: "replied", name: "রাশেদ খান", phone: "01812000002", topic: "ফেরত বা বদল", msg: "একটা প্লেটে চিড় — বদলাতে চাই।" }
      ] },
    { id: "subs", key: "auren-admin:subs", prefix: "NL", emoji: "✉️", label: "Newsletter subscriber", kpiLabel: "আজকের subscriber", title: "email",
      hint: "Footer-এর newsletter form থেকে — নতুন collection-এর ইমেইল তালিকা।",
      statuses: [["new", "Active", "#15803D"], ["unsub", "Unsubscribed", "#6B7280"]],
      cols: [["id", "নং", ""], ["email", "ইমেইল", ""], ["t", "সময়", "time"]],
      detail: [["email", "ইমেইল"]],
      seed: [{ ago: 300, status: "new", email: "nadia@example.com" }, { ago: 5000, status: "new", email: "tanvir@example.com" }] }
  ]
};
