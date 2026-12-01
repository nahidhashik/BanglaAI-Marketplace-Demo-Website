// Toastiwala owner panel — website-এর WhatsApp অর্ডার message আর অফার subscriber এখানে আসে
window.ADMIN = {
  brand: "Toastiwala", prefix: "toastiwala", site: "index.html",
  colors: { p: "#2A2108", p2: "#3D3110", a: "#FFC21A", onA: "#2A2108" },
  mark: '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 19L12 5l8 14z"/><path d="M6.5 15h11"/><path d="M8.5 11.5h7"/></svg>',
  chart: { section: "orders", field: "itemsArr", title: "সবচেয়ে জনপ্রিয় ফিলিং / আইটেম" },
  sections: [
    { id: "orders", key: "toastiwala-admin:orders", prefix: "TW", emoji: "💬", label: "WhatsApp অর্ডার", kpiLabel: "আজকের অর্ডার", amount: "total", amountLabel: "আজকের বিক্রি", cancel: "cancel", title: "name",
      hint: "Website-এ \"WhatsApp-এ অর্ডার\" চাপলে যে message তৈরি হয় — তার হিসাব। কনফার্ম হলে status বদলান।",
      statuses: [["new", "নতুন", "#1D4ED8"], ["confirmed", "কনফার্ম", "#0F766E"], ["making", "বানানো হচ্ছে", "#B45309"], ["done", "ডেলিভারি হয়েছে", "#15803D"], ["cancel", "বাতিল", "#B91C1C"]],
      cols: [["id", "নং", ""], ["name", "কাস্টমার", ""], ["type", "ধরন", "", 1], ["summary", "অর্ডার", "", 1], ["total", "দাম", "money"], ["t", "সময়", "time", 1]],
      detail: [["name", "কাস্টমার"], ["phone", "ফোন"], ["type", "ধরন"], ["summary", "অর্ডার"], ["total", "দাম (ডেলিভারিসহ)", "money"]],
      seed: [
        { ago: 4, status: "new", name: "রিয়াদ হোসেন", phone: "01811000001", type: "নিজে বানানো", summary: "ব্রিওশ বান + গ্রিলড চিকেন + এক্সট্রা চিজ, লার্জ × ২", itemsArr: [["গ্রিলড চিকেন", 2], ["এক্সট্রা চিজ", 2]], total: 700 },
        { ago: 18, status: "making", name: "সাদিয়া পারভীন", phone: "01811000002", type: "মেনু", summary: "ক্লাসিক ক্লাব × ২", itemsArr: [["ক্লাসিক ক্লাব", 2]], total: 680 },
        { ago: 35, status: "confirmed", name: "তৌহিদ রহমান", phone: "01811000003", type: "সপ্তাহের অফার", summary: "লোডেড বিফ সাব + ফ্রাই + ড্রিংক", itemsArr: [["স্মোকি বিফ", 1], ["ফ্রাই", 1]], total: 530 },
        { ago: 62, status: "done", name: "নুসরাত জাহান মিম", phone: "01811000004", type: "কম্বো", summary: "আড্ডার কম্বো — ২ স্যান্ডউইচ + ২ কোল্ড কফি + ফ্রি ফ্রাই", itemsArr: [["চিকেন টিক্কা", 2], ["ফ্রাই", 1]], total: 780 },
        { ago: 90, status: "done", name: "আরমান খান", phone: "01811000005", type: "নিজে বানানো", summary: "মাল্টিগ্রেন + ভেজি + ডিম, রেগুলার × ১", itemsArr: [["ভেজি", 1], ["ডিম", 1]], total: 240 },
        { ago: 140, status: "done", name: "মাহফুজা আক্তার", phone: "01811000006", type: "মেনু", summary: "চিকেন টিক্কা গ্রিল × ৩", itemsArr: [["চিকেন টিক্কা", 3]], total: 870 },
        { ago: 200, status: "cancel", name: "সাকিব আহমেদ", phone: "01811000007", type: "মেনু", summary: "ডিম-চিজ ব্রেকফাস্ট × ১", itemsArr: [["ডিম-চিজ", 1]], total: 230 }
      ] },
    { id: "subs", key: "toastiwala-admin:subs", prefix: "SB", emoji: "📩", label: "অফার subscriber", kpiLabel: "আজ নতুন subscriber", title: "phone",
      hint: "\"নতুন অফার সবার আগে\" form-এ যারা নম্বর দিয়েছেন — সপ্তাহের অফার SMS পাঠানোর তালিকা।",
      statuses: [["new", "নতুন", "#1D4ED8"], ["sent", "অফার পাঠানো হয়েছে", "#15803D"], ["unsub", "বাদ দিয়েছেন", "#6B7280"]],
      cols: [["id", "নং", ""], ["phone", "মোবাইল", ""], ["source", "কোথা থেকে", "", 1], ["t", "সময়", "time"]],
      detail: [["phone", "মোবাইল"], ["source", "কোথা থেকে"]],
      seed: [
        { ago: 30, status: "new", phone: "01911000001", source: "Website — অফার form" },
        { ago: 300, status: "sent", phone: "01911000002", source: "Website — অফার form" },
        { ago: 900, status: "sent", phone: "01911000003", source: "Website — অফার form" }
      ] }
  ]
};
