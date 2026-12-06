// উদ্যোগ — Business OS. Demo catalog: আহমেদ গ্যাজেট হাউস (মোবাইল অ্যাক্সেসরিজ ও গ্যাজেট)। সব নাম কাল্পনিক, কোনো brand নেই।
window.UDYOG_CATALOG = {
  biz: { bn: "আহমেদ গ্যাজেট হাউস", en: "Ahmed Gadget House", phone: "01XXX-XXXXXX", wa: "01711000300", addr: { bn: "দোকান ১২, মিরপুর ১০ গোলচত্বর, ঢাকা (demo)", en: "Shop 12, Mirpur 10 Circle, Dhaka (demo)" } },
  warehouses: [
    { id: "W1", bn: "দোকান — মিরপুর ১০", en: "Shop — Mirpur 10", short: { bn: "দোকান", en: "Shop" } },
    { id: "W2", bn: "স্টক রুম", en: "Stock room", short: { bn: "স্টক রুম", en: "Stock room" } }
  ],
  cats: [
    { id: "charger", bn: "চার্জার ও অ্যাডাপ্টার", en: "Chargers & adapters", c: "#B45309" },
    { id: "cable", bn: "ক্যাবল", en: "Cables", c: "#2563EB" },
    { id: "audio", bn: "ইয়ারফোন ও স্পিকার", en: "Audio", c: "#9D174D" },
    { id: "power", bn: "পাওয়ার ব্যাংক", en: "Power banks", c: "#15803D" },
    { id: "cover", bn: "কভার ও গ্লাস", en: "Covers & glass", c: "#7C3AED" },
    { id: "watch", bn: "স্মার্টওয়াচ ও ব্যান্ড", en: "Smartwatches", c: "#0E7490" },
    { id: "storage", bn: "মেমোরি ও পেনড্রাইভ", en: "Storage", c: "#C2410C" },
    { id: "acc", bn: "অন্যান্য অ্যাক্সেসরিজ", en: "Other accessories", c: "#4B5563" }
  ],
  units: [{ id: "pcs", bn: "পিস", en: "pcs" }, { id: "set", bn: "সেট", en: "set" }, { id: "box", bn: "বাক্স", en: "box" }],
  suppliers: [
    { id: "S1", bn: "পাওয়ার লাইন ইমপোর্টার্স", en: "Power Line Importers", phone: "01711000201", lead: 3 },
    { id: "S2", bn: "কানেক্ট ডিস্ট্রিবিউশন", en: "Connect Distribution", phone: "01711000202", lead: 2 },
    { id: "S3", bn: "সাউন্ডওয়েভ গ্যাজেট হোলসেল", en: "Soundwave Gadget Wholesale", phone: "01711000203", lead: 4 },
    { id: "S4", bn: "কেস অ্যান্ড কভার হাব", en: "Case & Cover Hub", phone: "01711000204", lead: 2 }
  ],
  // id, bn, en, phone, type (walk / retail / reseller)
  customers: [
    ["C0", "নগদ ক্রেতা", "Walk-in customer", "", "walk"],
    ["C1", "রাকিব হাসান", "Rakib Hasan", "01711000301", "retail"],
    ["C2", "নুসরাত জাহান", "Nusrat Jahan", "01711000302", "retail"],
    ["C3", "মোবাইল জোন (রিসেলার)", "Mobile Zone (reseller)", "01711000303", "reseller"],
    ["C4", "টেক কর্নার, উত্তরা (রিসেলার)", "Tech Corner, Uttara (reseller)", "01711000304", "reseller"],
    ["C5", "সাকিব আল মামুন", "Sakib Al Mamun", "01711000305", "retail"],
    ["C6", "ফারহানা ইসলাম", "Farhana Islam", "01711000306", "retail"],
    ["C7", "স্মার্ট ফোন প্যালেস (রিসেলার)", "Smart Phone Palace (reseller)", "01711000307", "reseller"],
    ["C8", "আরিফ চৌধুরী", "Arif Chowdhury", "01711000308", "retail"],
    ["C9", "তানজিলা রহমান", "Tanzila Rahman", "01711000309", "retail"]
  ],
  // WhatsApp থেকে আসা ক্রেতাদের নাম (demo) — প্রথম নাম × শেষ নাম
  waFirst: [["সাদিয়া", "Sadia"], ["মেহেদী", "Mehedi"], ["রিয়াদ", "Riad"], ["ইমরান", "Imran"], ["তাসনিম", "Tasnim"], ["জান্নাত", "Jannat"], ["নাঈম", "Naim"], ["শুভ", "Shuvo"], ["মিম", "Mim"], ["রাহাত", "Rahat"], ["সুমন", "Sumon"], ["আয়েশা", "Ayesha"], ["ফাহিম", "Fahim"], ["নাদিয়া", "Nadia"], ["তানভীর", "Tanvir"], ["রুমানা", "Rumana"]],
  waLast: [["আক্তার", "Akter"], ["হোসেন", "Hossain"], ["ইসলাম", "Islam"], ["রহমান", "Rahman"], ["খান", "Khan"], ["সরকার", "Sarkar"]],
  areas: [["মিরপুর ১২", "Mirpur 12", 1], ["উত্তরা সেক্টর ৭", "Uttara Sector 7", 1], ["ধানমন্ডি ১৫", "Dhanmondi 15", 1], ["বসুন্ধরা R/A", "Bashundhara R/A", 1], ["মোহাম্মদপুর", "Mohammadpur", 1], ["যাত্রাবাড়ী", "Jatrabari", 1], ["গাজীপুর চৌরাস্তা", "Gazipur Chowrasta", 0], ["নারায়ণগঞ্জ সদর", "Narayanganj Sadar", 0], ["চট্টগ্রাম, আগ্রাবাদ", "Chattogram, Agrabad", 0], ["সিলেট, জিন্দাবাজার", "Sylhet, Zindabazar", 0]],
  expCats: [
    { id: "rent", bn: "দোকান ভাড়া", en: "Shop rent", c: "#8E1B2C" },
    { id: "salary", bn: "কর্মীর বেতন", en: "Staff salary", c: "#B45309" },
    { id: "bill", bn: "বিদ্যুৎ ও ইন্টারনেট", en: "Electricity & internet", c: "#2563EB" },
    { id: "ads", bn: "Facebook বিজ্ঞাপন", en: "Facebook ads", c: "#7C3AED" },
    { id: "courier", bn: "কুরিয়ার চার্জ", en: "Courier charges", c: "#0E7490" },
    { id: "pack", bn: "প্যাকেজিং", en: "Packaging", c: "#15803D" },
    { id: "transport", bn: "যাতায়াত", en: "Transport", c: "#C2410C" },
    { id: "snacks", bn: "চা-নাস্তা", en: "Tea & snacks", c: "#9D174D" },
    { id: "repair", bn: "মেরামত", en: "Repairs", c: "#4B5563" },
    { id: "other", bn: "অন্যান্য", en: "Other", c: "#6B7280" }
  ],
  // sku, bn, en, keywords, cat, unit, cost, price, reorder, emoji, shelf, supplier, img, popularity
  products: [
    ["CHG-20W", "২০W ফাস্ট চার্জার (Type-C)", "20W Fast Charger (Type-C)", "charger chargar adapter 20w fast", "charger", "pcs", 380, 650, 15, "🔌", 0, "S1", "g-charger", 9],
    ["CHG-65W", "৬৫W GaN চার্জার", "65W GaN Charger", "charger gan 65w laptop", "charger", "pcs", 1250, 1950, 6, "🔌", 0, "S1", "g-charger", 4],
    ["CHG-CAR", "কার চার্জার (ডুয়াল USB)", "Car Charger (Dual USB)", "car charger gari", "charger", "pcs", 220, 420, 8, "🚗", 0, "S2", "", 3],
    ["CHG-WRL", "ওয়্যারলেস চার্জিং প্যাড", "Wireless Charging Pad", "wireless charger pad", "charger", "pcs", 520, 950, 6, "🔌", 0, "S1", "", 3],
    ["CBL-C", "Type-C ক্যাবল (১ মিটার)", "Type-C Cable (1 m)", "cable type c usb c data", "cable", "pcs", 90, 220, 30, "🔗", 0, "S2", "g-cable", 10],
    ["CBL-L", "Lightning ক্যাবল (১ মিটার)", "Lightning Cable (1 m)", "cable lightning iphone", "cable", "pcs", 140, 320, 15, "🔗", 0, "S2", "g-cable", 5],
    ["CBL-3IN1", "৩-ইন-১ চার্জিং ক্যাবল", "3-in-1 Charging Cable", "cable 3 in 1 multi", "cable", "pcs", 160, 350, 12, "🔗", 0, "S2", "g-cable", 5],
    ["CBL-HDMI", "HDMI ক্যাবল (২ মিটার)", "HDMI Cable (2 m)", "hdmi cable tv", "cable", "pcs", 180, 380, 6, "🔗", 0, "S2", "", 2],
    ["AUD-TWS", "TWS ব্লুটুথ ইয়ারবাড", "TWS Bluetooth Earbuds", "earbuds earbud bluetooth tws airpods", "audio", "pcs", 850, 1490, 10, "🎧", 0, "S3", "g-earbuds", 9],
    ["AUD-ANC", "ANC ইয়ারবাড প্রো", "ANC Earbuds Pro", "earbuds anc noise cancel pro", "audio", "pcs", 1900, 3200, 5, "🎧", 0, "S3", "g-earbuds", 4],
    ["AUD-WIRE", "তারের ইয়ারফোন (৩.৫mm)", "Wired Earphone (3.5mm)", "earphone headphone wire tar", "audio", "pcs", 95, 250, 25, "🎧", 0, "S2", "", 7],
    ["AUD-NECK", "নেকব্যান্ড ইয়ারফোন", "Neckband Earphone", "neckband earphone bluetooth", "audio", "pcs", 450, 850, 8, "🎧", 0, "S3", "", 5],
    ["AUD-SPK", "মিনি ব্লুটুথ স্পিকার", "Mini Bluetooth Speaker", "speaker bluetooth sound", "audio", "pcs", 750, 1350, 6, "🔊", 0, "S3", "g-speaker", 4],
    ["AUD-HP", "ওভার-ইয়ার হেডফোন", "Over-ear Headphone", "headphone headset", "audio", "pcs", 1350, 2290, 4, "🎧", 0, "S3", "g-headphone", 3],
    ["PWR-10K", "পাওয়ার ব্যাংক ১০,০০০mAh", "Power Bank 10,000mAh", "power bank powerbank 10000", "power", "pcs", 750, 1290, 10, "🔋", 0, "S1", "g-powerbank", 8],
    ["PWR-20K", "পাওয়ার ব্যাংক ২০,০০০mAh", "Power Bank 20,000mAh", "power bank powerbank 20000", "power", "pcs", 1250, 2100, 6, "🔋", 0, "S1", "g-powerbank", 5],
    ["PWR-MAG", "ম্যাগনেটিক পাওয়ার ব্যাংক", "Magnetic Power Bank", "power bank magnetic magsafe", "power", "pcs", 1500, 2450, 4, "🔋", 0, "S1", "g-powerbank", 3],
    ["CVR-SIL", "সিলিকন ব্যাক কভার", "Silicone Back Cover", "cover case back silicon", "cover", "pcs", 60, 250, 40, "📱", 0, "S4", "g-cover", 10],
    ["CVR-GLS", "টেম্পার্ড গ্লাস প্রোটেক্টর", "Tempered Glass Protector", "glass protector tempered screen", "cover", "pcs", 35, 200, 50, "📱", 0, "S4", "g-glass", 10],
    ["CVR-FLIP", "ফ্লিপ কভার (লেদার)", "Leather Flip Cover", "flip cover leather case", "cover", "pcs", 220, 550, 10, "📱", 0, "S4", "g-cover", 4],
    ["CVR-CAM", "ক্যামেরা লেন্স প্রোটেক্টর", "Camera Lens Protector", "camera lens protector glass", "cover", "pcs", 30, 150, 20, "📷", 0, "S4", "g-glass", 5],
    ["WCH-SMT", "স্মার্টওয়াচ (AMOLED)", "Smartwatch (AMOLED)", "smartwatch smart watch ghori", "watch", "pcs", 1650, 2790, 5, "⌚", 0, "S3", "g-watch", 5],
    ["WCH-FIT", "ফিটনেস ব্যান্ড", "Fitness Band", "fitness band tracker", "watch", "pcs", 850, 1490, 5, "⌚", 0, "S3", "g-watch", 3],
    ["WCH-STR", "স্মার্টওয়াচ স্ট্র্যাপ", "Smartwatch Strap", "strap belt watch band", "watch", "pcs", 120, 350, 12, "⌚", 0, "S4", "", 4],
    ["STG-SD64", "মেমোরি কার্ড ৬৪GB", "Memory Card 64GB", "memory card sd 64gb", "storage", "pcs", 420, 690, 10, "💾", 0, "S2", "g-memory", 5],
    ["STG-SD128", "মেমোরি কার্ড ১২৮GB", "Memory Card 128GB", "memory card sd 128gb", "storage", "pcs", 720, 1150, 6, "💾", 0, "S2", "g-memory", 3],
    ["STG-PEN", "পেনড্রাইভ ৬৪GB", "Pen Drive 64GB", "pendrive pen drive usb flash", "storage", "pcs", 450, 750, 8, "💾", 0, "S2", "g-memory", 4],
    ["STG-OTG", "OTG অ্যাডাপ্টার (Type-C)", "OTG Adapter (Type-C)", "otg adapter converter", "storage", "pcs", 45, 150, 15, "🔌", 0, "S2", "", 4],
    ["ACC-STD", "মোবাইল স্ট্যান্ড", "Phone Stand", "stand holder mobile", "acc", "pcs", 110, 300, 10, "📐", 0, "S4", "", 4],
    ["ACC-RING", "সেলফি রিং লাইট", "Selfie Ring Light", "ring light selfie live", "acc", "pcs", 450, 850, 5, "💡", 0, "S4", "g-ringlight", 3],
    ["ACC-TRI", "ট্রাইপড + সেলফি স্টিক", "Tripod + Selfie Stick", "tripod selfie stick", "acc", "pcs", 380, 750, 5, "📷", 0, "S4", "", 3],
    ["ACC-MSE", "ওয়্যারলেস মাউস", "Wireless Mouse", "mouse wireless computer", "acc", "pcs", 320, 590, 8, "🖱️", 0, "S2", "g-mouse", 3]
  ],
  plans: [
    { id: "starter", bn: "Starter", en: "Starter", m: 0, y: 0, lim: { products: 40, invoices: 600, users: 3, wa: 120 }, feat: [["৪০টা পণ্য, মাসে ৬০০ invoice", "40 products, 600 invoices/month"], ["৩ জন user", "3 users"], ["POS, invoice, খরচ, বাকির হিসাব", "POS, invoices, expenses, dues"], ["মাসে ১২০টা WhatsApp অর্ডার", "120 WhatsApp orders/month"], ["সাধারণ report", "Basic reports"]] },
    { id: "pro", bn: "Pro", en: "Pro", m: 999, y: 9990, lim: { products: 1e9, invoices: 1e9, users: 6, wa: 1e9 }, feat: [["সীমাহীন পণ্য ও invoice", "Unlimited products & invoices"], ["৬ জন user", "6 users"], ["Advanced লাভ-ক্ষতি ও forecast", "Advanced profit analytics & forecast"], ["এক click-এ সবাইকে বাকির WhatsApp reminder", "One-click WhatsApp due reminders"], ["WhatsApp message template", "WhatsApp message templates"], ["Cloud backup প্রতিদিন", "Daily cloud backup"]] },
    { id: "business", bn: "Business", en: "Business", m: 2499, y: 24990, lim: { products: 1e9, invoices: 1e9, users: 1e9, wa: 1e9 }, feat: [["Pro-র সব কিছু", "Everything in Pro"], ["সীমাহীন user", "Unlimited users"], ["৫টা পর্যন্ত শাখা", "Up to 5 branches"], ["নিজের logo-সহ invoice design", "Custom branded invoices"], ["আলাদা support manager", "Dedicated support manager"], ["API ও accounting export", "API & accounting export"]] }
  ]
};
