// Prosar Consulting admin panel — consultation বুকিং (calendar), চাকরির আবেদন, Growth Calculator lead আর newsletter subscriber এখানে আসে
window.ADMIN = {
  brand: "Prosar Consulting", prefix: "prosar", site: "index.html",
  colors: { line: "#0F766E", p: "#0A1A3F", p2: "#13265C", a: "#1F4FE0", onA: "#FFFFFF" },
  mark: '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 18l5-5 4 3 7-8"/><path d="M15 8h5v5"/></svg>',
  chart: { section: "bookings", field: "svcArr", title: "কোন সেবার চাহিদা বেশি" },
  finance: {
    mode: "invoice", months: 24, base: 2800000, growth: 0.012, inflation: 0.004, target: 5000000, projectAvg: 200000,
    // প্রজেক্টের সংখ্যা — ঈদের মাসে কম, বছরের শেষ আর শুরুতে (budget মৌসুম) বেশি
    season: [1.15, 1.05, 0.55, 0.6, 1.0, 0.8, 0.95, 1.0, 1.05, 1.1, 1.15, 1.2],
    revName: "Consulting fee (retainer + প্রজেক্ট)", cogsName: "প্রজেক্টের সরাসরি খরচ", unit: "বিল",
    payHint: "Client-দের মাসিক retainer আর প্রজেক্টের ধাপের বিল — কে দিয়েছেন, কার বাকি, কোনটা ৩০ দিনের বেশি বকেয়া।",
    expHint: "বেতন, অফিস ভাড়া, software, বাইরের বিশেষজ্ঞ — প্রতিটা খরচ লিখুন, লাভ-ক্ষতি নিজে থেকে হিসাব হবে।",
    methods: [["bank", "ব্যাংক ট্রান্সফার", 0], ["cheque", "চেক", 0], ["bkash", "bKash", 0], ["cash", "ক্যাশ", 0]],
    clients: [["Shishir Pharmaceuticals", "Operations retainer", 350000, 0], ["Bazarghor Superstore", "Digital retainer", 300000, 4], ["Shikha Fintech", "CFO advisory", 200000, 10], ["Meghdut Logistics", "Strategy retainer", 250000, 0], ["Torongo Foods", "Growth retainer", 180000, 2], ["Pakhi Steel", "Operations retainer", 400000, 6], ["Dighi Textiles", "People retainer", 150000, 0], ["Kolom Education", "Strategy retainer", 150000, 13], ["Nilgiri Ceramics", "Finance retainer", 220000, 16]],
    projects: [["Growth strategy প্রজেক্ট", 600000], ["Operations দক্ষতা প্রজেক্ট", 700000], ["Valuation ও fundraising", 500000], ["ERP / data dashboard", 800000], ["Market entry feasibility", 450000], ["Org design ও KPI", 400000]],
    projectClients: ["Sabuj Agro", "Nodi Shipping", "Akash Telecom Towers", "Rangdhanu Garments", "Shonar Tori Hotels", "Prantik Hospital", "Joba Cosmetics"],
    cats: [["specialist", "বাইরের বিশেষজ্ঞ / survey fee", "#B45309", 1], ["travel", "যাতায়াত ও সাইট ভিজিট", "#CA8A04", 1], ["salary", "Consultant ও স্টাফ বেতন", "#0A1A3F"], ["rent", "অফিস ভাড়া", "#1D4ED8"], ["utility", "বিদ্যুৎ, ইন্টারনেট", "#0E7490"], ["software", "Software ও data subscription", "#7C3AED"], ["marketing", "মার্কেটিং ও ইভেন্ট", "#DB2777"], ["other", "অন্যান্য", "#9CA3AF"]],
    fixed: [["salary", 2400000, 28, "৪৮ জন consultant ও স্টাফের বেতন"], ["rent", 400000, 5, "অফিস ভাড়া — গুলশান-২"], ["utility", 60000, 10, "বিদ্যুৎ + ইন্টারনেট বিল"], ["software", 80000, 8, "Office 365, CRM, Power BI, market data"], ["marketing", 120000, 12, "LinkedIn বিজ্ঞাপন, CEO roundtable"], ["other", 50000, 20, "চা-নাস্তা, কুরিয়ার, অন্যান্য"]],
    variable: [["specialist", 0.06, "বাইরের বিশেষজ্ঞ, field survey টিম", 30], ["travel", 0.04, "কারখানা ভিজিট — গাড়ি, হোটেল, বিমান", 30]],
    oneOff: [[5, "other", 450000, "নতুন ল্যাপটপ ১০টা"], [15, "marketing", 350000, "বার্ষিক Growth Summit আয়োজন"]]
  },
  sections: [
    { id: "bookings", key: "prosar-admin:bookings", prefix: "BK", emoji: "📅", label: "Consultation বুকিং", kpiLabel: "আজকের বুকিং", title: "name",
      hint: "Website-এর calendar থেকে বুক করা মিটিং — তারিখ, সময় আর অফিস/online দেখে নিশ্চিত করুন।",
      statuses: [["new", "নতুন", "#1D4ED8"], ["confirmed", "নিশ্চিত", "#B45309"], ["done", "মিটিং হয়েছে", "#7C3AED"], ["won", "Client হয়েছেন", "#15803D"], ["lost", "বাদ", "#6B7280"]],
      cols: [["id", "নং", ""], ["name", "নাম", ""], ["company", "প্রতিষ্ঠান", "", 1], ["service", "সেবা", ""], ["when", "মিটিং", ""], ["mode", "কোথায়", "", 1]],
      detail: [["name", "নাম"], ["company", "প্রতিষ্ঠান"], ["phone", "ফোন"], ["service", "সেবা"], ["when", "মিটিংয়ের সময়"], ["mode", "কোথায়"], ["msg", "বার্তা"]],
      seed: [
        { ago: 35, status: "new", name: "সাইফুল আলম", company: "Sabuj Agro", phone: "01711000001", service: "Market Entry ও Expansion", svcArr: [["Market Entry ও Expansion", 1]], when: "রবিবার, ৬ ডিসেম্বর · ১১:৩০ AM", mode: "অফিসে", msg: "Export বাজারে যেতে চাই — কোন দেশ দিয়ে শুরু?" },
        { ago: 240, status: "confirmed", name: "নাজনীন সুলতানা", company: "Prantik Hospital", phone: "01711000002", service: "Digital ও AI Transformation", svcArr: [["Digital ও AI Transformation", 1]], when: "সোমবার, ৭ ডিসেম্বর · ০৩:৩০ PM", mode: "Online ভিডিও কল", msg: "Patient data আর billing এক system-এ চাই।" },
        { ago: 1300, status: "done", name: "আবীর হাসান", company: "Nodi Shipping", phone: "01711000003", service: "Strategy ও Growth", svcArr: [["Strategy ও Growth", 1]], when: "বুধবার, ২ ডিসেম্বর · ১০:০০ AM", mode: "অফিসে", msg: "৫ বছরের plan board-এ দিতে হবে।" },
        { ago: 4300, status: "won", name: "রুমানা আক্তার", company: "Rangdhanu Garments", phone: "01711000004", service: "Operations Excellence", svcArr: [["Operations Excellence", 1]], when: "রবিবার, ২৯ নভেম্বর · ০২:০০ PM", mode: "অফিসে", msg: "Line efficiency বাড়াতে চাই।" },
        { ago: 7000, status: "lost", name: "তারেক মাহমুদ", company: "Joba Cosmetics", phone: "01711000005", service: "Finance ও Fundraising", svcArr: [["Finance ও Fundraising", 1]], when: "মঙ্গলবার, ২৪ নভেম্বর · ১১:৩০ AM", mode: "Online ভিডিও কল", msg: "বিনিয়োগ খুঁজছি।" },
        { ago: 9000, status: "won", name: "ইশরাত জাহান", company: "Shonar Tori Hotels", phone: "01711000006", service: "Leadership ও Organization", svcArr: [["Leadership ও Organization", 1]], when: "রবিবার, ২২ নভেম্বর · ০৫:০০ PM", mode: "অফিসে", msg: "Manager-দের leadership training।" }
      ] },
    { id: "calcs", key: "prosar-admin:calcs", prefix: "GC", emoji: "📈", label: "Growth Calculator lead", kpiLabel: "আজকের calculator lead", title: "name",
      hint: "Growth Calculator-এ হিসাব করে যারা কল চেয়েছেন — বাড়তি লাভ বেশি মানে আগ্রহী client।",
      statuses: [["new", "নতুন", "#1D4ED8"], ["called", "কল করা হয়েছে", "#B45309"], ["booked", "মিটিং বুক", "#15803D"]],
      cols: [["id", "নং", ""], ["name", "নাম", ""], ["rev", "বর্তমান আয়", "", 1], ["target", "লক্ষ্য", ""], ["extra", "৩ বছরে বাড়তি লাভ", ""], ["t", "সময়", "time", 1]],
      detail: [["name", "নাম"], ["phone", "ফোন"], ["rev", "বর্তমান বার্ষিক আয়"], ["target", "প্রবৃদ্ধির লক্ষ্য"], ["y3", "৩ বছর পরে আয়"], ["extra", "৩ বছরে বাড়তি লাভ"]],
      seed: [
        { ago: 80, status: "new", name: "মেহেদী হাসান", phone: "01811000001", rev: "৳২৫ কোটি", target: "২০%", y3: "৳৪৩.২ কোটি", extra: "৳৩.৫ কোটি" },
        { ago: 900, status: "called", name: "সাদিয়া রহমান", phone: "01811000002", rev: "৳৮ কোটি", target: "৩০%", y3: "৳১৭.৬ কোটি", extra: "৳২.১ কোটি" },
        { ago: 3000, status: "booked", name: "জাহিদ ইকবাল", phone: "01811000003", rev: "৳৬০ লাখ", target: "২৫%", y3: "৳১.১৭ কোটি", extra: "৳১৯.৪ লাখ" }
      ] },
    { id: "apps", key: "prosar-admin:apps", prefix: "AP", emoji: "💼", label: "চাকরির আবেদন", kpiLabel: "আজকের আবেদন", title: "name",
      hint: "Careers page থেকে আসা আবেদন — CV দেখে shortlist করুন।",
      statuses: [["new", "নতুন", "#1D4ED8"], ["short", "Shortlist", "#B45309"], ["interview", "Interview", "#7C3AED"], ["hired", "নিয়োগ", "#15803D"], ["rejected", "বাদ", "#6B7280"]],
      cols: [["id", "নং", ""], ["name", "নাম", ""], ["position", "পদ", ""], ["email", "ইমেইল", "", 1], ["t", "সময়", "time", 1]],
      detail: [["name", "নাম"], ["phone", "ফোন"], ["email", "ইমেইল"], ["position", "পদ"], ["cv", "CV"]],
      seed: [
        { ago: 150, status: "new", name: "ফাহিম মুনতাসির", phone: "01911000001", email: "fahim@example.com", position: "Business Analyst", posArr: [["Business Analyst", 1]], cv: "https://linkedin.com/in/demo" },
        { ago: 1800, status: "short", name: "নুসাইবা তাবাসসুম", phone: "01911000002", email: "nusaiba@example.com", position: "Finance Associate — Valuation", posArr: [["Finance Associate — Valuation", 1]], cv: "https://drive.google.com/demo" },
        { ago: 5200, status: "interview", name: "রিফাত চৌধুরী", phone: "01911000003", email: "rifat@example.com", position: "Senior Consultant — Strategy", posArr: [["Senior Consultant — Strategy", 1]], cv: "https://linkedin.com/in/demo2" }
      ] },
    { id: "subs", key: "prosar-admin:subs", prefix: "NL", emoji: "✉️", label: "Newsletter subscriber", kpiLabel: "আজকের subscriber", title: "email",
      hint: "Footer-এর newsletter form থেকে — মাসিক ইমেইলের তালিকা।",
      statuses: [["new", "Active", "#15803D"], ["unsub", "Unsubscribed", "#6B7280"]],
      cols: [["id", "নং", ""], ["email", "ইমেইল", ""], ["page", "কোন page থেকে", "", 1], ["t", "সময়", "time"]],
      detail: [["email", "ইমেইল"], ["page", "কোন page থেকে"]],
      seed: [
        { ago: 60, status: "new", email: "ceo@sabujagro.example", page: "Smart Business Growth" },
        { ago: 2200, status: "new", email: "cfo@nodishipping.example", page: "Insights" },
        { ago: 6000, status: "unsub", email: "info@joba.example", page: "Growth Calculator" }
      ] }
  ]
};
