// Kaaru admin panel — website-এর অর্ডার (checkout), যোগাযোগের বার্তা আর newsletter subscriber + পুরো হিসাব
window.ADMIN = {
  brand: "Kaaru", prefix: "kaaru", site: "index.html",
  colors: { line: "#0F766E", p: "#1B1917", p2: "#3B342D", a: "#8A5530", onA: "#FFFFFF" },
  mark: '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 9h14l-1.2 10.2a1.5 1.5 0 0 1-1.5 1.3H7.7a1.5 1.5 0 0 1-1.5-1.3z"/><path d="M8.5 9V7.5a3.5 3.5 0 0 1 7 0V9"/><path d="M9.5 13.5c1.6 1 3.4 1 5 0"/></svg>',
  chart: { section: "orders", field: "itemsArr", title: "কোন পণ্য বেশি বিক্রি" },
  // স্টক: [পণ্য, শুরুর স্টক, সর্বনিম্ন সীমা] — website অর্ডারের itemsArr থেকে বিক্রি বাদ যায়
  stock: {
    section: "orders",
    field: "itemsArr",
    catalog: true,
    live: true,
    hint: "Atelier-এর স্টক — শুরুর স্টক + বানানো/কেনা মাল − website বিক্রি (বাতিল বাদে)। কম হলে \"⋯ → বানানো হয়েছে\" দিয়ে নতুন ব্যাচ তুলুন, চামড়া নিজে থেকে বাদ যাবে।",
    cats: [["tote", "Tote ও বড় ব্যাগ"], ["shoulder", "কাঁধের ব্যাগ"], ["cross", "Crossbody ও Mini"], ["evening", "পার্টি ও Clutch"], ["work", "কাজ ও ভ্রমণ"], ["small", "ওয়ালেট ও ছোট জিনিস"]],
    exchange: true,
    expCat: "leather",
    matLabel: "কাঁচামাল ও packaging",
    newHint: "যেমন Saddle ব্যাগ",
    suppliers: ["হাজারীবাগ ট্যানারি (demo)", "সাভার চামড়া শিল্পনগরী (demo)", "চকবাজার hardware (demo)"],
    dmgReasons: ["সেলাইয়ে ত্রুটি", "রঙে দাগ", "গুদামে নষ্ট"],
    retReasons: ["রং পছন্দ হয়নি", "মাপ মেলেনি", "অর্ডার বাতিল"],
    materials: [["Full-grain চামড়া", 520, 150, "বর্গফুট", 420, "leather"], ["Cotton twill lining", 140, 40, "গজ", 180, "leather"], ["Brass hardware সেট", 260, 70, "সেট", 90, "leather"], ["Zipper", 160, 40, "পিস", 60, "leather"], ["মোমের সুতা", 24, 8, "রোল", 350, "leather"], ["Dust bag", 210, 60, "পিস", 45, "packaging"], ["উপহারের বাক্স", 90, 50, "পিস", 70, "packaging"]],
    bom: {"Everyday চামড়ার Tote": [["Full-grain চামড়া", 7], ["Cotton twill lining", 1.2], ["Brass hardware সেট", 1], ["মোমের সুতা", 0.2]], "Crescent কাঁধের ব্যাগ": [["Full-grain চামড়া", 5], ["Cotton twill lining", 0.8], ["Brass hardware সেট", 1], ["Zipper", 1], ["মোমের সুতা", 0.15]], "Mini Crossbody ব্যাগ": [["Full-grain চামড়া", 3], ["Cotton twill lining", 0.5], ["Brass hardware সেট", 1], ["Zipper", 1], ["মোমের সুতা", 0.1]], "Drawstring Bucket ব্যাগ": [["Full-grain চামড়া", 5], ["Cotton twill lining", 0.8], ["Brass hardware সেট", 1], ["মোমের সুতা", 0.15]], "Evening Clutch": [["Full-grain চামড়া", 2], ["Cotton twill lining", 0.4], ["Brass hardware সেট", 1], ["মোমের সুতা", 0.1]], "City চামড়ার Backpack": [["Full-grain চামড়া", 9], ["Cotton twill lining", 1.5], ["Brass hardware সেট", 1], ["Zipper", 2], ["মোমের সুতা", 0.25]], "Work ল্যাপটপ ব্যাগ": [["Full-grain চামড়া", 9], ["Cotton twill lining", 1.5], ["Brass hardware সেট", 1], ["Zipper", 2], ["মোমের সুতা", 0.25]], "Long Zip ওয়ালেট": [["Full-grain চামড়া", 1.2], ["Zipper", 1], ["মোমের সুতা", 0.05]], "Slim কার্ড হোল্ডার": [["Full-grain চামড়া", 0.5], ["মোমের সুতা", 0.03]], "Classic চামড়ার বেল্ট": [["Full-grain চামড়া", 1.5], ["Brass hardware সেট", 1], ["মোমের সুতা", 0.05]], "Weekender Duffel": [["Full-grain চামড়া", 14], ["Cotton twill lining", 2], ["Brass hardware সেট", 2], ["Zipper", 1], ["মোমের সুতা", 0.4]], "Soft Hobo ব্যাগ": [["Full-grain চামড়া", 6], ["Cotton twill lining", 1], ["Brass hardware সেট", 1], ["Zipper", 1], ["মোমের সুতা", 0.15]]},
    perOrder: [["Dust bag", 1], ["উপহারের বাক্স", 1]],
    seedMv: [{"ago": 13000, "k": "m", "name": "Full-grain চামড়া", "type": "buy", "q": 200, "sup": "হাজারীবাগ ট্যানারি (demo)", "cost": 84000, "note": "Invoice HT-2207"}, {"ago": 11500, "name": "Everyday চামড়ার Tote", "type": "make", "q": 6, "note": "ব্যাচ #৪১"}, {"ago": 9800, "name": "Classic চামড়ার বেল্ট", "v": "৩৪", "type": "make", "q": 6, "note": "ব্যাচ #৪২"}, {"ago": 7200, "k": "m", "name": "Brass hardware সেট", "type": "buy", "q": 100, "sup": "চকবাজার hardware (demo)", "cost": 9000}, {"ago": 5100, "name": "Evening Clutch", "type": "dmg", "q": -1, "note": "রঙে দাগ"}, {"ago": 3100, "name": "Mini Crossbody ব্যাগ", "type": "ret", "q": 1, "note": "রং পছন্দ হয়নি · KR-04812"}, {"ago": 1500, "name": "Classic চামড়ার বেল্ট", "v": "৩৬", "type": "xch", "q": 1, "note": "ফেরত এল"}, {"ago": 1500, "name": "Classic চামড়ার বেল্ট", "v": "৩৪", "type": "xch", "q": -1, "note": "বদলে দেওয়া হলো"}],
    items: [
      {"id": "tote", "name": "Everyday চামড়ার Tote", "cat": "tote", "price": 8950, "cost": 3760, "min": 6, "unit": "পিস", "start": 26},
      {"id": "shoulder", "name": "Crescent কাঁধের ব্যাগ", "cat": "shoulder", "price": 7500, "cost": 3150, "min": 5, "unit": "পিস", "start": 19},
      {"id": "cross", "name": "Mini Crossbody ব্যাগ", "cat": "cross", "price": 5900, "cost": 2480, "min": 8, "unit": "পিস", "start": 33},
      {"id": "bucket", "name": "Drawstring Bucket ব্যাগ", "cat": "shoulder", "price": 6800, "cost": 2860, "min": 5, "unit": "পিস", "start": 13},
      {"id": "clutch", "name": "Evening Clutch", "cat": "evening", "price": 4500, "cost": 1890, "min": 5, "unit": "পিস", "start": 20},
      {"id": "backpack", "name": "City চামড়ার Backpack", "cat": "work", "price": 9500, "cost": 3990, "min": 4, "unit": "পিস", "start": 12},
      {"id": "laptop", "name": "Work ল্যাপটপ ব্যাগ", "cat": "work", "price": 10500, "cost": 4410, "min": 5, "unit": "পিস", "vars": [["১৪ ইঞ্চি", 8], ["১৬ ইঞ্চি", 6]]},
      {"id": "wallet", "name": "Long Zip ওয়ালেট", "cat": "small", "price": 2950, "cost": 1240, "min": 10, "unit": "পিস", "start": 42},
      {"id": "card", "name": "Slim কার্ড হোল্ডার", "cat": "small", "price": 1250, "cost": 520, "min": 15, "unit": "পিস", "start": 60},
      {"id": "belt", "name": "Classic চামড়ার বেল্ট", "cat": "small", "price": 2200, "cost": 920, "min": 10, "unit": "পিস", "vars": [["৩২", 8], ["৩৪", 12], ["৩৬", 10], ["৩৮", 6]]},
      {"id": "duffel", "name": "Weekender Duffel", "cat": "work", "price": 12500, "cost": 5250, "min": 4, "unit": "পিস", "start": 8},
      {"id": "hobo", "name": "Soft Hobo ব্যাগ", "cat": "shoulder", "price": 7200, "cost": 3020, "min": 4, "unit": "পিস", "start": 0}
    ] },
  finance: {
    mode: "retail", months: 24, base: 1500000, growth: 0.022, inflation: 0.004, target: 2200000, avgOrder: 6800,
    // ঈদ আর বিয়ের মৌসুমে (শীত) বিক্রি বেশি; বর্ষায় কম
    season: [1.15, 1.05, 0.95, 1.3, 0.95, 1.15, 0.75, 0.8, 0.9, 1.0, 1.15, 1.35],
    week: [1, 0.95, 0.95, 1, 1.05, 1.25, 1.2],
    dayLabel: "Website + atelier showroom", revName: "ব্যাগ ও চামড়াজাত পণ্য বিক্রি", cogsName: "চামড়া, hardware ও কারিগরের মজুরি", unit: "অর্ডার",
    payHint: "Cash on Delivery (courier থেকে), bKash, Nagad আর showroom-এর বিক্রি — প্রতিদিনের সব টাকা এক জায়গায়।",
    expHint: "চামড়া, কারিগরের মজুরি, packaging, courier, বিজ্ঞাপন, ভাড়া — প্রতিটা খরচ লিখুন, লাভ-ক্ষতি নিজে থেকে হিসাব হবে।",
    methods: [["cod", "Cash on Delivery", 0.5], ["bkash", "bKash", 0.28], ["nagad", "Nagad", 0.12], ["card", "Showroom (কার্ড/ক্যাশ)", 0.1], ["bank", "ব্যাংক ট্রান্সফার", 0]],
    refundRate: 0.15, refundWhy: ["রং পছন্দ হয়নি", "মাপ মেলেনি", "অর্ডার বাতিল"],
    cats: [["leather", "চামড়া ও hardware কেনা", "#B45309", 1], ["craft", "কারিগরের মজুরি", "#92400E", 1], ["packaging", "Dust bag ও উপহারের বাক্স", "#CA8A04", 1], ["courier", "Courier চার্জ", "#7C3AED", 1], ["salary", "স্টাফ বেতন", "#1B1917"], ["rent", "Atelier ও showroom ভাড়া", "#1D4ED8"], ["marketing", "Facebook / Instagram বিজ্ঞাপন", "#DB2777"], ["utility", "বিদ্যুৎ, ইন্টারনেট", "#0E7490"], ["other", "অন্যান্য", "#9CA3AF"]],
    fixed: [["salary", 210000, 28, "৯ জন স্টাফের বেতন (বিক্রি, অফিস)"], ["rent", 110000, 5, "Atelier (হাজারীবাগ) + showroom (গুলশান) ভাড়া"], ["utility", 12000, 10, "বিদ্যুৎ + ইন্টারনেট বিল"], ["other", 8000, 20, "Website, SMS, অন্যান্য"]],
    variable: [["leather", 0.24, "ট্যানারি থেকে চামড়া, brass hardware", 14], ["craft", 0.18, "কারিগরদের সাপ্তাহিক মজুরি", 7], ["packaging", 0.03, "Dust bag, বাক্স, কার্ড", 14], ["courier", 0.06, "Courier চার্জ (ঢাকা + বাইরে)", 7], ["marketing", 0.08, "Facebook / Instagram বিজ্ঞাপন", 7]],
    oneOff: [[9, "other", 180000, "নতুন সেলাই মেশিন ও edge-paint টেবিল"], [20, "marketing", 90000, "শীতের collection photoshoot"]],
    source: { section: "orders", amount: "total", paid: ["done"], due: ["new", "confirmed", "packed", "shipped"], method: "cod" }
  },
  sections: [
    { id: "orders", key: "kaaru-admin:orders", prefix: "KR", emoji: "🛍️", label: "অর্ডার", kpiLabel: "আজকের অর্ডার", title: "name", amount: "total", amountLabel: "আজকের অর্ডারের মূল্য", cancel: "cancel",
      hint: "Website-এর checkout থেকে আসা অর্ডার — কল করে নিশ্চিত করুন, প্যাক করুন, courier-এ দিন। Status বদলালে ক্রেতার tracking page-এও বদলায়।",
      statuses: [["new", "নতুন", "#1D4ED8"], ["confirmed", "নিশ্চিত", "#B45309"], ["packed", "প্যাক হয়েছে", "#7C3AED"], ["shipped", "পথে", "#0E7490"], ["done", "ডেলিভারি হয়েছে", "#15803D"], ["cancel", "বাতিল", "#6B7280"]],
      cols: [["id", "নং", ""], ["name", "ক্রেতা", ""], ["items", "পণ্য", "", 1], ["area", "এলাকা", "", 1], ["total", "মোট", "money"], ["pay", "Payment", "", 1]],
      detail: [["name", "ক্রেতা"], ["phone", "ফোন"], ["area", "এলাকা"], ["address", "ঠিকানা"], ["items", "পণ্য"], ["sub", "পণ্যের দাম", "money"], ["disc", "ছাড়", "money"], ["ship", "ডেলিভারি", "money"], ["total", "মোট", "money"], ["pay", "Payment"], ["coupon", "Coupon"], ["note", "নির্দেশনা"]],
      seed: [
        { ago: 18, status: "new", name: "রুবিনা ইয়াসমিন", phone: "01712000001", area: "ঢাকার ভেতরে", address: "বাড়ি ৪, রোড ২, মোহাম্মদপুর", items: "Everyday চামড়ার Tote (Cognac) ×1", itemsArr: [["Everyday চামড়ার Tote", 1]], sub: 8950, disc: 895, ship: 0, total: 8055, pay: "bKash", coupon: "KAARU10" },
        { ago: 95, status: "confirmed", name: "আসিফ মাহমুদ", phone: "01712000002", area: "ঢাকার বাইরে", address: "কাজীপাড়া, রাজশাহী", items: "Long Zip ওয়ালেট (Black) ×1, Classic চামড়ার বেল্ট (৩৪) ×1", itemsArr: [["Long Zip ওয়ালেট", 1], ["Classic চামড়ার বেল্ট", 1]], sub: 5150, disc: 500, ship: 0, total: 4650, pay: "Cash on Delivery", coupon: "GIFT500" },
        { ago: 380, status: "packed", name: "শারমিন আক্তার", phone: "01712000003", area: "ঢাকার ভেতরে", address: "সেক্টর ৭, উত্তরা", items: "Mini Crossbody ব্যাগ (Tan) ×1", itemsArr: [["Mini Crossbody ব্যাগ", 1]], sub: 5900, disc: 0, ship: 0, total: 5900, pay: "Nagad", coupon: "—" },
        { ago: 1500, status: "shipped", name: "রুবিনা ইয়াসমিন", phone: "01712000001", area: "ঢাকার বাইরে", address: "আগ্রাবাদ, চট্টগ্রাম", items: "Slim কার্ড হোল্ডার (Tan) ×2", itemsArr: [["Slim কার্ড হোল্ডার", 2]], sub: 2500, disc: 0, ship: 150, total: 2650, pay: "Cash on Delivery", coupon: "—" },
        { ago: 2900, status: "done", name: "ফারিহা চৌধুরী", phone: "01712000005", area: "ঢাকার ভেতরে", address: "গুলশান-১", items: "Work ল্যাপটপ ব্যাগ (১৪ ইঞ্চি) ×1", itemsArr: [["Work ল্যাপটপ ব্যাগ", 1]], sub: 10500, disc: 0, ship: 0, total: 10500, pay: "bKash", coupon: "—" },
        { ago: 4300, status: "done", name: "আসিফ মাহমুদ", phone: "01712000002", area: "ঢাকার বাইরে", address: "জিন্দাবাজার, সিলেট", items: "Crescent কাঁধের ব্যাগ (Black) ×1", itemsArr: [["Crescent কাঁধের ব্যাগ", 1]], sub: 7500, disc: 0, ship: 0, total: 7500, pay: "Cash on Delivery", coupon: "—" },
        { ago: 6100, status: "cancel", name: "তাহসিন আলম", phone: "01712000007", area: "ঢাকার ভেতরে", address: "মিরপুর-১০", items: "Weekender Duffel (Cognac) ×1", itemsArr: [["Weekender Duffel", 1]], sub: 12500, disc: 0, ship: 0, total: 12500, pay: "Cash on Delivery", coupon: "—" }
      ] },
    { id: "msgs", key: "kaaru-admin:msgs", prefix: "MS", emoji: "💬", label: "ক্রেতার বার্তা", kpiLabel: "আজকের বার্তা", title: "name",
      hint: "যোগাযোগ page-এর বার্তা — নাম খোদাই, মেরামত আর corporate gift-এর প্রশ্ন।",
      statuses: [["new", "নতুন", "#1D4ED8"], ["replied", "উত্তর দেওয়া হয়েছে", "#15803D"]],
      cols: [["id", "নং", ""], ["name", "নাম", ""], ["topic", "বিষয়", ""], ["msg", "বার্তা", "", 1], ["t", "সময়", "time", 1]],
      detail: [["name", "নাম"], ["phone", "ফোন"], ["topic", "বিষয়"], ["msg", "বার্তা"]],
      seed: [
        { ago: 70, status: "new", name: "কামরুন নাহার", phone: "01812000001", topic: "Corporate / বিয়ের উপহার", msg: "অফিসের ৬০ জনের জন্য মগ gift set চাই — নাম লেখা যাবে?" },
        { ago: 1900, status: "replied", name: "রাশেদ খান", phone: "01812000002", topic: "ফেরত বা বদল", msg: "একটা প্লেটে চিড় — বদলাতে চাই।" }
      ] },
    { id: "subs", key: "kaaru-admin:subs", prefix: "NL", emoji: "✉️", label: "Newsletter subscriber", kpiLabel: "আজকের subscriber", title: "email",
      hint: "Footer-এর newsletter form থেকে — নতুন collection-এর ইমেইল তালিকা।",
      statuses: [["new", "Active", "#15803D"], ["unsub", "Unsubscribed", "#6B7280"]],
      cols: [["id", "নং", ""], ["email", "ইমেইল", ""], ["t", "সময়", "time"]],
      detail: [["email", "ইমেইল"]],
      seed: [{ ago: 300, status: "new", email: "nadia@example.com" }, { ago: 5000, status: "new", email: "tanvir@example.com" }] }
  ]
};
