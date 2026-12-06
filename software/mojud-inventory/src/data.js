// মজুদ — demo catalog (রহমান ট্রেডার্স, মুদি পাইকারি)। সব নাম কাল্পনিক/সাধারণ, কোনো brand নেই।
window.MOJUD_CATALOG = {
  biz: { bn: "রহমান ট্রেডার্স", en: "Rahman Traders", phone: "01XXX-XXXXXX", addr: { bn: "৪৫ কারওয়ান বাজার, ঢাকা (demo)", en: "45 Karwan Bazar, Dhaka (demo)" } },
  warehouses: [
    { id: "W1", bn: "প্রধান গুদাম — তেজগাঁও", en: "Main warehouse — Tejgaon", short: { bn: "প্রধান গুদাম", en: "Main" } },
    { id: "W2", bn: "শোরুম — কারওয়ান বাজার", en: "Showroom — Karwan Bazar", short: { bn: "শোরুম", en: "Showroom" } },
    { id: "W3", bn: "মিরপুর শাখা", en: "Mirpur branch", short: { bn: "মিরপুর", en: "Mirpur" } }
  ],
  cats: [
    { id: "rice", bn: "চাল ও ডাল", en: "Rice & pulses", c: "#B7791F" },
    { id: "oil", bn: "তেল ও ঘি", en: "Oil & ghee", c: "#D69E2E" },
    { id: "staple", bn: "চিনি, আটা ও লবণ", en: "Sugar, flour & salt", c: "#2B6CB0" },
    { id: "spice", bn: "মশলা", en: "Spices", c: "#C53030" },
    { id: "drink", bn: "চা ও পানীয়", en: "Tea & drinks", c: "#2F855A" },
    { id: "snack", bn: "বিস্কুট ও নাস্তা", en: "Biscuits & snacks", c: "#DD6B20" },
    { id: "dairy", bn: "দুধ ও ডেইরি", en: "Milk & dairy", c: "#3182CE" },
    { id: "home", bn: "সাবান ও পরিষ্কার", en: "Soap & cleaning", c: "#805AD5" }
  ],
  units: [
    { id: "pcs", bn: "পিস", en: "pcs" }, { id: "bag", bn: "বস্তা", en: "bag" }, { id: "kg", bn: "কেজি", en: "kg" },
    { id: "btl", bn: "বোতল", en: "bottle" }, { id: "pkt", bn: "প্যাকেট", en: "pack" }, { id: "box", bn: "বাক্স", en: "box" }, { id: "tin", bn: "টিন", en: "tin" }
  ],
  suppliers: [
    { id: "S1", bn: "মেসার্স আলম রাইস মিল", en: "Alam Rice Mill", phone: "01711000201", lead: 3 },
    { id: "S2", bn: "সোনালী তেল ডিস্ট্রিবিউটর", en: "Sonali Oil Distributor", phone: "01711000202", lead: 4 },
    { id: "S3", bn: "রহিম ট্রেডার্স (চিনি-আটা)", en: "Rahim Traders (sugar & flour)", phone: "01711000203", lead: 2 },
    { id: "S4", bn: "ফ্রেশ মার্ট পাইকারি", en: "Fresh Mart Wholesale", phone: "01711000204", lead: 5 },
    { id: "S5", bn: "নিউ ঢাকা কনজিউমার", en: "New Dhaka Consumer Goods", phone: "01711000205", lead: 4 }
  ],
  customers: [
    { id: "C0", bn: "নগদ ক্রেতা", en: "Walk-in customer", phone: "", walk: true },
    { id: "C1", bn: "মায়ের দোয়া স্টোর", en: "Mayer Doa Store", phone: "01811000301" },
    { id: "C2", bn: "বিসমিল্লাহ জেনারেল স্টোর", en: "Bismillah General Store", phone: "01811000302" },
    { id: "C3", bn: "হোটেল নিউ স্টার (রান্নাঘর)", en: "Hotel New Star (kitchen)", phone: "01811000303" },
    { id: "C4", bn: "সাদিয়া মুদি দোকান", en: "Sadia Grocery", phone: "01811000304" },
    { id: "C5", bn: "গ্রীন ভ্যালি স্কুল ক্যান্টিন", en: "Green Valley School Canteen", phone: "01811000305" },
    { id: "C6", bn: "আল-আমিন সুপার শপ", en: "Al-Amin Super Shop", phone: "01811000306" }
  ],
  // [sku, bn, en, banglish kw, cat, unit, cost, price, reorder, emoji, shelfDays, supplier, img, popularity 1-10]
  products: [
    ["RIC-5K", "মিনিকেট চাল (৫ কেজি)", "Miniket rice (5 kg)", "chal chaal chaul rice miniket", "rice", "bag", 360, 410, 40, "🌾", 0, "S1", "p-rice", 10],
    ["RIC-25K", "নাজিরশাইল চাল (২৫ কেজি)", "Nazirshail rice (25 kg)", "chal chaal najirshail nazirshail rice bosta", "rice", "bag", 1780, 1950, 15, "🌾", 0, "S1", "p-rice", 6],
    ["RIC-PLW", "পোলাওর চাল (১ কেজি)", "Aromatic polao rice (1 kg)", "polao pulao chinigura chal rice", "rice", "pkt", 128, 150, 30, "🍚", 0, "S1", "p-rice", 7],
    ["DAL-MUG", "মুগ ডাল (১ কেজি)", "Moong dal (1 kg)", "mug moog moong dal daal lentil", "rice", "pkt", 148, 175, 30, "🟡", 0, "S4", "p-dal", 8],
    ["DAL-MSR", "মসুর ডাল (১ কেজি)", "Masoor dal (1 kg)", "mosur masur masoor dal daal lentil", "rice", "pkt", 118, 140, 40, "🟠", 0, "S4", "p-dal", 9],
    ["DAL-BUT", "বুটের ডাল (১ কেজি)", "Chana dal (1 kg)", "but buter chana dal daal", "rice", "pkt", 98, 120, 20, "🟤", 0, "S4", "p-dal", 4],
    ["OIL-1L", "সয়াবিন তেল (১ লিটার)", "Soybean oil (1 L)", "tel soyabin soybean oil", "oil", "btl", 165, 185, 40, "🫗", 540, "S2", "p-oil", 10],
    ["OIL-5L", "সয়াবিন তেল (৫ লিটার)", "Soybean oil (5 L)", "tel soyabin soybean oil 5 liter", "oil", "btl", 810, 880, 15, "🫗", 540, "S2", "p-oil", 7],
    ["OIL-MUS", "সরিষার তেল (৫০০ মিলি)", "Mustard oil (500 ml)", "sorisha shorisha sarisha mustard tel oil", "oil", "btl", 135, 160, 20, "🫒", 365, "S2", "p-oil", 5],
    ["GHE-200", "ঘি (২০০ গ্রাম)", "Ghee (200 g)", "ghee ghi ghy", "oil", "tin", 290, 340, 10, "🧈", 270, "S2", "", 3],
    ["SUG-1K", "চিনি (১ কেজি)", "Sugar (1 kg)", "chini cini sugar", "staple", "pkt", 128, 145, 50, "🍬", 0, "S3", "p-sugar", 9],
    ["ATA-2K", "আটা (২ কেজি)", "Wheat flour — atta (2 kg)", "ata atta flour gom", "staple", "pkt", 118, 135, 30, "🌾", 180, "S3", "p-atta", 8],
    ["MDA-1K", "ময়দা (১ কেজি)", "Refined flour — maida (1 kg)", "moyda maida flour", "staple", "pkt", 68, 80, 25, "🥖", 180, "S3", "p-atta", 6],
    ["SLT-1K", "আয়োডিনযুক্ত লবণ (১ কেজি)", "Iodized salt (1 kg)", "lobon labon salt nun", "staple", "pkt", 38, 45, 40, "🧂", 0, "S3", "p-salt", 8],
    ["SUJ-500", "সুজি (৫০০ গ্রাম)", "Semolina — suji (500 g)", "suji shuji semolina", "staple", "pkt", 48, 60, 15, "🥣", 180, "S3", "", 3],
    ["CHL-200", "মরিচ গুঁড়া (২০০ গ্রাম)", "Red chili powder (200 g)", "morich morich gura chili mirch powder", "spice", "pkt", 78, 95, 20, "🌶️", 365, "S4", "p-chili", 7],
    ["TUR-200", "হলুদ গুঁড়া (২০০ গ্রাম)", "Turmeric powder (200 g)", "holud halud gura turmeric haldi", "spice", "pkt", 68, 85, 20, "🟨", 365, "S4", "p-turmeric", 7],
    ["COR-200", "ধনিয়া গুঁড়া (২০০ গ্রাম)", "Coriander powder (200 g)", "dhoniya dhonia gura coriander", "spice", "pkt", 58, 75, 15, "🌿", 365, "S4", "p-spice", 5],
    ["CUM-100", "জিরা (১০০ গ্রাম)", "Cumin seeds (100 g)", "jira zira cumin", "spice", "pkt", 62, 80, 15, "🫘", 365, "S4", "", 5],
    ["GMS-50", "গরম মশলা (৫০ গ্রাম)", "Garam masala (50 g)", "gorom moshla garam masala", "spice", "pkt", 45, 60, 10, "🧆", 365, "S4", "p-spice", 3],
    ["TEA-400", "চা পাতা (৪০০ গ্রাম)", "Black tea (400 g)", "cha pata tea cha", "drink", "pkt", 205, 240, 20, "🍃", 540, "S5", "p-tea", 8],
    ["TEA-BAG", "টি ব্যাগ (৫০ পিস)", "Tea bags (50 pcs)", "tea bag cha teabag", "drink", "box", 140, 170, 10, "☕", 540, "S5", "p-tea", 4],
    ["COF-50", "ইনস্ট্যান্ট কফি (৫০ গ্রাম)", "Instant coffee (50 g)", "kofi coffee", "drink", "tin", 230, 280, 8, "☕", 540, "S5", "", 2],
    ["JUC-1L", "আমের জুস (১ লিটার)", "Mango juice (1 L)", "jus juice aam mango drink", "drink", "btl", 95, 120, 20, "🥭", 120, "S5", "", 5],
    ["WTR-2L", "খাবার পানি (২ লিটার)", "Drinking water (2 L)", "pani water mineral", "drink", "btl", 28, 35, 40, "💧", 365, "S5", "", 6],
    ["BIS-PLN", "প্লেইন বিস্কুট (প্যাকেট)", "Plain biscuits (pack)", "biskut biscuit cookies", "snack", "pkt", 22, 30, 60, "🍪", 150, "S5", "p-biscuit", 9],
    ["BIS-CRM", "ক্রিম বিস্কুট (প্যাকেট)", "Cream biscuits (pack)", "biskut cream biscuit", "snack", "pkt", 26, 35, 40, "🍪", 150, "S5", "p-biscuit", 6],
    ["NDL-1", "নুডলস (৪ প্যাক)", "Instant noodles (4-pack)", "nudls noodles noodle", "snack", "pkt", 70, 85, 40, "🍜", 240, "S5", "p-noodles", 8],
    ["CHN-250", "চানাচুর (২৫০ গ্রাম)", "Chanachur mix (250 g)", "chanachur chanacur snacks", "snack", "pkt", 52, 65, 25, "🥜", 120, "S5", "", 6],
    ["CHP-1", "আলুর চিপস (প্যাকেট)", "Potato chips (pack)", "chips alu potato", "snack", "pkt", 16, 20, 50, "🥔", 120, "S5", "", 5],
    ["MLK-500", "গুঁড়া দুধ (৫০০ গ্রাম)", "Milk powder (500 g)", "dudh gura milk powder", "dairy", "tin", 420, 480, 15, "🥛", 365, "S4", "p-milk", 7],
    ["MLK-1L", "তরল দুধ (১ লিটার)", "UHT milk (1 L)", "dudh tarol milk", "dairy", "btl", 92, 105, 30, "🥛", 45, "S4", "p-milk", 8],
    ["BTR-200", "মাখন (২০০ গ্রাম)", "Butter (200 g)", "makhon butter", "dairy", "pcs", 210, 250, 8, "🧈", 60, "S4", "", 3],
    ["EGG-30", "ডিম (৩০ পিস ট্রে)", "Eggs (tray of 30)", "dim egg anda", "dairy", "box", 345, 390, 10, "🥚", 21, "S4", "", 7],
    ["SOP-BTH", "গোসলের সাবান", "Bath soap", "saban sabun soap gosol", "home", "pcs", 38, 48, 40, "🧼", 730, "S5", "", 7],
    ["DTG-1K", "ডিটারজেন্ট পাউডার (১ কেজি)", "Detergent powder (1 kg)", "detergent powder kapor kacha", "home", "pkt", 145, 170, 25, "🫧", 730, "S5", "", 7],
    ["DSH-500", "থালা-বাসন ধোয়ার লিকুইড", "Dishwash liquid (500 ml)", "dish wash bason dhoa liquid", "home", "btl", 88, 110, 15, "🍽️", 730, "S5", "", 5],
    ["TSU-6", "টিস্যু রোল (৬ পিস)", "Tissue rolls (6 pcs)", "tissue tisu roll", "home", "pkt", 125, 150, 15, "🧻", 0, "S5", "", 4],
    ["MOS-10", "মশার কয়েল (১০ পিস)", "Mosquito coils (10 pcs)", "mosha koyel coil mosquito", "home", "box", 60, 75, 20, "🌀", 730, "S5", "", 4],
    ["FLR-1L", "ফ্লোর ক্লিনার (১ লিটার)", "Floor cleaner (1 L)", "floor cleaner mejhe", "home", "btl", 118, 145, 10, "🧴", 730, "S5", "", 2]
  ]
};
