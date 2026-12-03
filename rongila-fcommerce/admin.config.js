// রঙিলা admin panel — F-commerce: website + Messenger/WhatsApp/Live-এর অর্ডার এক জায়গায়, courier, ফেরত (RTO), ঝুঁকিপূর্ণ গ্রাহক, সাইজ-ভিত্তিক স্টক + পুরো হিসাব
window.ADMIN = {
  brand: "রঙিলা", prefix: "rongila", site: "index.html",
  colors: { line: "#0C6F73", p: "#0C6F73", p2: "#0E7C80", a: "#E8632A", onA: "#FFFFFF" },
  mark: '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 20V5h6a4 4 0 0 1 0 8H7"/><path d="M12 13l5 7"/></svg>',
  chart: { section: "orders", field: "itemsArr", title: "কোন পণ্য বেশি বিক্রি" },
  // F-commerce: একই নম্বরে ২টা বা বেশি অর্ডার ফেরত/বাতিল হলে "ঝুঁকিপূর্ণ" গ্রাহক
  risk: { section: "orders", status: ["rto", "cancel"], min: 2, label: "ফেরত/বাতিল" },
  stock: {
    section: "orders", field: "itemsArr", catalog: true, live: true, exchange: true, breakage: false,
    notSold: ["rto"],
    hint: "দোকানের স্টক — শুরুর স্টক + নতুন মাল − বিক্রি (website, Messenger, Live — সব অর্ডার)। পার্সেল ফেরত এলে (RTO) স্টকে নিজে থেকে ফেরে। পাঞ্জাবি-কুর্তির স্টক সাইজ ধরে।",
    cats: [["saree", "শাড়ি"], ["panjabi", "পাঞ্জাবি"], ["kurti", "কুর্তি ও থ্রি-পিস"], ["jewel", "গয়না"]],
    expCat: "goods", matLabel: "Packaging", newHint: "যেমন নতুন ঈদ কুর্তি",
    suppliers: ["তাঁতি — শেখের চর, নরসিংদী (demo)", "টাঙ্গাইল তাঁত (demo)", "ইসলামপুর পাইকারি (demo)", "নিউ মার্কেট গয়নার দোকান (demo)"],
    dmgReasons: ["সেলাইয়ে ত্রুটি", "রং উঠে গেছে / দাগ", "চুড়ি ভাঙা", "গুদামে নষ্ট"], retReasons: ["সাইজ মেলেনি", "রং ছবির মতো না", "ক্রেতা নেননি (RTO)"],
    materials: [["Poly mailer ব্যাগ", 420, 100, "পিস", 6, "packaging"], ["Courier স্লিপ / sticker", 380, 100, "পিস", 1, "packaging"], ["গয়নার বাক্স", 70, 30, "পিস", 25, "packaging"]],
    perOrder: [["Poly mailer ব্যাগ", 1], ["Courier স্লিপ / sticker", 1]],
    seedMv: [{"ago": 15000, "name": "হাফসিল্ক ঈদ শাড়ি", "type": "buy", "q": 20, "sup": "তাঁতি — শেখের চর, নরসিংদী (demo)", "cost": 38000, "note": "ঈদ চালান"}, {"ago": 12000, "name": "এমব্রয়ডারি পাঞ্জাবি — ক্রিম", "v": "L", "type": "buy", "q": 6, "sup": "ইসলামপুর পাইকারি (demo)", "cost": 7500}, {"ago": 8000, "name": "কাঁচের চুড়ি সেট (২৪টা)", "v": "২.৬", "type": "dmg", "q": -2, "note": "চুড়ি ভাঙা"}, {"ago": 5200, "name": "ব্লক প্রিন্ট কুর্তি", "v": "M", "type": "ret", "q": 1, "note": "সাইজ মেলেনি · RG-30412"}, {"ago": 2600, "name": "সুতি পাঞ্জাবি — নেভি", "v": "XL", "type": "xch", "q": 1, "note": "ফেরত এল"}, {"ago": 2600, "name": "সুতি পাঞ্জাবি — নেভি", "v": "L", "type": "xch", "q": -1, "note": "বদলে দেওয়া হলো"}],
    items: [
      {"id": "jamdani", "code": "RG-101", "name": "নীল ঢাকাই জামদানি শাড়ি", "cat": "saree", "price": 6800, "cost": 3740, "min": 3, "unit": "পিস", "start": 8},
      {"id": "halfsilk", "code": "RG-102", "name": "হাফসিল্ক ঈদ শাড়ি", "cat": "saree", "price": 3450, "cost": 1900, "min": 8, "unit": "পিস", "start": 26},
      {"id": "tangail", "code": "RG-103", "name": "টাঙ্গাইল সুতি শাড়ি", "cat": "saree", "price": 1650, "cost": 910, "min": 10, "unit": "পিস", "start": 40},
      {"id": "pcream", "code": "RG-201", "name": "এমব্রয়ডারি পাঞ্জাবি — ক্রিম", "cat": "panjabi", "price": 2499, "cost": 1250, "min": 10, "unit": "পিস", "vars": [["M", 6], ["L", 10], ["XL", 9], ["XXL", 5]]},
      {"id": "pnavy", "code": "RG-202", "name": "সুতি পাঞ্জাবি — নেভি", "cat": "panjabi", "price": 1450, "cost": 720, "min": 10, "unit": "পিস", "vars": [["M", 8], ["L", 12], ["XL", 10], ["XXL", 6]]},
      {"id": "psilk", "code": "RG-203", "name": "ঈদ সিল্ক পাঞ্জাবি — মেরুন", "cat": "panjabi", "price": 3290, "cost": 1640, "min": 6, "unit": "পিস", "vars": [["M", 3], ["L", 5], ["XL", 4], ["XXL", 2]]},
      {"id": "kblock", "code": "RG-301", "name": "ব্লক প্রিন্ট কুর্তি", "cat": "kurti", "price": 1290, "cost": 640, "min": 10, "unit": "পিস", "vars": [["S", 5], ["M", 8], ["L", 8], ["XL", 5], ["XXL", 3]]},
      {"id": "kchikan", "code": "RG-302", "name": "চিকনকারি কুর্তি — সাদা", "cat": "kurti", "price": 2190, "cost": 1100, "min": 6, "unit": "পিস", "vars": [["S", 3], ["M", 5], ["L", 4], ["XL", 2], ["XXL", 1]]},
      {"id": "threepiece", "code": "RG-303", "name": "প্রিন্টেড থ্রি-পিস — মেরুন", "cat": "kurti", "price": 2490, "cost": 1240, "min": 6, "unit": "পিস", "vars": [["S", 2], ["M", 3], ["L", 3], ["XL", 2], ["XXL", 0]]},
      {"id": "necklace", "code": "RG-401", "name": "রুপালি ব্রাইডাল নেকলেস সেট", "cat": "jewel", "price": 2499, "cost": 1000, "min": 4, "unit": "সেট", "start": 12},
      {"id": "jhumka", "code": "RG-402", "name": "অক্সিডাইজড ঝুমকা", "cat": "jewel", "price": 450, "cost": 180, "min": 15, "unit": "জোড়া", "start": 60},
      {"id": "churi", "code": "RG-403", "name": "কাঁচের চুড়ি সেট (২৪টা)", "cat": "jewel", "price": 350, "cost": 140, "min": 10, "unit": "সেট", "vars": [["২.৪", 0], ["২.৬", 0], ["২.৮", 0]]}
    ] },
  finance: {
    mode: "retail", months: 24, base: 950000, growth: 0.03, inflation: 0.004, target: 1400000, avgOrder: 2600,
    // ঈদের মাসে বিক্রি অনেক বেশি; বর্ষায় কম
    season: [1.0, 1.05, 1.6, 1.25, 0.95, 1.4, 0.8, 0.8, 0.9, 1.05, 1.1, 1.2],
    week: [1.05, 0.95, 0.95, 1, 1.25, 1.2, 1.1],
    dayLabel: "Website + Messenger + Live", revName: "পোশাক ও গয়না বিক্রি", cogsName: "মাল কেনা, packaging ও courier", unit: "অর্ডার",
    payHint: "Courier-এর COD টাকা, bKash/Nagad/Rocket-এর অগ্রিম — প্রতিদিনের সব টাকা এক জায়গায়।",
    expHint: "মাল কেনা, Facebook boost, courier, packaging, বেতন, ভাড়া — প্রতিটা খরচ লিখুন, লাভ-ক্ষতি নিজে থেকে হিসাব হবে।",
    methods: [["cod", "Courier COD", 0.62], ["bkash", "bKash", 0.24], ["nagad", "Nagad", 0.1], ["rocket", "Rocket", 0.04], ["bank", "ব্যাংক ট্রান্সফার", 0]],
    refundRate: 0.12, refundWhy: ["সাইজ মেলেনি", "রং ছবির মতো না", "ক্রেতা নেননি (RTO)"],
    cats: [["goods", "মাল কেনা (তাঁতি/পাইকারি)", "#B4461A", 1], ["packaging", "Packaging", "#CA8A04", 1], ["courier", "Courier চার্জ ও RTO", "#7C3AED", 1], ["marketing", "Facebook boost ও Live", "#0866FF"], ["salary", "স্টাফ বেতন", "#0C6F73"], ["rent", "দোকান ও গুদাম ভাড়া", "#1D4E89"], ["utility", "বিদ্যুৎ ও ইন্টারনেট", "#64748B"], ["other", "অন্যান্য", "#94A3B8"]],
    fixed: [["salary", 96000, 28, "৬ জন স্টাফ (packing, Messenger, Live host)"], ["rent", 38000, 5, "নিউ মার্কেটের দোকান + গুদাম ভাড়া"], ["utility", 6500, 10, "বিদ্যুৎ + ইন্টারনেট + phone"], ["other", 4000, 20, "Website, SMS, অন্যান্য"]],
    variable: [["goods", 0.48, "তাঁতি আর পাইকারির কাছ থেকে মাল", 10], ["packaging", 0.015, "Poly mailer, বাক্স, sticker", 14], ["courier", 0.07, "Courier চার্জ + RTO খরচ", 7], ["marketing", 0.09, "Facebook boost, Live-এর আলো ও host", 7]],
    oneOff: [[8, "other", 45000, "Live-এর ring light, ক্যামেরা ও mic"], [17, "marketing", 60000, "ঈদ campaign photoshoot"]],
    source: { section: "orders", amount: "total", paid: ["done"], due: ["new", "confirmed", "packed", "shipped"], method: "cod" }
  },
  sections: [
    { id: "orders", key: "rongila-admin:orders", prefix: "RG", emoji: "🛍️", label: "অর্ডার", kpiLabel: "আজকের অর্ডার", title: "name", amount: "total", amountLabel: "আজকের অর্ডারের মূল্য", cancel: "cancel",
      hint: "Website, Messenger, WhatsApp আর Facebook Live — সব অর্ডার এখানে। কল করে নিশ্চিত করুন, courier-এ দিয়ে consignment নম্বর লিখুন — ক্রেতার tracking page-এ দেখা যাবে।",
      statuses: [["new", "নতুন", "#1D4ED8"], ["confirmed", "ফোনে নিশ্চিত", "#B45309"], ["packed", "প্যাক হয়েছে", "#7C3AED"], ["shipped", "Courier-এ", "#0E7490"], ["done", "ডেলিভারি হয়েছে", "#15803D"], ["rto", "ফেরত এসেছে (RTO)", "#B91C1C"], ["cancel", "বাতিল", "#6B7280"]],
      cols: [["id", "নং", ""], ["name", "ক্রেতা", ""], ["source", "কোথা থেকে", "", 1], ["items", "পণ্য", "", 1], ["total", "মোট", "money"], ["courier", "Courier", "", 1]],
      detail: [["name", "ক্রেতা"], ["phone", "ফোন"], ["source", "কোথা থেকে"], ["area", "এলাকা"], ["address", "ঠিকানা"], ["items", "পণ্য"], ["sub", "পণ্যের দাম", "money"], ["disc", "ছাড়", "money"], ["ship", "ডেলিভারি", "money"], ["total", "মোট", "money"], ["adv", "অগ্রিম পেয়েছি", "money"], ["pay", "Payment"], ["coupon", "Coupon"]],
      edit: [["courier", "Courier", "select", ["Steadfast", "Pathao", "RedX", "Sundarban", "নিজে দিয়ে আসা"]], ["cn", "Consignment নং", "text", "যেমন SF-2612034"], ["trx", "bKash/Nagad Trx ID", "text", "অগ্রিমের Transaction ID"]],
      manual: { label: "＋ Inbox/Live অর্ডার", title: "Inbox / Live / ফোনের অর্ডার", sub: "Messenger, WhatsApp, Facebook Live-এর কমেন্ট বা ফোনে আসা অর্ডার — স্টক থেকে নিজে থেকে বাদ যাবে",
        fields: [["source", "কোথা থেকে", "select", ["Messenger", "WhatsApp", "Facebook Live", "Facebook কমেন্ট", "ফোন কল", "দোকানে এসে"]], ["name", "ক্রেতার নাম", "text", "যেমন সাবরিনা"], ["phone", "মোবাইল", "tel"], ["area", "এলাকা", "select", ["ঢাকার ভেতরে", "ঢাকার বাইরে"]], ["address", "ঠিকানা", "textarea", "বাড়ি, রোড, এলাকা, জেলা"], ["adv", "অগ্রিম পেয়েছি (৳)", "number"], ["pay", "Payment", "select", ["Cash on Delivery", "অগ্রিম ডেলিভারি চার্জ + COD", "bKash", "Nagad", "Rocket"]]],
        ship: { "ঢাকার ভেতরে": 70, "ঢাকার বাইরে": 130 }, areaField: "area", advField: "adv" },
      seed: [{"ago": 12, "status": "new", "source": "Facebook Live", "name": "সাবরিনা আক্তার", "phone": "01714000001", "area": "ঢাকার বাইরে", "address": "সদর রোড, বরিশাল", "items": "হাফসিল্ক ঈদ শাড়ি ×১", "itemsArr": [["হাফসিল্ক ঈদ শাড়ি", 1]], "sub": 3450, "disc": 0, "ship": 130, "total": 3580, "adv": 130, "pay": "অগ্রিম ডেলিভারি চার্জ + COD", "coupon": "—", "trx": "BK8X2Q91"}, {"ago": 55, "status": "new", "source": "Website", "name": "রাকিব হাসান", "phone": "01714000002", "area": "ঢাকার ভেতরে", "address": "মিরপুর-১০", "items": "এমব্রয়ডারি পাঞ্জাবি — ক্রিম (L) ×১", "itemsArr": [["এমব্রয়ডারি পাঞ্জাবি — ক্রিম", 1, "L"]], "sub": 2499, "disc": 0, "ship": 70, "total": 2569, "adv": 0, "pay": "Cash on Delivery", "coupon": "—"}, {"ago": 210, "status": "confirmed", "source": "Messenger", "name": "তানিয়া ইসলাম", "phone": "01714000003", "area": "ঢাকার বাইরে", "address": "সোনাডাঙ্গা, খুলনা", "items": "নীল ঢাকাই জামদানি শাড়ি ×১", "itemsArr": [["নীল ঢাকাই জামদানি শাড়ি", 1]], "sub": 6800, "disc": 0, "ship": 0, "total": 6800, "adv": 130, "pay": "অগ্রিম ডেলিভারি চার্জ + COD", "coupon": "—", "trx": "NG55T2K0"}, {"ago": 700, "status": "shipped", "source": "WhatsApp", "name": "মিথিলা রহমান", "phone": "01714000004", "area": "ঢাকার বাইরে", "address": "জিন্দাবাজার, সিলেট", "items": "ব্লক প্রিন্ট কুর্তি (M) ×২", "itemsArr": [["ব্লক প্রিন্ট কুর্তি", 2, "M"]], "sub": 2580, "disc": 0, "ship": 130, "total": 2710, "adv": 130, "pay": "অগ্রিম ডেলিভারি চার্জ + COD", "coupon": "—", "courier": "Steadfast", "cn": "SF-2611877"}, {"ago": 1600, "status": "done", "source": "Website", "name": "রাকিব হাসান", "phone": "01714000002", "area": "ঢাকার ভেতরে", "address": "মিরপুর-১০", "items": "সুতি পাঞ্জাবি — নেভি (XL) ×১", "itemsArr": [["সুতি পাঞ্জাবি — নেভি", 1, "XL"]], "sub": 1450, "disc": 0, "ship": 70, "total": 1520, "adv": 0, "pay": "Cash on Delivery", "coupon": "—", "courier": "Pathao", "cn": "PT-55120"}, {"ago": 3200, "status": "rto", "source": "Facebook কমেন্ট", "name": "জুবায়ের আলম", "phone": "01714000006", "area": "ঢাকার বাইরে", "address": "কোতোয়ালি, কুমিল্লা", "items": "ঈদ সিল্ক পাঞ্জাবি — মেরুন (XL) ×১", "itemsArr": [["ঈদ সিল্ক পাঞ্জাবি — মেরুন", 1, "XL"]], "sub": 3290, "disc": 0, "ship": 130, "total": 3420, "adv": 0, "pay": "Cash on Delivery", "coupon": "—", "courier": "Steadfast", "cn": "SF-2609114"}, {"ago": 5600, "status": "cancel", "source": "Messenger", "name": "জুবায়ের আলম", "phone": "01714000006", "area": "ঢাকার বাইরে", "address": "কোতোয়ালি, কুমিল্লা", "items": "প্রিন্টেড থ্রি-পিস — মেরুন (L) ×১", "itemsArr": [["প্রিন্টেড থ্রি-পিস — মেরুন", 1, "L"]], "sub": 2490, "disc": 0, "ship": 130, "total": 2620, "adv": 0, "pay": "Cash on Delivery", "coupon": "—"}, {"ago": 7400, "status": "done", "source": "Facebook Live", "name": "নাসরিন সুলতানা", "phone": "01714000008", "area": "ঢাকার ভেতরে", "address": "ধানমন্ডি ১৫", "items": "রুপালি ব্রাইডাল নেকলেস সেট ×১, অক্সিডাইজড ঝুমকা ×২", "itemsArr": [["রুপালি ব্রাইডাল নেকলেস সেট", 1], ["অক্সিডাইজড ঝুমকা", 2]], "sub": 3399, "disc": 0, "ship": 0, "total": 3399, "adv": 0, "pay": "bKash", "coupon": "—", "courier": "নিজে দিয়ে আসা"}] },
    { id: "msgs", key: "rongila-admin:msgs", prefix: "MS", emoji: "💬", label: "ক্রেতার বার্তা", kpiLabel: "আজকের বার্তা", title: "name",
      hint: "যোগাযোগ page-এর বার্তা — সাইজ, পার্সেল আর পাইকারির প্রশ্ন।",
      statuses: [["new", "নতুন", "#1D4ED8"], ["replied", "উত্তর দেওয়া হয়েছে", "#15803D"]],
      cols: [["id", "নং", ""], ["name", "নাম", ""], ["topic", "বিষয়", ""], ["msg", "বার্তা", "", 1], ["t", "সময়", "time", 1]],
      detail: [["name", "নাম"], ["phone", "ফোন"], ["topic", "বিষয়"], ["msg", "বার্তা"]],
      seed: [
        { ago: 90, status: "new", name: "ফারজানা ইয়াসমিন", phone: "01815000001", topic: "পাইকারি (wholesale)", msg: "আমার দোকানের জন্য ২০টা ব্লক প্রিন্ট কুর্তি নিতে চাই — পাইকারি দাম কত?" },
        { ago: 2100, status: "replied", name: "সজীব কুমার", phone: "01815000002", topic: "পার্সেল কোথায়", msg: "৩ দিন হলো পার্সেল পাইনি, consignment নম্বর দেবেন?" }
      ] }
  ]
};
