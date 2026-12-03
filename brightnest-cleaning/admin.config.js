// BrightNest admin panel — website-এর cleaning booking আর free quote এখানে আসে
window.ADMIN = {
 "brand": "BrightNest",
 "prefix": "brightnest",
 "site": "index.html",
 "colors": {
  "line": "#0F766E",
  "p": "#4F46E5",
  "p2": "#6F67EA",
  "a": "#FFDD3C",
  "onA": "#1A1A1A"
 },
 "mark": "<svg width=\"22\" height=\"22\" viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.9\" stroke-linecap=\"round\" stroke-linejoin=\"round\" aria-hidden=\"true\"><path d=\"M3.5 11.5L12 4.5l8.5 7\"/><path d=\"M5.5 10v9.5h13V10\"/><path d=\"M12 11.2l.9 2.3 2.3.9-2.3.9-.9 2.3-.9-2.3-2.3-.9 2.3-.9z\"/></svg>",
 "chart": {
  "section": "bookings",
  "field": "svcArr",
  "title": "কোন সার্ভিসের চাহিদা বেশি"
 },
 "finance": {
  "mode": "retail",
  "months": 24,
  "base": 1200000,
  "growth": 0.014,
  "inflation": 0.004,
  "target": 1380000,
  "avgOrder": 4500,
  "season": [
   1.0,
   0.95,
   1.2,
   1.15,
   0.95,
   1.25,
   0.9,
   0.92,
   0.95,
   1.0,
   1.05,
   1.12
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
  "dayLabel": "Cleaning টিম",
  "revName": "Cleaning সার্ভিস",
  "cogsName": "কর্মীদের মজুরি ও সাপ্লাই",
  "unit": "কাজ",
  "payHint": "গ্রাহকের ক্যাশ, bKash আর অফিস client-দের ব্যাংক ট্রান্সফার।",
  "expHint": "মজুরি, সাপ্লাই, যাতায়াত, ভাড়া — সব খরচ।",
  "methods": [
   [
    "cash",
    "ক্যাশ",
    0.3
   ],
   [
    "bkash",
    "bKash",
    0.45
   ],
   [
    "bank",
    "ব্যাংক ট্রান্সফার",
    0.25
   ],
   [
    "nagad",
    "Nagad",
    0
   ]
  ],
  "refundRate": 0.03,
  "refundWhy": [
   "বাতিল",
   "ভুল বুকিং"
  ],
  "cats": [
   [
    "wage",
    "Cleaner-দের মজুরি (প্রতি কাজে)",
    "#B45309",
    1
   ],
   [
    "supply",
    "কেমিক্যাল ও সাপ্লাই",
    "#CA8A04",
    1
   ],
   [
    "transport",
    "যাতায়াত / ভ্যান",
    "#7C3AED"
   ],
   [
    "salary",
    "অফিস স্টাফ বেতন",
    "#4F46E5"
   ],
   [
    "rent",
    "অফিস ও গুদাম ভাড়া",
    "#1D4ED8"
   ],
   [
    "utility",
    "বিল",
    "#0E7490"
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
    260000,
    28,
    "সুপারভাইজার ও অফিস স্টাফ"
   ],
   [
    "rent",
    60000,
    5,
    "অফিস + গুদাম ভাড়া"
   ],
   [
    "utility",
    20000,
    10,
    "বিদ্যুৎ, ইন্টারনেট"
   ],
   [
    "marketing",
    50000,
    12,
    "Google ও Facebook বিজ্ঞাপন"
   ],
   [
    "other",
    15000,
    20,
    "অন্যান্য"
   ]
  ],
  "variable": [
   [
    "wage",
    0.35,
    "Cleaner-দের সাপ্তাহিক মজুরি",
    7
   ],
   [
    "supply",
    0.08,
    "কেমিক্যাল সাপ্লায়ার",
    15
   ],
   [
    "transport",
    0.05,
    "ভ্যান ও যাতায়াত",
    7
   ]
  ],
  "oneOff": [
   [
    11,
    "other",
    120000,
    "নতুন floor scrubber মেশিন"
   ]
  ]
 },
 "sections": [
  {
   "id": "bookings",
   "key": "brightnest-admin:bookings",
   "prefix": "BN",
   "emoji": "🧽",
   "label": "Cleaning বুকিং",
   "kpiLabel": "আজকের বুকিং",
   "title": "name",
   "hint": "Website-এর \"Book a Cleaning\" — কল করে সময় কনফার্ম করুন, টিম পাঠিয়ে কাজ শেষ হলে \"কাজ শেষ\" করুন।",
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
     "done",
     "কাজ শেষ",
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
     "svc",
     "সার্ভিস",
     ""
    ],
    [
     "date",
     "তারিখ",
     ""
    ],
    [
     "addr",
     "এলাকা",
     "",
     1
    ],
    [
     "t",
     "সময়",
     "time",
     1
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
     "svc",
     "সার্ভিস"
    ],
    [
     "date",
     "তারিখ"
    ],
    [
     "addr",
     "ঠিকানা"
    ]
   ],
   "seed": [
    {
     "ago": 8,
     "status": "new",
     "name": "নাঈম ইসলাম",
     "phone": "01700003101",
     "svc": "Home Cleaning",
     "svcArr": [
      [
       "Home Cleaning",
       1
      ]
     ],
     "date": "আজ",
     "addr": "গুলশান-২"
    },
    {
     "ago": 35,
     "status": "new",
     "name": "রাফিয়া সুলতানা",
     "phone": "01700003102",
     "svc": "Move-in / Move-out",
     "svcArr": [
      [
       "Move-in / Move-out",
       1
      ]
     ],
     "date": "আগামীকাল",
     "addr": "ধানমন্ডি ২৭"
    },
    {
     "ago": 95,
     "status": "cancel",
     "name": "তানভীর আহমেদ",
     "phone": "01700003103",
     "svc": "Bathroom Cleaning",
     "svcArr": [
      [
       "Bathroom Cleaning",
       1
      ]
     ],
     "date": "৫ ডিসেম্বর",
     "addr": "উত্তরা সেক্টর ৪"
    },
    {
     "ago": 210,
     "status": "done",
     "name": "নাঈম ইসলাম",
     "phone": "01700003101",
     "svc": "Kitchen Cleaning",
     "svcArr": [
      [
       "Kitchen Cleaning",
       1
      ]
     ],
     "date": "গতকাল",
     "addr": "মিরপুর DOHS"
    },
    {
     "ago": 480,
     "status": "confirmed",
     "name": "মাহমুদুল হাসান",
     "phone": "01700003105",
     "svc": "Deep Cleaning",
     "svcArr": [
      [
       "Deep Cleaning",
       1
      ]
     ],
     "date": "২৯ নভেম্বর",
     "addr": "বনানী"
    },
    {
     "ago": 900,
     "status": "new",
     "name": "রাফিয়া সুলতানা",
     "phone": "01700003102",
     "svc": "Office Cleaning",
     "svcArr": [
      [
       "Office Cleaning",
       1
      ]
     ],
     "date": "২৬ নভেম্বর",
     "addr": "বসুন্ধরা R/A"
    },
    {
     "ago": 1500,
     "status": "cancel",
     "name": "আরিফ হোসেন",
     "phone": "01700003107",
     "svc": "Home Cleaning",
     "svcArr": [
      [
       "Home Cleaning",
       1
      ]
     ],
     "date": "২২ নভেম্বর",
     "addr": "মোহাম্মদপুর"
    },
    {
     "ago": 2600,
     "status": "done",
     "name": "ফারজানা আক্তার",
     "phone": "01700003108",
     "svc": "Move-in / Move-out",
     "svcArr": [
      [
       "Move-in / Move-out",
       1
      ]
     ],
     "date": "আজ",
     "addr": "গুলশান-২"
    }
   ]
  },
  {
   "id": "quotes",
   "key": "brightnest-admin:quotes",
   "prefix": "QT",
   "emoji": "💬",
   "label": "Free quote",
   "kpiLabel": "আজকের quote request",
   "title": "name",
   "hint": "Hero-র \"Get My Free Quote\" form — বাড়ির মাপ দেখে দাম জানিয়ে দিন।",
   "statuses": [
    [
     "new",
     "নতুন",
     "#1D4ED8"
    ],
    [
     "sent",
     "দাম পাঠানো",
     "#B45309"
    ],
    [
     "won",
     "বুকিং হয়েছে",
     "#15803D"
    ],
    [
     "lost",
     "বাদ",
     "#6B7280"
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
     "নাম",
     ""
    ],
    [
     "svc",
     "সার্ভিস",
     ""
    ],
    [
     "size",
     "মাপ",
     ""
    ],
    [
     "t",
     "সময়",
     "time",
     1
    ]
   ],
   "detail": [
    [
     "name",
     "নাম"
    ],
    [
     "phone",
     "ফোন"
    ],
    [
     "svc",
     "সার্ভিস"
    ],
    [
     "size",
     "মাপ"
    ],
    [
     "msg",
     "বার্তা"
    ]
   ],
   "seed": [
    {
     "ago": 8,
     "status": "new",
     "name": "আরিফ হোসেন",
     "phone": "01700003701",
     "svc": "Office Cleaning",
     "svcArr": [
      [
       "Office Cleaning",
       1
      ]
     ],
     "size": "1–2 bedrooms",
     "msg": "সপ্তাহে একবার লাগবে"
    },
    {
     "ago": 35,
     "status": "new",
     "name": "ফারজানা আক্তার",
     "phone": "01700003702",
     "svc": "Kitchen Cleaning",
     "svcArr": [
      [
       "Kitchen Cleaning",
       1
      ]
     ],
     "size": "3 bedrooms",
     "msg": "ঈদের আগে deep clean"
    },
    {
     "ago": 95,
     "status": "lost",
     "name": "শাকিল খান",
     "phone": "01700003703",
     "svc": "Move-in / Move-out",
     "svcArr": [
      [
       "Move-in / Move-out",
       1
      ]
     ],
     "size": "4+ bedrooms",
     "msg": "নতুন ফ্ল্যাটে উঠছি"
    },
    {
     "ago": 210,
     "status": "won",
     "name": "তাহমিনা রহমান",
     "phone": "01700003704",
     "svc": "Office Cleaning",
     "svcArr": [
      [
       "Office Cleaning",
       1
      ]
     ],
     "size": "Office",
     "msg": "অফিস ৩,০০০ sq ft"
    },
    {
     "ago": 480,
     "status": "sent",
     "name": "রাকিব হাসান",
     "phone": "01700003705",
     "svc": "Kitchen Cleaning",
     "svcArr": [
      [
       "Kitchen Cleaning",
       1
      ]
     ],
     "size": "1–2 bedrooms",
     "msg": "সপ্তাহে একবার লাগবে"
    }
   ]
  }
 ]
};
