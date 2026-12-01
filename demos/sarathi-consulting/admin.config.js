// Sarathi Advisory admin panel — consultation রিকোয়েস্ট (contact form) আর Business Health Check ফলাফল এখানে আসে
window.ADMIN = {
  brand: "Sarathi Advisory", prefix: "sarathi", site: "index.html",
  colors: { line: "#0F766E", p: "#4A1426", p2: "#6B1E38", a: "#D4AF6A", onA: "#2B0C17" },
  mark: '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 18l7-12 7 12"/><path d="M8.5 13h7"/></svg>',
  chart: { section: "leads", field: "svcArr", title: "কোন সেবার চাহিদা বেশি" },
  finance: {
    mode: "invoice", months: 24, base: 500000, growth: 0.015, inflation: 0.004, target: 850000, projectAvg: 40000,
    // প্রজেক্টের সংখ্যা — ঈদের মাসে কম, বছর শেষে (audit মৌসুম) বেশি
    season: [1.1, 1.0, 0.4, 0.5, 0.95, 0.75, 0.95, 1.0, 1.0, 1.05, 1.1, 1.25],
    revName: "পরামর্শ ফি (retainer + প্রজেক্ট)", cogsName: "প্রজেক্টের সরাসরি খরচ", unit: "বিল",
    payHint: "Client-দের মাসিক retainer আর প্রজেক্টের বিল — কে দিয়েছেন, কার বাকি, কোনটা ৩০ দিনের বেশি বকেয়া।",
    expHint: "বেতন, অফিস ভাড়া, software, specialist fee — প্রতিটা খরচ লিখুন, লাভ-ক্ষতি নিজে থেকে হিসাব হবে।",
    methods: [["bank", "ব্যাংক ট্রান্সফার", 0], ["cheque", "চেক", 0], ["bkash", "bKash", 0], ["cash", "ক্যাশ", 0]],
    clients: [["Kashful Textiles", "Growth", 35000, 0], ["Jhinuk Foods", "Starter", 15000, 0], ["Dheu Retail", "Enterprise", 75000, 2], ["Shalik IT", "Growth", 35000, 0], ["Nokshi Exports", "Growth", 35000, 5], ["Moyna Pharma", "Starter", 15000, 0], ["Bokul Garments", "Enterprise", 75000, 9], ["Tara Furniture", "Starter", 15000, 3], ["Kodom Agro", "Growth", 35000, 12], ["Shapla Packaging", "Starter", 15000, 14], ["Megh Logistics", "Growth", 35000, 17]],
    projects: [["ISO 9001 প্রজেক্ট", 120000], ["Export readiness", 70000], ["HR policy প্রজেক্ট", 60000], ["ERP / POS বাস্তবায়ন", 100000], ["Business plan", 80000], ["Audit প্রস্তুতি", 50000]],
    projectClients: ["Shonali Leather", "Neelkantha Ceramics", "Chayabithi Tea", "Lohit Steel", "Dhanshiri Plastics", "Kashbon Foods", "Rongtuli Prints"],
    cats: [["specialist", "বাইরের specialist / auditor fee", "#B45309", 1], ["travel", "যাতায়াত ও সাইট ভিজিট", "#CA8A04", 1], ["salary", "Consultant ও স্টাফ বেতন", "#4A1426"], ["rent", "অফিস ভাড়া", "#1D4ED8"], ["utility", "বিদ্যুৎ, ইন্টারনেট", "#0E7490"], ["software", "Software ও subscription", "#7C3AED"], ["marketing", "মার্কেটিং", "#DB2777"], ["other", "অন্যান্য", "#9CA3AF"]],
    fixed: [["salary", 260000, 28, "৯ জন consultant ও স্টাফের বেতন"], ["rent", 85000, 5, "অফিস ভাড়া — ধানমন্ডি"], ["utility", 18000, 10, "বিদ্যুৎ + ইন্টারনেট বিল"], ["software", 15000, 8, "Accounting, CRM, Office 365"], ["marketing", 25000, 12, "LinkedIn / Facebook বিজ্ঞাপন, সেমিনার"], ["other", 10000, 20, "চা-নাস্তা, কুরিয়ার, অন্যান্য"]],
    variable: [["specialist", 0.12, "বাইরের lead auditor / আইনজীবী fee", 30], ["travel", 0.035, "কারখানা ভিজিট — গাড়ি, হোটেল", 30]],
    oneOff: [[3, "other", 85000, "নতুন ল্যাপটপ ৩টা"], [14, "marketing", 60000, "SME সেমিনার আয়োজন"]]
  },
  sections: [
    { id: "leads", key: "sarathi-admin:leads", prefix: "LD", emoji: "📅", label: "Consultation রিকোয়েস্ট", kpiLabel: "আজকের রিকোয়েস্ট", title: "name",
      hint: "Website-এর \"ফ্রি Consultation\" form — কল করুন, মিটিং ঠিক করুন, status বদলে follow-up রাখুন।",
      statuses: [["new", "নতুন", "#1D4ED8"], ["called", "কল করা হয়েছে", "#B45309"], ["meeting", "মিটিং ঠিক", "#7C3AED"], ["won", "Client হয়েছেন", "#15803D"], ["lost", "বাদ", "#6B7280"]],
      cols: [["id", "নং", ""], ["name", "নাম", ""], ["company", "প্রতিষ্ঠান", "", 1], ["service", "সেবা", ""], ["source", "কোথা থেকে", "", 1], ["t", "সময়", "time", 1]],
      detail: [["name", "নাম"], ["company", "প্রতিষ্ঠান"], ["phone", "ফোন"], ["service", "সেবা"], ["msg", "বার্তা"], ["source", "কোথা থেকে"]],
      seed: [
        { ago: 25, status: "new", name: "কামরুল ইসলাম", company: "Kashful Textiles", phone: "01611000001", service: "ISO ও Quality System", svcArr: [["ISO ও Quality System", 1]], msg: "আগামী মাসে buyer audit — ISO 9001 লাগবে।", source: "সেবার page: ISO" },
        { ago: 130, status: "called", name: "ফারজানা হক", company: "Jhinuk Foods", phone: "01611000002", service: "Finance ও Tax Compliance", svcArr: [["Finance ও Tax Compliance", 1]], msg: "VAT রিটার্নে দেরি হচ্ছে, মাসিক বুককিপিং দরকার।", source: "প্যাকেজ: Starter" },
        { ago: 400, status: "meeting", name: "রাশেদুল করিম", company: "Dheu Retail", phone: "01611000003", service: "Digital Transformation", svcArr: [["Digital Transformation", 1]], msg: "৩ শাখার stock মেলে না — POS চাই।", source: "Health Check (৩৩%)" },
        { ago: 1500, status: "won", name: "তাহমিনা চৌধুরী", company: "Shalik IT", phone: "01611000004", service: "HR ও Policy", svcArr: [["HR ও Policy", 1]], msg: "Salary band আর handbook।", source: "Contact page" },
        { ago: 2900, status: "lost", name: "মাসুদ রানা", company: "Nokshi Exports", phone: "01611000005", service: "Export Readiness", svcArr: [["Export Readiness", 1]], msg: "প্রথম export order-এর কাগজপত্র।", source: "সেবার page: Export" },
        { ago: 3100, status: "won", name: "সেলিনা পারভীন", company: "Jhinuk Foods", phone: "01611000006", service: "Business Strategy", svcArr: [["Business Strategy", 1]], msg: "নতুন শাখা খোলার পরিকল্পনা।", source: "Contact page" }
      ] },
    { id: "checks", key: "sarathi-admin:checks", prefix: "HC", emoji: "🩺", label: "Health Check ফলাফল", kpiLabel: "আজকের Health Check", title: "label",
      hint: "Website-এ যারা Business Health Check পুরো করেছেন — কম score মানে সম্ভাব্য client।",
      statuses: [["new", "নতুন", "#1D4ED8"], ["followed", "যোগাযোগ করা হয়েছে", "#15803D"]],
      cols: [["id", "নং", ""], ["label", "স্কোর", ""], ["recs", "যা দরকার", "", 1], ["t", "সময়", "time"]],
      detail: [["label", "স্কোর"], ["recs", "সাজেশন"]],
      seed: [
        { ago: 50, status: "new", label: "স্কোর ৩৩%", recs: "Finance ও Tax, Digital, ISO" },
        { ago: 700, status: "followed", label: "স্কোর ৬৭%", recs: "HR ও Policy, Business Strategy" },
        { ago: 2000, status: "new", label: "স্কোর ৮৩%", recs: "ISO ও Quality System" }
      ] }
  ]
};
