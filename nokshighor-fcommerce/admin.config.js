// নকশিঘর admin panel — F-commerce: website + Messenger/WhatsApp/Live-এর অর্ডার এক জায়গায়, courier, ফেরত (RTO), ঝুঁকিপূর্ণ গ্রাহক, সাইজ-ভিত্তিক স্টক + পুরো হিসাব
window.ADMIN = {
  brand: "নকশিঘর", prefix: "nokshighor", site: "index.html",
  colors: { line: "#1F6E6E", p: "#1F6E6E", p2: "#257D7D", a: "#E2622B", onA: "#FFFFFF" },
  mark: '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 4c2 3 2 7 0 10-2-3-2-7 0-10z"/><path d="M4 10c3.6.2 6.6 1.8 8 5-1.6 2.6-5 2.8-8 1.6"/><path d="M20 10c-3.6.2-6.6 1.8-8 5 1.6 2.6 5 2.8 8 1.6"/><path d="M7 20h10"/></svg>',
  chart: { section: "orders", field: "itemsArr", title: "কোন পণ্য বেশি বিক্রি" },
  // F-commerce: একই নম্বরে ২টা বা বেশি অর্ডার ফেরত/বাতিল হলে "ঝুঁকিপূর্ণ" গ্রাহক
  risk: { section: "orders", status: ["rto", "cancel"], min: 2, label: "ফেরত/বাতিল" },
  stock: {
    section: "orders", field: "itemsArr", catalog: true, live: true, exchange: true, breakage: false,
    notSold: ["rto"],
    hint: "দোকানের স্টক — শুরুর স্টক + নতুন মাল − বিক্রি (website, Messenger, Live — সব অর্ডার)। পার্সেল ফেরত এলে (RTO) স্টকে নিজে থেকে ফেরে। পাঞ্জাবি আর চুড়ির স্টক সাইজ ধরে। বৈশাখের আগে (মার্চ–এপ্রিল) সবচেয়ে বেশি বিক্রি।",
    cats: [["saree", "শাড়ি"], ["panjabi", "পাঞ্জাবি"], ["jewel", "গয়না"], ["life", "জীবনধারা"]],
    expCat: "goods", matLabel: "Packaging", newHint: "যেমন নতুন বৈশাখী শাড়ি",
    suppliers: ["তাঁতি — পাবনা (demo)", "জামদানি তাঁতি — রূপগঞ্জ (demo)", "কাতান — মিরপুর বেনারসি পল্লী (demo)", "টেরাকোটা কারিগর — বগুড়া (demo)", "কাঁথা কারিগর — যশোর (demo)"],
    dmgReasons: ["সেলাইয়ে ত্রুটি", "রং উঠে গেছে / দাগ", "টেরাকোটা ভাঙা", "গুদামে নষ্ট"], retReasons: ["সাইজ মেলেনি", "রং ছবির মতো না", "ক্রেতা নেননি (RTO)"],
    materials: [["Poly mailer ব্যাগ", 420, 100, "পিস", 6, "packaging"], ["Courier স্লিপ / sticker", 380, 100, "পিস", 1, "packaging"], ["গয়নার বাক্স", 70, 30, "পিস", 25, "packaging"], ["কাগজের shopping bag (বৈশাখী)", 150, 60, "পিস", 12, "packaging"]],
    perOrder: [["Poly mailer ব্যাগ", 1], ["Courier স্লিপ / sticker", 1]],
    seedMv: [{"ago": 15000, "name": "লাল-সাদা বৈশাখী তাঁতের শাড়ি", "type": "buy", "q": 25, "sup": "তাঁতি — পাবনা (demo)", "cost": 32500, "note": "বৈশাখের চালান"}, {"ago": 12000, "name": "টিল এমব্রয়ডারি পাঞ্জাবি", "v": "L", "type": "buy", "q": 6, "sup": "কাতান — মিরপুর বেনারসি পল্লী (demo)", "cost": 8340}, {"ago": 8000, "name": "টেরাকোটা গয়না সেট", "type": "dmg", "q": -2, "note": "টেরাকোটা ভাঙা"}, {"ago": 5200, "name": "আকাশি সুতি পাঞ্জাবি", "v": "M", "type": "ret", "q": 1, "note": "সাইজ মেলেনি · NG-30412"}, {"ago": 2600, "name": "সাদা বৈশাখী পাঞ্জাবি — লাল সুতার কাজ", "v": "XL", "type": "xch", "q": 1, "note": "ফেরত এল"}, {"ago": 2600, "name": "সাদা বৈশাখী পাঞ্জাবি — লাল সুতার কাজ", "v": "L", "type": "xch", "q": -1, "note": "বদলে দেওয়া হলো"}],
    items: [
      {"id": "boishakhi", "code": "NG-101", "name": "লাল-সাদা বৈশাখী তাঁতের শাড়ি", "cat": "saree", "price": 2450, "cost": 1300, "min": 10, "unit": "পিস", "start": 40},
      {"id": "jamdani", "code": "NG-102", "name": "অফ-হোয়াইট ঢাকাই জামদানি", "cat": "saree", "price": 7200, "cost": 4100, "min": 3, "unit": "পিস", "start": 8},
      {"id": "katan", "code": "NG-103", "name": "মেরুন কাতান শাড়ি", "cat": "saree", "price": 5400, "cost": 3000, "min": 4, "unit": "পিস", "start": 10},
      {"id": "silk", "code": "NG-104", "name": "হলুদ রাজশাহী সিল্ক শাড়ি", "cat": "saree", "price": 4900, "cost": 2700, "min": 4, "unit": "পিস", "start": 12},
      {"id": "psky", "code": "NG-201", "name": "আকাশি সুতি পাঞ্জাবি", "cat": "panjabi", "price": 1490, "cost": 720, "min": 10, "unit": "পিস", "vars": [["M", 7], ["L", 10], ["XL", 9], ["XXL", 5]]},
      {"id": "pteal", "code": "NG-202", "name": "টিল এমব্রয়ডারি পাঞ্জাবি", "cat": "panjabi", "price": 2790, "cost": 1390, "min": 8, "unit": "পিস", "vars": [["M", 4], ["L", 6], ["XL", 6], ["XXL", 3]]},
      {"id": "pwhite", "code": "NG-203", "name": "সাদা বৈশাখী পাঞ্জাবি — লাল সুতার কাজ", "cat": "panjabi", "price": 1990, "cost": 960, "min": 10, "unit": "পিস", "vars": [["M", 6], ["L", 9], ["XL", 8], ["XXL", 4]]},
      {"id": "choker", "code": "NG-301", "name": "অক্সিডাইজড চোকার সেট", "cat": "jewel", "price": 890, "cost": 340, "min": 10, "unit": "সেট", "start": 45},
      {"id": "terracotta", "code": "NG-302", "name": "টেরাকোটা গয়না সেট", "cat": "jewel", "price": 650, "cost": 230, "min": 8, "unit": "সেট", "start": 30},
      {"id": "churi", "code": "NG-303", "name": "লাল-সাদা চুড়ি সেট (১২টা)", "cat": "jewel", "price": 380, "cost": 150, "min": 10, "unit": "সেট", "vars": [["২.৪", 0], ["২.৬", 0], ["২.৮", 0]]},
      {"id": "kantha", "code": "NG-401", "name": "নকশিকাঁথা কুশন কভার (২টা)", "cat": "life", "price": 1150, "cost": 560, "min": 5, "unit": "সেট", "start": 20},
      {"id": "pakha", "code": "NG-402", "name": "রঙিন হাতপাখা সেট (৩টা)", "cat": "life", "price": 450, "cost": 160, "min": 10, "unit": "সেট", "start": 35}
    ] },
  finance: {
    mode: "retail", months: 24, base: 950000, growth: 0.03, inflation: 0.004, target: 1400000, avgOrder: 2600,
    // মার্চ–এপ্রিল (বৈশাখ) সবচেয়ে বেশি, ঈদে আবার বাড়ে; বর্ষায় কম
    season: [1.0, 1.15, 1.55, 1.8, 0.95, 1.2, 0.8, 0.8, 0.9, 1.05, 1.1, 1.25],
    week: [1.05, 0.95, 0.95, 1, 1.25, 1.2, 1.1],
    dayLabel: "Website + Messenger + Live", revName: "পোশাক ও গয়না বিক্রি", cogsName: "মাল কেনা, packaging ও courier", unit: "অর্ডার",
    payHint: "Courier-এর COD টাকা, bKash/Nagad/Rocket-এর অগ্রিম — প্রতিদিনের সব টাকা এক জায়গায়।",
    expHint: "মাল কেনা, Facebook boost, courier, packaging, বেতন, ভাড়া — প্রতিটা খরচ লিখুন, লাভ-ক্ষতি নিজে থেকে হিসাব হবে।",
    methods: [["cod", "Courier COD", 0.62], ["bkash", "bKash", 0.24], ["nagad", "Nagad", 0.1], ["rocket", "Rocket", 0.04], ["bank", "ব্যাংক ট্রান্সফার", 0]],
    refundRate: 0.12, refundWhy: ["সাইজ মেলেনি", "রং ছবির মতো না", "ক্রেতা নেননি (RTO)"],
    cats: [["goods", "মাল কেনা (তাঁতি/কারিগর)", "#B4461A", 1], ["packaging", "Packaging", "#CA8A04", 1], ["courier", "Courier চার্জ ও RTO", "#7C3AED", 1], ["marketing", "Facebook boost ও Live", "#0866FF"], ["salary", "স্টাফ বেতন", "#0C6F73"], ["rent", "দোকান ও গুদাম ভাড়া", "#1D4E89"], ["utility", "বিদ্যুৎ ও ইন্টারনেট", "#64748B"], ["other", "অন্যান্য", "#94A3B8"]],
    fixed: [["salary", 96000, 28, "৬ জন স্টাফ (packing, Messenger, Live host)"], ["rent", 38000, 5, "ধানমন্ডির showroom + গুদাম ভাড়া"], ["utility", 6500, 10, "বিদ্যুৎ + ইন্টারনেট + phone"], ["other", 4000, 20, "Website, SMS, অন্যান্য"]],
    variable: [["goods", 0.48, "তাঁতি আর পাইকারির কাছ থেকে মাল", 10], ["packaging", 0.015, "Poly mailer, বাক্স, sticker", 14], ["courier", 0.07, "Courier চার্জ + RTO খরচ", 7], ["marketing", 0.09, "Facebook boost, Live-এর আলো ও host", 7]],
    oneOff: [[8, "other", 45000, "Live-এর ring light, ক্যামেরা ও mic"], [17, "marketing", 60000, "বৈশাখ campaign photoshoot"]],
    source: { section: "orders", amount: "total", paid: ["done"], due: ["new", "confirmed", "packed", "shipped"], method: "cod" }
  },
  sections: [
    { id: "orders", key: "nokshighor-admin:orders", prefix: "NG", emoji: "🛍️", label: "অর্ডার", kpiLabel: "আজকের অর্ডার", title: "name", amount: "total", amountLabel: "আজকের অর্ডারের মূল্য", cancel: "cancel",
      hint: "Website, Messenger, WhatsApp আর Facebook Live — সব অর্ডার এখানে। কল করে নিশ্চিত করুন, courier-এ দিয়ে consignment নম্বর লিখুন — ক্রেতার tracking page-এ দেখা যাবে।",
      statuses: [["new", "নতুন", "#1D4ED8"], ["confirmed", "ফোনে নিশ্চিত", "#B45309"], ["packed", "প্যাক হয়েছে", "#7C3AED"], ["shipped", "Courier-এ", "#0E7490"], ["done", "ডেলিভারি হয়েছে", "#15803D"], ["rto", "ফেরত এসেছে (RTO)", "#B91C1C"], ["cancel", "বাতিল", "#6B7280"]],
      cols: [["id", "নং", ""], ["name", "ক্রেতা", ""], ["source", "কোথা থেকে", "", 1], ["items", "পণ্য", "", 1], ["total", "মোট", "money"], ["courier", "Courier", "", 1]],
      detail: [["name", "ক্রেতা"], ["phone", "ফোন"], ["source", "কোথা থেকে"], ["area", "এলাকা"], ["address", "ঠিকানা"], ["items", "পণ্য"], ["sub", "পণ্যের দাম", "money"], ["disc", "ছাড়", "money"], ["ship", "ডেলিভারি", "money"], ["total", "মোট", "money"], ["adv", "অগ্রিম পেয়েছি", "money"], ["pay", "Payment"], ["coupon", "Coupon"]],
      edit: [["courier", "Courier", "select", ["Steadfast", "Pathao", "RedX", "Sundarban", "নিজে দিয়ে আসা"]], ["cn", "Consignment নং", "text", "যেমন SF-2612034"], ["trx", "bKash/Nagad Trx ID", "text", "অগ্রিমের Transaction ID"]],
      manual: { label: "＋ Inbox/Live অর্ডার", title: "Inbox / Live / ফোনের অর্ডার", sub: "Messenger, WhatsApp, Facebook Live-এর কমেন্ট বা ফোনে আসা অর্ডার — স্টক থেকে নিজে থেকে বাদ যাবে",
        fields: [["source", "কোথা থেকে", "select", ["Messenger", "WhatsApp", "Facebook Live", "Facebook কমেন্ট", "ফোন কল", "দোকানে এসে"]], ["name", "ক্রেতার নাম", "text", "যেমন সাবরিনা"], ["phone", "মোবাইল", "tel"], ["area", "এলাকা", "select", ["ঢাকার ভেতরে", "ঢাকার বাইরে"]], ["address", "ঠিকানা", "textarea", "বাড়ি, রোড, এলাকা, জেলা"], ["adv", "অগ্রিম পেয়েছি (৳)", "number"], ["pay", "Payment", "select", ["Cash on Delivery", "অগ্রিম ডেলিভারি চার্জ + COD", "bKash", "Nagad", "Rocket"]]],
        ship: { "ঢাকার ভেতরে": 70, "ঢাকার বাইরে": 130 }, areaField: "area", advField: "adv" },
      seed: [{"ago": 12, "status": "new", "source": "Facebook Live", "name": "সাবরিনা আক্তার", "phone": "01714000001", "area": "ঢাকার বাইরে", "address": "সদর রোড, বরিশাল", "items": "লাল-সাদা বৈশাখী তাঁতের শাড়ি ×১", "itemsArr": [["লাল-সাদা বৈশাখী তাঁতের শাড়ি", 1]], "sub": 2450, "disc": 0, "ship": 130, "total": 2580, "adv": 130, "pay": "অগ্রিম ডেলিভারি চার্জ + COD", "coupon": "—", "trx": "BK8X2Q91"}, {"ago": 55, "status": "new", "source": "Website", "name": "শাহেদ চৌধুরী", "phone": "01714000002", "area": "ঢাকার বাইরে", "address": "আগ্রাবাদ, চট্টগ্রাম", "items": "লাল-সাদা বৈশাখী তাঁতের শাড়ি ×১, সাদা বৈশাখী পাঞ্জাবি — লাল সুতার কাজ (L) ×১", "itemsArr": [["লাল-সাদা বৈশাখী তাঁতের শাড়ি", 1], ["সাদা বৈশাখী পাঞ্জাবি — লাল সুতার কাজ", 1, "L"]], "sub": 4440, "disc": 0, "ship": 0, "total": 4440, "adv": 130, "pay": "অগ্রিম ডেলিভারি চার্জ + COD", "coupon": "—", "trx": "NG7K1P20"}, {"ago": 210, "status": "confirmed", "source": "Messenger", "name": "নুসরাত জাহান", "phone": "01714000003", "area": "ঢাকার বাইরে", "address": "সাহেব বাজার, রাজশাহী", "items": "অফ-হোয়াইট ঢাকাই জামদানি ×১", "itemsArr": [["অফ-হোয়াইট ঢাকাই জামদানি", 1]], "sub": 7200, "disc": 0, "ship": 0, "total": 7200, "adv": 130, "pay": "অগ্রিম ডেলিভারি চার্জ + COD", "coupon": "—", "trx": "BK55T2K0"}, {"ago": 700, "status": "shipped", "source": "WhatsApp", "name": "ইমরান হোসেন", "phone": "01714000004", "area": "ঢাকার ভেতরে", "address": "সেক্টর ৭, উত্তরা", "items": "নকশিকাঁথা কুশন কভার (২টা) ×১, রঙিন হাতপাখা সেট (৩টা) ×১", "itemsArr": [["নকশিকাঁথা কুশন কভার (২টা)", 1], ["রঙিন হাতপাখা সেট (৩টা)", 1]], "sub": 1600, "disc": 0, "ship": 70, "total": 1670, "adv": 0, "pay": "Cash on Delivery", "coupon": "—", "courier": "Pathao", "cn": "PT-55871"}, {"ago": 1600, "status": "done", "source": "Website", "name": "শাহেদ চৌধুরী", "phone": "01714000002", "area": "ঢাকার বাইরে", "address": "আগ্রাবাদ, চট্টগ্রাম", "items": "টিল এমব্রয়ডারি পাঞ্জাবি (XL) ×১", "itemsArr": [["টিল এমব্রয়ডারি পাঞ্জাবি", 1, "XL"]], "sub": 2790, "disc": 0, "ship": 130, "total": 2920, "adv": 130, "pay": "অগ্রিম ডেলিভারি চার্জ + COD", "coupon": "—", "courier": "Steadfast", "cn": "SF-2611520"}, {"ago": 3200, "status": "rto", "source": "Facebook কমেন্ট", "name": "জুবায়ের আলম", "phone": "01714000006", "area": "ঢাকার বাইরে", "address": "কোতোয়ালি, কুমিল্লা", "items": "মেরুন কাতান শাড়ি ×১", "itemsArr": [["মেরুন কাতান শাড়ি", 1]], "sub": 5400, "disc": 0, "ship": 130, "total": 5530, "adv": 0, "pay": "Cash on Delivery", "coupon": "—", "courier": "Steadfast", "cn": "SF-2609114"}, {"ago": 5600, "status": "cancel", "source": "Messenger", "name": "জুবায়ের আলম", "phone": "01714000006", "area": "ঢাকার বাইরে", "address": "কোতোয়ালি, কুমিল্লা", "items": "আকাশি সুতি পাঞ্জাবি (L) ×১", "itemsArr": [["আকাশি সুতি পাঞ্জাবি", 1, "L"]], "sub": 1490, "disc": 0, "ship": 130, "total": 1620, "adv": 0, "pay": "Cash on Delivery", "coupon": "—"}, {"ago": 7400, "status": "done", "source": "Facebook Live", "name": "নাসরিন সুলতানা", "phone": "01714000008", "area": "ঢাকার ভেতরে", "address": "ধানমন্ডি ১৫", "items": "অক্সিডাইজড চোকার সেট ×১, টেরাকোটা গয়না সেট ×২", "itemsArr": [["অক্সিডাইজড চোকার সেট", 1], ["টেরাকোটা গয়না সেট", 2]], "sub": 2190, "disc": 0, "ship": 70, "total": 2260, "adv": 0, "pay": "bKash", "coupon": "—", "courier": "নিজে দিয়ে আসা"}] },
    { id: "msgs", key: "nokshighor-admin:msgs", prefix: "MS", emoji: "💬", label: "ক্রেতার বার্তা", kpiLabel: "আজকের বার্তা", title: "name",
      hint: "যোগাযোগ page-এর বার্তা — সাইজ, পার্সেল আর পাইকারির প্রশ্ন।",
      statuses: [["new", "নতুন", "#1D4ED8"], ["replied", "উত্তর দেওয়া হয়েছে", "#15803D"]],
      cols: [["id", "নং", ""], ["name", "নাম", ""], ["topic", "বিষয়", ""], ["msg", "বার্তা", "", 1], ["t", "সময়", "time", 1]],
      detail: [["name", "নাম"], ["phone", "ফোন"], ["topic", "বিষয়"], ["msg", "বার্তা"]],
      seed: [
        { ago: 90, status: "new", name: "ফারজানা ইয়াসমিন", phone: "01815000001", topic: "পাইকারি (wholesale)", msg: "আমার boutique-এর জন্য ২০টা বৈশাখী শাড়ি নিতে চাই — পাইকারি দাম কত?" },
        { ago: 2100, status: "replied", name: "সজীব কুমার", phone: "01815000002", topic: "পার্সেল কোথায়", msg: "৩ দিন হলো পার্সেল পাইনি, consignment নম্বর দেবেন?" }
      ] }
  ]
};
