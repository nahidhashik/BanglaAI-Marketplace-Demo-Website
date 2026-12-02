// Rydora admin panel — website-এর গাড়ি বুকিং এখানে আসে
window.ADMIN = {
 "brand": "Rydora",
 "prefix": "rydora",
 "site": "index.html",
 "colors": {
  "line": "#0F766E",
  "p": "#111318",
  "p2": "#3C3D42",
  "a": "#E11D48",
  "onA": "#FFFFFF"
 },
 "mark": "<svg width=\"22\" height=\"22\" viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.9\" stroke-linecap=\"round\" stroke-linejoin=\"round\" aria-hidden=\"true\"><circle cx=\"12\" cy=\"12\" r=\"8.5\"/><circle cx=\"12\" cy=\"12\" r=\"2.2\"/><path d=\"M12 3.5v6.3M4.6 16.2l5.5-3.2M19.4 16.2l-5.5-3.2\"/></svg>",
 "chart": {
  "section": "bookings",
  "field": "carArr",
  "title": "কোন গাড়ির চাহিদা বেশি"
 },
 "finance": {
  "mode": "retail",
  "months": 24,
  "base": 2200000,
  "growth": 0.014,
  "inflation": 0.004,
  "target": 2530000,
  "avgOrder": 6500,
  "season": [
   1.2,
   1.1,
   0.8,
   1.15,
   0.95,
   1.15,
   0.9,
   0.92,
   0.95,
   1.0,
   1.1,
   1.25
  ],
  "week": [
   1,
   1,
   1,
   1,
   1.05,
   1.15,
   1.1
  ],
  "dayLabel": "Rental desk",
  "revName": "গাড়ি ভাড়া",
  "cogsName": "জ্বালানি ও ড্রাইভার ভাতা",
  "unit": "ট্রিপ",
  "payHint": "গ্রাহকের ক্যাশ, bKash আর কোম্পানির ব্যাংক বিল।",
  "expHint": "জ্বালানি, ড্রাইভার, গাড়ির কিস্তি, মেরামত — সব খরচ।",
  "methods": [
   [
    "cash",
    "ক্যাশ",
    0.3
   ],
   [
    "bkash",
    "bKash",
    0.4
   ],
   [
    "bank",
    "ব্যাংক ট্রান্সফার",
    0.3
   ]
  ],
  "refundRate": 0.03,
  "refundWhy": [
   "বাতিল",
   "ভুল বুকিং"
  ],
  "cats": [
   [
    "fuel",
    "জ্বালানি (CNG/অকটেন)",
    "#B45309",
    1
   ],
   [
    "driver",
    "ড্রাইভারের ট্রিপ ভাতা",
    "#CA8A04",
    1
   ],
   [
    "maint",
    "গাড়ি মেরামত ও সার্ভিসিং",
    "#4B5563"
   ],
   [
    "emi",
    "গাড়ির কিস্তি",
    "#7C3AED"
   ],
   [
    "insurance",
    "ইনস্যুরেন্স ও কাগজপত্র",
    "#0E7490"
   ],
   [
    "salary",
    "বেতন",
    "#111318"
   ],
   [
    "rent",
    "গ্যারেজ ও অফিস",
    "#1D4ED8"
   ],
   [
    "marketing",
    "মার্কেটিং",
    "#DB2777"
   ],
   [
    "other",
    "অন্যান্য",
    "#9CA3AF"
   ]
  ],
  "fixed": [
   [
    "salary",
    420000,
    28,
    "১৮ জন ড্রাইভার ও স্টাফ"
   ],
   [
    "emi",
    380000,
    10,
    "৬টা গাড়ির ব্যাংক কিস্তি"
   ],
   [
    "rent",
    120000,
    5,
    "গ্যারেজ + অফিস ভাড়া"
   ],
   [
    "insurance",
    90000,
    15,
    "ইনস্যুরেন্স, ফিটনেস, ট্যাক্স টোকেন"
   ],
   [
    "marketing",
    50000,
    12,
    "Facebook ও Google"
   ],
   [
    "other",
    20000,
    20,
    "অন্যান্য"
   ]
  ],
  "variable": [
   [
    "fuel",
    0.18,
    "জ্বালানি",
    7
   ],
   [
    "driver",
    0.12,
    "ড্রাইভারের ট্রিপ ভাতা",
    7
   ],
   [
    "maint",
    0.06,
    "গাড়ি সার্ভিসিং",
    15
   ]
  ],
  "oneOff": [
   [
    7,
    "maint",
    220000,
    "Microbus-এর ইঞ্জিন overhaul"
   ],
   [
    19,
    "maint",
    140000,
    "নতুন টায়ার (৪ গাড়ি)"
   ]
  ],
  "source": {
   "section": "bookings",
   "amount": "fare",
   "paid": [
    "done"
   ],
   "due": [
    "ontrip"
   ],
   "method": "cash"
  }
 },
 "sections": [
  {
   "id": "bookings",
   "key": "rydora-admin:bookings",
   "prefix": "RY",
   "emoji": "🚗",
   "label": "গাড়ি বুকিং",
   "kpiLabel": "আজকের বুকিং",
   "title": "name",
   "hint": "Website-এর বুকিং — গাড়ি আর ড্রাইভার ঠিক করে কনফার্ম করুন; ট্রিপ শেষে \"শেষ\" করলে আয়ে যোগ হবে।",
   "statuses": [
    [
     "new",
     "নতুন",
     "#1D4ED8"
    ],
    [
     "confirmed",
     "কনফার্ম",
     "#B45309"
    ],
    [
     "ontrip",
     "যাত্রায়",
     "#7C3AED"
    ],
    [
     "done",
     "শেষ",
     "#15803D"
    ],
    [
     "cancel",
     "বাতিল",
     "#B91C1C"
    ]
   ],
   "cols": [
    [
     "id",
     "নং",
     ""
    ],
    [
     "name",
     "গ্রাহক",
     ""
    ],
    [
     "car",
     "গাড়ি",
     ""
    ],
    [
     "from",
     "কোথা থেকে",
     "",
     1
    ],
    [
     "date",
     "তারিখ",
     ""
    ],
    [
     "fare",
     "ভাড়া (দিন)",
     "money"
    ]
   ],
   "detail": [
    [
     "name",
     "গ্রাহক"
    ],
    [
     "phone",
     "ফোন"
    ],
    [
     "car",
     "গাড়ি"
    ],
    [
     "from",
     "পিকআপ"
    ],
    [
     "drv",
     "ড্রাইভার"
    ],
    [
     "date",
     "তারিখ"
    ],
    [
     "msg",
     "বার্তা"
    ],
    [
     "fare",
     "আনুমানিক ভাড়া (প্রতিদিন)",
     "money"
    ]
   ],
   "amount": "fare",
   "amountLabel": "আজকের বুকিংয়ের ভাড়া",
   "cancel": "cancel",
   "seed": [
    {
     "ago": 8,
     "status": "new",
     "name": "নাঈম ইসলাম",
     "phone": "01700009501",
     "car": "Toyota Axio",
     "carArr": [
      [
       "Toyota Axio",
       1
      ]
     ],
     "from": "Dhaka — Gulshan",
     "drv": "With driver",
     "date": "আজ",
     "fare": 4500,
     "msg": "Airport pickup সকাল ৬টায়"
    },
    {
     "ago": 35,
     "status": "done",
     "name": "রাফিয়া সুলতানা",
     "phone": "01700009502",
     "car": "Luxury Sedan",
     "carArr": [
      [
       "Luxury Sedan",
       1
      ]
     ],
     "from": "Dhaka — Airport",
     "drv": "With driver",
     "date": "আগামীকাল",
     "fare": 15000,
     "msg": "কক্সবাজার ৩ দিনের ট্যুর"
    },
    {
     "ago": 95,
     "status": "new",
     "name": "তানভীর আহমেদ",
     "phone": "01700009503",
     "car": "Toyota Noah",
     "carArr": [
      [
       "Toyota Noah",
       1
      ]
     ],
     "from": "Dhaka — Dhanmondi",
     "drv": "With driver",
     "date": "৬ ডিসেম্বর",
     "fare": 8500,
     "msg": "বিয়ের গাড়ি, ফুল দিয়ে সাজানো"
    },
    {
     "ago": 210,
     "status": "ontrip",
     "name": "নাঈম ইসলাম",
     "phone": "01700009501",
     "car": "Toyota Land Cruiser Prado",
     "carArr": [
      [
       "Toyota Land Cruiser Prado",
       1
      ]
     ],
     "from": "Chattogram",
     "drv": "Self-drive",
     "date": "গতকাল",
     "fare": 12000,
     "msg": "অফিস ট্রিপ"
    },
    {
     "ago": 480,
     "status": "cancel",
     "name": "মাহমুদুল হাসান",
     "phone": "01700009505",
     "car": "Honda Vezel",
     "carArr": [
      [
       "Honda Vezel",
       1
      ]
     ],
     "from": "Sylhet",
     "drv": "With driver",
     "date": "২৮ নভেম্বর",
     "fare": 7000,
     "msg": "Airport pickup সকাল ৬টায়"
    },
    {
     "ago": 900,
     "status": "confirmed",
     "name": "রাফিয়া সুলতানা",
     "phone": "01700009502",
     "car": "Toyota Premio",
     "carArr": [
      [
       "Toyota Premio",
       1
      ]
     ],
     "from": "Dhaka — Gulshan",
     "drv": "With driver",
     "date": "২৪ নভেম্বর",
     "fare": 5500,
     "msg": "কক্সবাজার ৩ দিনের ট্যুর"
    },
    {
     "ago": 1500,
     "status": "done",
     "name": "আরিফ হোসেন",
     "phone": "01700009507",
     "car": "Toyota Axio",
     "carArr": [
      [
       "Toyota Axio",
       1
      ]
     ],
     "from": "Dhaka — Airport",
     "drv": "With driver",
     "date": "২১ নভেম্বর",
     "fare": 4500,
     "msg": "বিয়ের গাড়ি, ফুল দিয়ে সাজানো"
    },
    {
     "ago": 2600,
     "status": "new",
     "name": "ফারজানা আক্তার",
     "phone": "01700009508",
     "car": "Luxury Sedan",
     "carArr": [
      [
       "Luxury Sedan",
       1
      ]
     ],
     "from": "Dhaka — Dhanmondi",
     "drv": "With driver",
     "date": "আজ",
     "fare": 15000,
     "msg": "অফিস ট্রিপ"
    }
   ]
  }
 ]
};
