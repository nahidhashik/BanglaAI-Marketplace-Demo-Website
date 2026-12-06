// ক্লাসঘর admin panel — ভিডিও লাইব্রেরি (upload: video + ebook + guideline), subscription, শিক্ষার্থী, সমস্যা রিপোর্ট + পুরো হিসাব
window.ADMIN = {
  brand: "ক্লাসঘর", prefix: "classghor", site: "index.html",
  colors: { line: "#17182F", p: "#17182F", p2: "#232551", a: "#CF4410", onA: "#FFFFFF" },
  mark: '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="4" width="18" height="13" rx="2"/><path d="M10 8.5v5l4-2.5z" fill="currentColor"/><path d="M8 21h8"/></svg>',
  chart: { section: "subs", field: "plan", title: "কোন plan বেশি নেওয়া হচ্ছে" },
  cusEmoji: "🎓", cusLabel: "শিক্ষার্থী",
  content: {
    id: "lib", emoji: "🎬", label: "ভিডিও লাইব্রেরি",
    hint: "নতুন ক্লাস upload করুন — ভিডিও (MP4 ফাইল বা YouTube/লিংক), সাথে ebook PDF আর learning guideline (লক্ষ্য, ধাপ, practice task)। Publish করলেই website-এ দেখা যাবে। কোনো ভিডিও লুকাতে বা ফ্রি/Pro বদলাতে পারবেন।",
    key: "classghor-admin:lib", live: "classghor-admin:lib-live", db: "classghor-media",
    groups: [["excel", "Excel দিয়ে অফিসের কাজ"], ["design", "Canva দিয়ে Graphics Design"], ["english", "Spoken English: প্রতিদিনের কথা"], ["freelance", "Freelancing শুরু"], ["python", "Python প্রোগ্রামিং বেসিক"], ["fbmarketing", "F-commerce-এর জন্য Facebook Marketing"]],
    page: r => "watch-" + r.id + ".html", upPage: "watch.html",
    seed: [{"id": "excel-1", "title": "Excel-এর ঘর চেনা: cell, row, column", "group": "excel", "dur": "09:12", "free": true, "views": 1240, "hasEbook": true, "t": 0}, {"id": "excel-2", "title": "SUM, AVERAGE আর IF — হিসাব নিজে থেকে", "group": "excel", "dur": "11:40", "free": false, "views": 860, "hasEbook": true, "t": 0}, {"id": "excel-3", "title": "Chart আর মাসিক report", "group": "excel", "dur": "13:05", "free": false, "views": 610, "hasEbook": true, "t": 0}, {"id": "design-1", "title": "Design-এর ৪টা নিয়ম", "group": "design", "dur": "08:45", "free": true, "views": 980, "hasEbook": true, "t": 0}, {"id": "design-2", "title": "Canva-তে Facebook post বানানো", "group": "design", "dur": "12:20", "free": false, "views": 540, "hasEbook": true, "t": 0}, {"id": "design-3", "title": "সহজ logo আর brand kit", "group": "design", "dur": "10:58", "free": false, "views": 420, "hasEbook": true, "t": 0}, {"id": "english-1", "title": "নিজের পরিচয় দেওয়া", "group": "english", "dur": "07:30", "free": true, "views": 1510, "hasEbook": true, "t": 0}, {"id": "english-2", "title": "অফিসে দরকারি ইংরেজি", "group": "english", "dur": "09:55", "free": false, "views": 720, "hasEbook": true, "t": 0}, {"id": "english-3", "title": "ফোনে কথা বলা", "group": "english", "dur": "08:40", "free": false, "views": 480, "hasEbook": true, "t": 0}, {"id": "freelance-1", "title": "কোন skill দিয়ে শুরু করবেন", "group": "freelance", "dur": "10:10", "free": true, "views": 690, "hasEbook": true, "t": 0}, {"id": "freelance-2", "title": "Profile আর gig সাজানো", "group": "freelance", "dur": "12:35", "free": false, "views": 450, "hasEbook": true, "t": 0}, {"id": "freelance-3", "title": "Client-এর সাথে কথা ও প্রথম অর্ডার", "group": "freelance", "dur": "11:15", "free": false, "views": 300, "hasEbook": true, "t": 0}, {"id": "python-1", "title": "প্রথম program: print()", "group": "python", "dur": "09:30", "free": true, "views": 1130, "hasEbook": true, "t": 0}, {"id": "python-2", "title": "Variable আর হিসাব", "group": "python", "dur": "11:05", "free": false, "views": 640, "hasEbook": true, "t": 0}, {"id": "python-3", "title": "if-else আর loop", "group": "python", "dur": "13:40", "free": false, "views": 410, "hasEbook": true, "t": 0}, {"id": "fbmarketing-1", "title": "বিক্রির জন্য page সাজানো", "group": "fbmarketing", "dur": "08:55", "free": true, "views": 880, "hasEbook": true, "t": 0}, {"id": "fbmarketing-2", "title": "৩০ দিনের post plan", "group": "fbmarketing", "dur": "10:45", "free": false, "views": 530, "hasEbook": true, "t": 0}, {"id": "fbmarketing-3", "title": "কম বাজেটে boost", "group": "fbmarketing", "dur": "12:15", "free": false, "views": 370, "hasEbook": true, "t": 0}]
  },
  lms: {
    prog: "classghor-prog", quiz: "classghor-quiz", notes: "classghor-notes", reportSec: "reports",
    renew: { section: "subs", active: "active", key: "classghor-admin:renew", soon: 5, days: { "মাসিক": 30, "বার্ষিক": 365, "বাৎসরিক": 365 }, code: "BACK20" },
    notices: { key: "classghor-admin:notices", live: "classghor-admin:notices-live", seed: [
      { ago: 180, title: "নতুন কোর্স আসছে: Google Sheets", msg: "আগামী সপ্তাহে ৫টা নতুন ভিডিও — Pro সদস্যরা আগে পাবেন।", link: "courses.html", banner: false },
      { ago: 30, title: "বিজয় দিবসের ছাড় — বার্ষিক Pro-তে ৳৫০০ কম", msg: "Code BIJOY500 — ১৬ ডিসেম্বর পর্যন্ত।", link: "plans.html", banner: true } ] },
    coupons: { key: "classghor-admin:coupons", live: "classghor-admin:coupons-live",
      seedUsed: { NEW20: 46, YEAR500: 18, BIJOY500: 7, BACK20: 12 },
      seed: [
        { code: "NEW20", type: "pct", val: 20, plan: "pro", until: 0, limit: 0, note: "নতুন শিক্ষার্থী — প্রথম মাস" },
        { code: "BIJOY500", type: "tk", val: 500, plan: "year", until: new Date(new Date().getFullYear(), 11, 16, 23, 59).getTime(), limit: 200, note: "বিজয় দিবস campaign" },
        { code: "YEAR500", type: "tk", val: 500, plan: "year", until: 0, limit: 0, note: "বার্ষিক plan-এ সবসময়" },
        { code: "BACK20", type: "pct", val: 20, plan: "all", until: 0, limit: 0, note: "মেয়াদ শেষ হওয়া শিক্ষার্থী ফেরানো" } ] }
  },
  finance: {
    mode: "retail", months: 24, base: 420000, growth: 0.05, inflation: 0.004, target: 800000, avgOrder: 299,
    // ভর্তি/পরীক্ষার পর (জানুয়ারি, জুলাই) আর ঈদের পরে নতুন subscription বেশি
    season: [1.35, 1.1, 1.0, 0.9, 1.0, 0.95, 1.25, 1.1, 1.0, 0.95, 1.05, 1.15],
    week: [1.1, 1.05, 1, 1, 0.9, 1.2, 1.15],
    dayLabel: "Website subscription", revName: "Subscription আয়", cogsName: "Server, video hosting ও payment চার্জ", unit: "subscription",
    payHint: "bKash/Nagad/Card-এ আসা subscription-এর টাকা — প্রতিদিনের সব আয় এক জায়গায়।",
    expHint: "Instructor সম্মানী, ভিডিও শুটিং-এডিটিং, server, Facebook ad — প্রতিটা খরচ লিখুন, লাভ-ক্ষতি নিজে থেকে হিসাব হবে।",
    methods: [["bkash", "bKash", 0.58], ["nagad", "Nagad", 0.24], ["card", "Card", 0.12], ["rocket", "Rocket", 0.06]],
    refundRate: 0.03, refundWhy: ["ভুল করে দুবার pay", "ভিডিও চলেনি", "ভুল plan নিয়েছেন"],
    cats: [["hosting", "Server ও video hosting", "#2563EB", 1], ["fees", "Payment gateway চার্জ", "#CA8A04", 1], ["instructor", "Instructor সম্মানী", "#B4461A"], ["production", "শুটিং ও এডিটিং", "#7C3AED"], ["marketing", "Facebook ও YouTube ad", "#0866FF"], ["salary", "স্টাফ বেতন", "#0C6F73"], ["rent", "Studio ভাড়া", "#1D4E89"], ["other", "অন্যান্য", "#94A3B8"]],
    fixed: [["instructor", 80000, 5, "৪ জন instructor-এর মাসিক সম্মানী"], ["salary", 55000, 28, "Support + editor (২ জন)"], ["rent", 25000, 5, "ছোট recording studio"], ["other", 5000, 20, "Domain, email, অন্যান্য"]],
    variable: [["hosting", 0.06, "Video streaming ও storage", 10], ["fees", 0.018, "bKash/Nagad/Card চার্জ", 7], ["marketing", 0.15, "Facebook/YouTube ad", 7], ["production", 0.05, "নতুন ভিডিও এডিট", 14]],
    oneOff: [[6, "production", 90000, "ক্যামেরা, mic আর light"], [15, "marketing", 50000, "নতুন কোর্স launch campaign"]],
    source: { section: "subs", amount: "amount", paid: ["active"], due: ["new"], method: "method" }
  },
  sections: [
    { id: "subs", key: "classghor-admin:subs", prefix: "SB", emoji: "💳", label: "Subscription", kpiLabel: "আজকের subscription", title: "name", amount: "amount", amountLabel: "আজকের আয়", cancel: "cancel",
      hint: "Plans page থেকে আসা Pro request। bKash/Nagad-এর Trx ID মিলিয়ে দেখে 'চালু' করুন — শিক্ষার্থী তখন সব ভিডিও, ebook আর গাইডলাইন পাবে।",
      statuses: [["new", "Trx যাচাই বাকি", "#1D4ED8"], ["active", "চালু", "#15803D"], ["expired", "মেয়াদ শেষ", "#B45309"], ["cancel", "বাতিল", "#6B7280"]],
      cols: [["id", "নং", ""], ["name", "শিক্ষার্থী", ""], ["plan", "Plan", ""], ["amount", "টাকা", "money"], ["coupon", "Coupon", "", 1], ["method", "মাধ্যম", "", 1], ["trx", "Trx ID", "", 1]],
      detail: [["name", "নাম"], ["phone", "ফোন"], ["plan", "Plan"], ["list", "আসল দাম", "money"], ["coupon", "Coupon"], ["amount", "দিয়েছেন", "money"], ["method", "মাধ্যম"], ["trx", "Trx ID"]],
      seed: [{"ago": 25, "status": "new", "name": "তানভীর হাসান", "phone": "01712000101", "plan": "Pro মাসিক", "amount": 299, "method": "bKash", "trx": "BK7Q2M81"}, {"ago": 140, "status": "active", "name": "সুমাইয়া ইসলাম", "phone": "01712000102", "plan": "বাৎসরিক", "amount": 2490, "method": "Nagad", "trx": "NG4T8K20"}, {"ago": 900, "status": "active", "name": "রাকিব উদ্দিন", "phone": "01712000103", "plan": "Pro মাসিক", "amount": 299, "method": "bKash", "trx": "BK2X9P44"}, {"ago": 2600, "status": "active", "name": "মিতু আক্তার", "phone": "01712000104", "plan": "Pro মাসিক", "amount": 299, "method": "Card", "trx": "CD-551209"}, {"ago": 9000, "status": "expired", "name": "জাহিদ হোসেন", "phone": "01712000105", "plan": "Pro মাসিক", "amount": 299, "method": "bKash", "trx": "BK0L3H17"}, {"ago": 38500, "status": "active", "name": "ফাহিম মুনতাসির", "phone": "01712000106", "plan": "Pro মাসিক", "amount": 299, "method": "bKash", "trx": "BK6P1R55"}, {"ago": 41200, "status": "active", "name": "লামিয়া হক", "phone": "01712000107", "plan": "Pro মাসিক", "amount": 239, "list": 299, "coupon": "NEW20", "method": "Nagad", "trx": "NG2W8E31"}, {"ago": 47500, "status": "active", "name": "সাকিব আল মামুন", "phone": "01712000108", "plan": "Pro মাসিক", "amount": 299, "method": "bKash", "trx": "BK9K4T08"}, {"ago": 520000, "status": "active", "name": "তাসনিম জাহান", "phone": "01712000109", "plan": "Pro বার্ষিক", "amount": 1990, "list": 2490, "coupon": "YEAR500", "method": "Card", "trx": "CD-480211"}] },
    { id: "students", key: "classghor-admin:students", prefix: "ST", emoji: "🎓", label: "নতুন শিক্ষার্থী", kpiLabel: "আজ নতুন account", title: "name",
      hint: "Login page থেকে account খোলা শিক্ষার্থী। ফোন করে স্বাগত জানান বা Pro offer দিন।",
      statuses: [["new", "নতুন", "#1D4ED8"], ["called", "কল করা হয়েছে", "#15803D"]],
      cols: [["id", "নং", ""], ["name", "নাম", ""], ["phone", "ফোন", ""], ["plan", "Plan", "", 1], ["t", "সময়", "time", 1]],
      detail: [["name", "নাম"], ["phone", "ফোন"], ["email", "Email"], ["plan", "Plan"]],
      seed: [{"ago": 60, "status": "new", "name": "আরিফা খানম", "phone": "01913000201", "plan": "ফ্রি"}, {"ago": 400, "status": "called", "name": "শুভ দাস", "phone": "01913000202", "plan": "ফ্রি"}, {"ago": 1500, "status": "called", "name": "মাহমুদা রহমান", "phone": "01913000203", "plan": "Pro"}] },
    { id: "reports", key: "classghor-admin:reports", prefix: "RP", emoji: "🚩", label: "সমস্যা রিপোর্ট", kpiLabel: "আজকের রিপোর্ট", title: "lesson",
      hint: "শিক্ষার্থীরা কোন ভিডিওতে কী সমস্যা পেয়েছে — ভিডিও চলে না, শব্দ নেই, ebook খোলে না, ভুল তথ্য। ঠিক করে 'সমাধান হয়েছে' দিন।",
      statuses: [["new", "নতুন", "#B91C1C"], ["working", "দেখা হচ্ছে", "#B45309"], ["fixed", "সমাধান হয়েছে", "#15803D"]],
      cols: [["id", "নং", ""], ["lesson", "ভিডিও", ""], ["kind", "সমস্যা", ""], ["name", "কে জানালো", "", 1], ["t", "সময়", "time", 1]],
      detail: [["lesson", "ভিডিও"], ["kind", "সমস্যা"], ["msg", "বিস্তারিত"], ["name", "নাম"], ["phone", "ফোন"]],
      seed: [{"ago": 35, "status": "new", "lesson": "Chart আর মাসিক report", "kind": "শব্দ নেই / কম", "name": "রাকিব উদ্দিন", "phone": "01712000103", "msg": "৪ মিনিটের পর থেকে শব্দ খুব কম।"}, {"ago": 1300, "status": "fixed", "lesson": "Python কেন, প্রথম program", "kind": "Ebook খোলে না", "name": "সুমাইয়া ইসলাম", "phone": "01712000102", "msg": "Ebook download হচ্ছে না।"}] },
    { id: "certs", key: "classghor-admin:certs", prefix: "CT", emoji: "🏅", label: "Certificate", kpiLabel: "আজকের certificate", title: "name",
      hint: "কোর্স শেষ করে শিক্ষার্থী certificate নিলে এখানে আসে। যাচাই করে 'পাঠানো হয়েছে' দিন — চাইলে LinkedIn-এ share করার জন্য PDF পাঠান।",
      statuses: [["new", "নতুন", "#1D4ED8"], ["sent", "পাঠানো হয়েছে", "#15803D"]],
      cols: [["id", "নং", ""], ["name", "শিক্ষার্থী", ""], ["course", "কোর্স", ""], ["phone", "ফোন", "", 1], ["t", "সময়", "time", 1]],
      detail: [["name", "নাম"], ["phone", "ফোন"], ["course", "কোর্স"]],
      seed: [{"ago": 300, "status": "new", "name": "সুমাইয়া ইসলাম", "phone": "01712000102", "course": "Excel দিয়ে অফিসের কাজ"}, {"ago": 4300, "status": "sent", "name": "মিতু আক্তার", "phone": "01712000104", "course": "Canva দিয়ে Graphics Design"}] },
    { id: "msgs", key: "classghor-admin:msgs", prefix: "MS", emoji: "💬", label: "বার্তা", kpiLabel: "আজকের বার্তা", title: "name",
      hint: "সাহায্য page-এর প্রশ্ন — payment, কোর্স, certificate।",
      statuses: [["new", "নতুন", "#1D4ED8"], ["replied", "উত্তর দেওয়া হয়েছে", "#15803D"]],
      cols: [["id", "নং", ""], ["name", "নাম", ""], ["topic", "বিষয়", ""], ["msg", "বার্তা", "", 1], ["t", "সময়", "time", 1]],
      detail: [["name", "নাম"], ["phone", "ফোন"], ["topic", "বিষয়"], ["msg", "বার্তা"]],
      seed: [{"ago": 80, "status": "new", "name": "নাদিয়া পারভীন", "phone": "01815000301", "topic": "Payment", "msg": "bKash-এ টাকা পাঠিয়েছি, Pro এখনো চালু হয়নি।"}, {"ago": 2400, "status": "replied", "name": "ইমন সরকার", "phone": "01815000302", "topic": "Certificate", "msg": "Certificate-এ নাম বদলানো যাবে?"}] }
  ]
};
