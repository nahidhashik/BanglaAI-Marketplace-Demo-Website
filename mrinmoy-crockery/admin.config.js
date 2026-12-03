// Mrinmoy admin panel — website-এর অর্ডার (checkout), যোগাযোগের বার্তা আর newsletter subscriber + পুরো হিসাব
window.ADMIN = {
  brand: "Mrinmoy", prefix: "mrinmoy", site: "index.html",
  colors: { line: "#0F766E", p: "#1F3B2D", p2: "#2E5641", a: "#A85A22", onA: "#FFFFFF" },
  mark: '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 9h14l-1.2 8.2A3 3 0 0 1 14.8 20H9.2a3 3 0 0 1-3-2.8z"/><path d="M8 9c0-2.5 1.8-4.5 4-4.5s4 2 4 4.5"/></svg>',
  chart: { section: "orders", field: "itemsArr", title: "কোন পণ্য বেশি বিক্রি" },
  // স্টক: [পণ্য, শুরুর স্টক, সর্বনিম্ন সীমা] — website অর্ডারের itemsArr থেকে বিক্রি বাদ যায়
  stock: { section: "orders", field: "itemsArr", hint: "গুদামের স্টক — শুরুর স্টক + নতুন মাল − website বিক্রি (বাতিল বাদে)। কোনোটা কম হলে কারিগরকে আগেই অর্ডার দিন।", items: [
      ["Sage মাটির মগ", 36, 6],
      ["Forest stoneware প্লেট সেট", 21, 6],
      ["বাঁশের বাটি সেট (৩টা)", 42, 6],
      ["Mustard enamel ডাচ ওভেন", 16, 6],
      ["টেরাকোটা জগ ও ২টা কাপ", 27, 6],
      ["সোনালি রিমের চা সেট", 19, 6],
      ["নীল-সাদা হাতে আঁকা বাটি", 0, 6],
      ["Ribbed গ্লাস সেট ও জগ", 30, 6],
      ["Brass রঙের কাটলারি সেট (১৬ পিস)", 24, 6],
      ["আমকাঠের সার্ভিং প্লেটার", 32, 6],
      ["২৪ পিস ডিনার সেট", 18, 6],
      ["মাটির ফুলদানি", 38, 6]] },
  finance: {
    mode: "retail", months: 24, base: 680000, growth: 0.025, inflation: 0.004, target: 1100000, avgOrder: 2100,
    // ঈদ আর বিয়ের মৌসুমে (শীত) বিক্রি বেশি; বর্ষায় কম
    season: [1.15, 1.05, 0.95, 1.3, 0.95, 1.15, 0.75, 0.8, 0.9, 1.0, 1.15, 1.35],
    week: [1, 0.95, 0.95, 1, 1.05, 1.25, 1.2],
    dayLabel: "Website + showroom", revName: "পণ্য বিক্রি", cogsName: "পণ্যের ক্রয়মূল্য", unit: "অর্ডার",
    payHint: "Cash on Delivery (courier থেকে), bKash, Nagad আর showroom-এর বিক্রি — প্রতিদিনের সব টাকা এক জায়গায়।",
    expHint: "কারিগরের মজুরি, packaging, courier, বিজ্ঞাপন, ভাড়া — প্রতিটা খরচ লিখুন, লাভ-ক্ষতি নিজে থেকে হিসাব হবে।",
    methods: [["cod", "Cash on Delivery", 0.5], ["bkash", "bKash", 0.28], ["nagad", "Nagad", 0.12], ["card", "Showroom (কার্ড/ক্যাশ)", 0.1], ["bank", "ব্যাংক ট্রান্সফার", 0]],
    refundRate: 0.15, refundWhy: ["পথে ভেঙেছে", "রঙ পছন্দ হয়নি", "অর্ডার বাতিল"],
    cats: [["goods", "কারিগরের কাছ থেকে পণ্য কেনা", "#B45309", 1], ["packaging", "Packaging (বাক্স, bubble wrap)", "#CA8A04", 1], ["courier", "Courier চার্জ", "#7C3AED", 1], ["salary", "স্টাফ বেতন", "#1F3B2D"], ["rent", "Showroom ও গুদাম ভাড়া", "#1D4ED8"], ["marketing", "Facebook / Instagram বিজ্ঞাপন", "#DB2777"], ["utility", "বিদ্যুৎ, ইন্টারনেট", "#0E7490"], ["other", "অন্যান্য", "#9CA3AF"]],
    fixed: [["salary", 140000, 28, "৭ জন স্টাফের বেতন"], ["rent", 65000, 5, "Showroom (বনানী) + গুদাম ভাড়া"], ["utility", 12000, 10, "বিদ্যুৎ + ইন্টারনেট বিল"], ["other", 8000, 20, "Website, SMS, অন্যান্য"]],
    variable: [["goods", 0.42, "কারিগর পরিবারদের পণ্যের দাম", 7], ["packaging", 0.04, "বাক্স, bubble wrap, টেপ", 14], ["courier", 0.06, "Courier চার্জ (ঢাকা + বাইরে)", 7], ["marketing", 0.08, "Facebook / Instagram বিজ্ঞাপন", 7]],
    oneOff: [[9, "other", 95000, "Showroom-এর নতুন তাক ও আলো"], [20, "marketing", 60000, "শীতের collection photoshoot"]],
    source: { section: "orders", amount: "total", paid: ["done"], due: ["new", "confirmed", "packed", "shipped"], method: "cod" }
  },
  sections: [
    { id: "orders", key: "mrinmoy-admin:orders", prefix: "MR", emoji: "🛍️", label: "অর্ডার", kpiLabel: "আজকের অর্ডার", title: "name", amount: "total", amountLabel: "আজকের অর্ডারের মূল্য", cancel: "cancel",
      hint: "Website-এর checkout থেকে আসা অর্ডার — কল করে নিশ্চিত করুন, প্যাক করুন, courier-এ দিন। Status বদলালে ক্রেতার tracking page-এও বদলায়।",
      statuses: [["new", "নতুন", "#1D4ED8"], ["confirmed", "নিশ্চিত", "#B45309"], ["packed", "প্যাক হয়েছে", "#7C3AED"], ["shipped", "পথে", "#0E7490"], ["done", "ডেলিভারি হয়েছে", "#15803D"], ["cancel", "বাতিল", "#6B7280"]],
      cols: [["id", "নং", ""], ["name", "ক্রেতা", ""], ["items", "পণ্য", "", 1], ["area", "এলাকা", "", 1], ["total", "মোট", "money"], ["pay", "Payment", "", 1]],
      detail: [["name", "ক্রেতা"], ["phone", "ফোন"], ["area", "এলাকা"], ["address", "ঠিকানা"], ["items", "পণ্য"], ["sub", "পণ্যের দাম", "money"], ["disc", "ছাড়", "money"], ["ship", "ডেলিভারি", "money"], ["total", "মোট", "money"], ["pay", "Payment"], ["coupon", "Coupon"], ["note", "নির্দেশনা"]],
      seed: [
        { ago: 18, status: "new", name: "রুবিনা ইয়াসমিন", phone: "01712000001", area: "ঢাকার ভেতরে", address: "বাড়ি ৪, রোড ২, মোহাম্মদপুর", items: "Sage মাটির মগ (Sage) ×4", itemsArr: [["Sage মাটির মগ", 4]], sub: 1800, disc: 0, ship: 80, total: 1880, pay: "bKash", coupon: "—" },
        { ago: 95, status: "confirmed", name: "আসিফ মাহমুদ", phone: "01712000002", area: "ঢাকার বাইরে", address: "কাজীপাড়া, রাজশাহী", items: "২৪ পিস ডিনার সেট (Cream) ×1", itemsArr: [["২৪ পিস ডিনার সেট", 1]], sub: 7990, disc: 1199, ship: 0, total: 6791, pay: "Cash on Delivery", coupon: "MATI15" },
        { ago: 380, status: "packed", name: "শারমিন আক্তার", phone: "01712000003", area: "ঢাকার ভেতরে", address: "সেক্টর ৭, উত্তরা", items: "সোনালি রিমের চা সেট (৪ কাপ) ×1, মাটির ফুলদানি ×2", itemsArr: [["সোনালি রিমের চা সেট", 1], ["মাটির ফুলদানি", 2]], sub: 5250, disc: 0, ship: 0, total: 5250, pay: "Nagad", coupon: "—" },
        { ago: 1500, status: "shipped", name: "রুবিনা ইয়াসমিন", phone: "01712000001", area: "ঢাকার বাইরে", address: "আগ্রাবাদ, চট্টগ্রাম", items: "Forest stoneware প্লেট সেট (৬টা) ×1", itemsArr: [["Forest stoneware প্লেট সেট", 1]], sub: 3610, disc: 200, ship: 0, total: 3410, pay: "Cash on Delivery", coupon: "GIFT200" },
        { ago: 2900, status: "done", name: "ফারিহা চৌধুরী", phone: "01712000005", area: "ঢাকার ভেতরে", address: "গুলশান-১", items: "Ribbed গ্লাস সেট ও জগ ×1, বাঁশের বাটি সেট (৩টা) ×1", itemsArr: [["Ribbed গ্লাস সেট ও জগ", 1], ["বাঁশের বাটি সেট (৩টা)", 1]], sub: 2740, disc: 0, ship: 80, total: 2820, pay: "bKash", coupon: "—" },
        { ago: 4300, status: "done", name: "আসিফ মাহমুদ", phone: "01712000002", area: "ঢাকার বাইরে", address: "জিন্দাবাজার, সিলেট", items: "Sage মাটির মগ (Terracotta) ×2, টেরাকোটা জগ ও ২টা কাপ ×1", itemsArr: [["Sage মাটির মগ", 2], ["টেরাকোটা জগ ও ২টা কাপ", 1]], sub: 1850, disc: 0, ship: 150, total: 2000, pay: "Cash on Delivery", coupon: "—" },
        { ago: 6100, status: "cancel", name: "তাহসিন আলম", phone: "01712000007", area: "ঢাকার ভেতরে", address: "মিরপুর-১০", items: "Mustard enamel ডাচ ওভেন (৪ লিটার) ×1", itemsArr: [["Mustard enamel ডাচ ওভেন", 1]], sub: 7975, disc: 0, ship: 0, total: 7975, pay: "Cash on Delivery", coupon: "—" }
      ] },
    { id: "msgs", key: "mrinmoy-admin:msgs", prefix: "MS", emoji: "💬", label: "ক্রেতার বার্তা", kpiLabel: "আজকের বার্তা", title: "name",
      hint: "যোগাযোগ page-এর বার্তা — corporate gift-এর প্রশ্ন আগে দেখুন।",
      statuses: [["new", "নতুন", "#1D4ED8"], ["replied", "উত্তর দেওয়া হয়েছে", "#15803D"]],
      cols: [["id", "নং", ""], ["name", "নাম", ""], ["topic", "বিষয়", ""], ["msg", "বার্তা", "", 1], ["t", "সময়", "time", 1]],
      detail: [["name", "নাম"], ["phone", "ফোন"], ["topic", "বিষয়"], ["msg", "বার্তা"]],
      seed: [
        { ago: 70, status: "new", name: "কামরুন নাহার", phone: "01812000001", topic: "Corporate / বিয়ের উপহার", msg: "অফিসের ৬০ জনের জন্য মগ gift set চাই — নাম লেখা যাবে?" },
        { ago: 1900, status: "replied", name: "রাশেদ খান", phone: "01812000002", topic: "ফেরত বা বদল", msg: "একটা প্লেটে চিড় — বদলাতে চাই।" }
      ] },
    { id: "subs", key: "mrinmoy-admin:subs", prefix: "NL", emoji: "✉️", label: "Newsletter subscriber", kpiLabel: "আজকের subscriber", title: "email",
      hint: "Footer-এর newsletter form থেকে — নতুন collection-এর ইমেইল তালিকা।",
      statuses: [["new", "Active", "#15803D"], ["unsub", "Unsubscribed", "#6B7280"]],
      cols: [["id", "নং", ""], ["email", "ইমেইল", ""], ["t", "সময়", "time"]],
      detail: [["email", "ইমেইল"]],
      seed: [{ ago: 300, status: "new", email: "nadia@example.com" }, { ago: 5000, status: "new", email: "tanvir@example.com" }] }
  ]
};
