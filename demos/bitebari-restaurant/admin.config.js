// BiteBari admin panel — website-এর cart checkout আর টেবিল রিজার্ভেশন এখানে আসে
window.ADMIN = {
  brand: "BiteBari", prefix: "bitebari", site: "index.html",
  colors: { line: "#0F766E", p: "#7A0F0B", p2: "#A8160F", a: "#FFB81C", onA: "#3A0805" },
  mark: '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4.5 11a7.5 5.5 0 0 1 15 0z"/><path d="M3.5 13.5h17"/><path d="M4.5 16h15a2.5 2.5 0 0 1-2.5 3h-10a2.5 2.5 0 0 1-2.5-3z"/></svg>',
  chart: { section: "orders", field: "itemsArr", title: "সবচেয়ে বেশি বিক্রি (পিস)" },
  finance: {
    mode: "retail", months: 24, base: 950000, growth: 0.012, inflation: 0.005, target: 1100000, avgOrder: 780,
    // জানু … ডিসে — রমজানে (মার্চ) বিক্রি কম → ক্ষতি, ঈদ/শীতে বেশি
    season: [1.02, 0.86, 0.6, 1.16, 0.98, 1.06, 0.9, 0.93, 0.97, 1.0, 1.04, 1.16],
    week: [1, 0.9, 0.9, 0.95, 1.1, 1.35, 1.25],
    dayLabel: "দোকান + ডেলিভারি", revName: "খাবার বিক্রি", cogsName: "খাবারের খরচ", unit: "অর্ডার",
    payHint: "দোকানের ক্যাশ, bKash, Nagad, কার্ড আর website অর্ডার — প্রতিদিনের সব টাকা এক জায়গায়।",
    expHint: "বাজার, বেতন, ভাড়া, বিল, রাইডার — প্রতিটা খরচ লিখে রাখুন, লাভ-ক্ষতি নিজে থেকে হিসাব হবে।",
    methods: [["cash", "ক্যাশ", 0.42], ["bkash", "bKash", 0.3], ["nagad", "Nagad", 0.1], ["card", "কার্ড", 0.18], ["bank", "ব্যাংক ট্রান্সফার", 0]],
    refundRate: 0.12, refundWhy: ["ভুল আইটেম", "দেরিতে ডেলিভারি", "অর্ডার বাতিল"],
    cats: [["ingredients", "কাঁচামাল (মাংস, সবজি, রুটি)", "#B45309", 1], ["packaging", "প্যাকেজিং", "#CA8A04", 1], ["salary", "স্টাফ বেতন", "#7A0F0B"], ["rent", "দোকান ভাড়া", "#1D4ED8"], ["utility", "বিদ্যুৎ, গ্যাস, পানি", "#0E7490"], ["delivery", "রাইডার / ডেলিভারি", "#7C3AED"], ["marketing", "মার্কেটিং", "#DB2777"], ["maint", "মেরামত ও যন্ত্রপাতি", "#4B5563"], ["other", "অন্যান্য", "#9CA3AF"]],
    fixed: [["salary", 210000, 28, "১২ জন স্টাফের বেতন"], ["rent", 95000, 5, "দোকান ভাড়া — ধানমন্ডি"], ["utility", 38000, 10, "বিদ্যুৎ + গ্যাস + পানির বিল"], ["marketing", 22000, 12, "Facebook / Instagram বিজ্ঞাপন"], ["other", 8000, 20, "ইন্টারনেট, POS software, অন্যান্য"]],
    variable: [["ingredients", 0.36, "কাঁচাবাজার / মাংস সাপ্লায়ার", 3], ["packaging", 0.035, "বক্স, ব্যাগ, টিস্যু", 7], ["delivery", 0.045, "রাইডার কমিশন", 7]],
    oneOff: [[4, "maint", 65000, "নতুন ডিপ ফ্রায়ার"], [15, "maint", 42000, "AC সার্ভিসিং ও মেরামত"]],
    source: { section: "orders", amount: "total", paid: ["done"], due: ["new", "cooking", "onway"], method: "cash" }
  },
  sections: [
    { id: "orders", key: "bitebari-admin:orders", prefix: "BB", emoji: "🛒", label: "অর্ডার", kpiLabel: "আজকের অর্ডার", amount: "total", amountLabel: "আজকের বিক্রি", cancel: "cancel", title: "name",
      hint: "Website-এর cart থেকে আসা অর্ডার — status বদলালে রান্নাঘর আর রাইডার বুঝবে কোনটা কোথায়।",
      statuses: [["new", "নতুন", "#1D4ED8"], ["cooking", "রান্না হচ্ছে", "#B45309"], ["onway", "পথে", "#7C3AED"], ["done", "ডেলিভারি হয়েছে", "#15803D"], ["cancel", "বাতিল", "#B91C1C"]],
      cols: [["id", "অর্ডার নং", ""], ["name", "কাস্টমার", ""], ["area", "এলাকা", "", 1], ["items", "আইটেম", "", 1], ["total", "মোট", "money"], ["t", "সময়", "time", 1]],
      detail: [["name", "কাস্টমার"], ["phone", "ফোন"], ["area", "এলাকা"], ["addr", "ঠিকানা"], ["items", "আইটেম"], ["total", "মোট (ডেলিভারিসহ)", "money"], ["pay", "পেমেন্ট"]],
      seed: [
        { ago: 6, status: "new", name: "রাফিদ হাসান", phone: "01711000001", area: "ধানমন্ডি", addr: "রোড ৮, বাড়ি ১৪", items: "ডাবল চিজ বার্গার ×২, ম্যাংগো লাচ্চি ×২", itemsArr: [["ডাবল চিজ বার্গার", 2], ["ম্যাংগো লাচ্চি", 2]], total: 1240, pay: "ক্যাশ অন ডেলিভারি" },
        { ago: 14, status: "cooking", name: "তাসনিম আক্তার", phone: "01711000002", area: "গুলশান", addr: "রোড ৪১, ফ্ল্যাট ৫বি", items: "চিকেন টিক্কা পিজ্জা ×১, স্পাইসি উইংস ×১", itemsArr: [["চিকেন টিক্কা পিজ্জা", 1], ["স্পাইসি উইংস", 1]], total: 1040, pay: "ক্যাশ অন ডেলিভারি" },
        { ago: 27, status: "onway", name: "মেহেদী হাসান", phone: "01711000003", area: "মিরপুর", addr: "সেকশন ১০, ব্লক সি", items: "ক্রিসপি ফ্রাইড চিকেন ×২, ফ্যামিলি ফিস্ট ×১", itemsArr: [["ক্রিসপি ফ্রাইড চিকেন", 2], ["ফ্যামিলি ফিস্ট কম্বো", 1]], total: 3410, pay: "ক্যাশ অন ডেলিভারি" },
        { ago: 48, status: "done", name: "নাদিয়া ইসলাম", phone: "01711000004", area: "বনানী", addr: "রোড ১১, বাড়ি ৩", items: "ক্রিসপি চিকেন বার্গার ×৩", itemsArr: [["ক্রিসপি চিকেন বার্গার", 3]], total: 930, pay: "ক্যাশ অন ডেলিভারি" },
        { ago: 75, status: "done", name: "ইমরান কবির", phone: "01711000005", area: "উত্তরা", addr: "সেক্টর ৭, রোড ১৮", items: "সোলো মিল ×২, চকলেট লাভা কেক ×২", itemsArr: [["সোলো মিল কম্বো", 2], ["চকলেট লাভা কেক", 2]], total: 1420, pay: "ক্যাশ অন ডেলিভারি" },
        { ago: 110, status: "done", name: "সুমাইয়া রহমান", phone: "01711000006", area: "মোহাম্মদপুর", addr: "তাজমহল রোড", items: "ক্রিমি চিকেন আলফ্রেডো ×২, ডাবল চিজ বার্গার ×১", itemsArr: [["ক্রিমি চিকেন আলফ্রেডো", 2], ["ডাবল চিজ বার্গার", 1]], total: 1280, pay: "ক্যাশ অন ডেলিভারি" },
        { ago: 160, status: "cancel", name: "জাহিদ আলম", phone: "01711000007", area: "বসুন্ধরা", addr: "ব্লক ডি, রোড ৫", items: "ডুও ডিল ×১", itemsArr: [["ডুও ডিল কম্বো", 1]], total: 990, pay: "ক্যাশ অন ডেলিভারি" },
        { ago: 210, status: "done", name: "ফারহানা ইয়াসমিন", phone: "01711000008", area: "ধানমন্ডি", addr: "রোড ২৭", items: "ক্রিসপি ফ্রাইড চিকেন ×১, ম্যাংগো লাচ্চি ×৩", itemsArr: [["ক্রিসপি ফ্রাইড চিকেন", 1], ["ম্যাংগো লাচ্চি", 3]], total: 1060, pay: "ক্যাশ অন ডেলিভারি" }
      ] },
    { id: "reservations", key: "bitebari-admin:reservations", prefix: "RV", emoji: "🍽️", label: "টেবিল রিজার্ভেশন", kpiLabel: "আজকের রিজার্ভেশন", title: "name",
      hint: "Website-এর রিজার্ভেশন form — কল করে কনফার্ম করুন, তারপর status বদলান।",
      statuses: [["new", "নতুন", "#1D4ED8"], ["confirmed", "কনফার্ম", "#15803D"], ["seated", "এসেছেন", "#7C3AED"], ["cancel", "বাতিল", "#B91C1C"]],
      cols: [["id", "নং", ""], ["name", "নাম", ""], ["date", "তারিখ", ""], ["time", "সময়", ""], ["guests", "কতজন", ""], ["t", "রিকোয়েস্ট", "time", 1]],
      detail: [["name", "নাম"], ["phone", "ফোন"], ["date", "তারিখ"], ["time", "সময়"], ["guests", "কতজন"]],
      seed: [
        { ago: 20, status: "new", name: "আসিফ মাহমুদ", phone: "01711000011", date: "আজ", time: "রাত ৮টা", guests: "৬ জন" },
        { ago: 95, status: "confirmed", name: "রুমানা হক", phone: "01711000012", date: "আজ", time: "সন্ধ্যা ৬টা", guests: "৪ জন" },
        { ago: 240, status: "confirmed", name: "শাহরিয়ার রহমান (অফিস পার্টি)", phone: "01711000013", date: "আগামীকাল", time: "দুপুর ১টা", guests: "১০+ জন (পার্টি)" },
        { ago: 600, status: "seated", name: "তানজিলা আফরোজ", phone: "01711000014", date: "গতকাল", time: "রাত ৮টা", guests: "২ জন" }
      ] }
  ]
};
