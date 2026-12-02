// FixFlow admin panel — website-এর service request এখানে আসে
window.ADMIN = {
 "brand": "FixFlow",
 "prefix": "fixflow",
 "site": "index.html",
 "colors": {
  "line": "#0F766E",
  "p": "#06302F",
  "p2": "#335554",
  "a": "#FFC233",
  "onA": "#1A1A1A"
 },
 "mark": "<svg width=\"22\" height=\"22\" viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.9\" stroke-linecap=\"round\" stroke-linejoin=\"round\" aria-hidden=\"true\"><path d=\"M12 3c3.4 4.4 5.5 7.6 5.5 10.4a5.5 5.5 0 0 1-11 0C6.5 10.6 8.6 7.4 12 3z\"/><path d=\"M9 14.2c.8 1.3 1.9 2 3.4 2.1\"/></svg>",
 "chart": {
  "section": "requests",
  "field": "svcArr",
  "title": "কোন কাজ বেশি আসে"
 },
 "finance": {
  "mode": "retail",
  "months": 24,
  "base": 1400000,
  "growth": 0.014,
  "inflation": 0.004,
  "target": 1610000,
  "avgOrder": 3500,
  "season": [
   1.05,
   0.95,
   1.0,
   1.1,
   1.15,
   1.2,
   1.0,
   0.95,
   0.92,
   0.95,
   1.0,
   1.05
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
  "dayLabel": "টেকনিশিয়ান টিম",
  "revName": "Plumbing সার্ভিস",
  "cogsName": "পার্টস ও টেকনিশিয়ান কমিশন",
  "unit": "কাজ",
  "payHint": "গ্রাহকের ক্যাশ, bKash আর কোম্পানির ব্যাংক বিল।",
  "expHint": "পার্টস, বেতন, জ্বালানি, ভাড়া — সব খরচ।",
  "methods": [
   [
    "cash",
    "ক্যাশ",
    0.4
   ],
   [
    "bkash",
    "bKash",
    0.35
   ],
   [
    "bank",
    "ব্যাংক ট্রান্সফার",
    0.25
   ]
  ],
  "refundRate": 0.02,
  "refundWhy": [
   "বাতিল",
   "ভুল বুকিং"
  ],
  "cats": [
   [
    "parts",
    "পাইপ, ফিটিংস ও পার্টস",
    "#B45309",
    1
   ],
   [
    "commission",
    "টেকনিশিয়ান কমিশন",
    "#CA8A04",
    1
   ],
   [
    "fuel",
    "গাড়ি ও জ্বালানি",
    "#7C3AED"
   ],
   [
    "salary",
    "বেতন",
    "#06302F"
   ],
   [
    "rent",
    "অফিস ও গুদাম",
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
    320000,
    28,
    "১২ জন টেকনিশিয়ান ও স্টাফ"
   ],
   [
    "rent",
    70000,
    5,
    "অফিস + পার্টস গুদাম"
   ],
   [
    "utility",
    20000,
    10,
    "বিদ্যুৎ, ফোন বিল"
   ],
   [
    "marketing",
    45000,
    12,
    "Google বিজ্ঞাপন"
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
    "parts",
    0.3,
    "পার্টস সাপ্লায়ার",
    7
   ],
   [
    "commission",
    0.15,
    "টেকনিশিয়ানের সাপ্তাহিক কমিশন",
    7
   ],
   [
    "fuel",
    0.06,
    "পিকআপ ভ্যানের জ্বালানি",
    7
   ]
  ],
  "oneOff": [
   [
    8,
    "fuel",
    160000,
    "ভ্যানের ইঞ্জিন মেরামত"
   ]
  ]
 },
 "sections": [
  {
   "id": "requests",
   "key": "fixflow-admin:requests",
   "prefix": "FX",
   "emoji": "🔧",
   "label": "Service request",
   "kpiLabel": "আজকের request",
   "title": "name",
   "hint": "Website-এর \"Book a Service\" — কল করে visit-এর সময় ঠিক করুন, কাজ শেষে \"কাজ শেষ\" করুন।",
   "statuses": [
    [
     "new",
     "নতুন",
     "#1D4ED8"
    ],
    [
     "scheduled",
     "Visit ঠিক হয়েছে",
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
    ],
    [
     "msg",
     "সমস্যা"
    ]
   ],
   "seed": [
    {
     "ago": 8,
     "status": "new",
     "name": "মাহমুদুল হাসান",
     "phone": "01700005101",
     "svc": "General Repair",
     "svcArr": [
      [
       "General Repair",
       1
      ]
     ],
     "date": "আজ",
     "addr": "মিরপুর ১০",
     "msg": "রান্নাঘরের পাইপ লিক"
    },
    {
     "ago": 35,
     "status": "new",
     "name": "সাদিয়া ইসলাম",
     "phone": "01700005102",
     "svc": "Emergency",
     "svcArr": [
      [
       "Emergency",
       1
      ]
     ],
     "date": "আগামীকাল",
     "addr": "ধানমন্ডি ৯/এ",
     "msg": "বাথরুমের ড্রেন আটকে আছে"
    },
    {
     "ago": 95,
     "status": "cancel",
     "name": "আরিফ হোসেন",
     "phone": "01700005103",
     "svc": "Water Heater",
     "svcArr": [
      [
       "Water Heater",
       1
      ]
     ],
     "date": "আজ",
     "addr": "উত্তরা সেক্টর ১১",
     "msg": "গিজার কাজ করছে না"
    },
    {
     "ago": 210,
     "status": "done",
     "name": "মাহমুদুল হাসান",
     "phone": "01700005101",
     "svc": "Drain Cleaning",
     "svcArr": [
      [
       "Drain Cleaning",
       1
      ]
     ],
     "date": "গতকাল",
     "addr": "গুলশান-১",
     "msg": "নতুন বেসিন বসাতে হবে"
    },
    {
     "ago": 480,
     "status": "scheduled",
     "name": "শাকিল খান",
     "phone": "01700005105",
     "svc": "Leak Detection",
     "svcArr": [
      [
       "Leak Detection",
       1
      ]
     ],
     "date": "২৯ নভেম্বর",
     "addr": "মগবাজার",
     "msg": "রান্নাঘরের পাইপ লিক"
    },
    {
     "ago": 900,
     "status": "new",
     "name": "সাদিয়া ইসলাম",
     "phone": "01700005102",
     "svc": "Installation",
     "svcArr": [
      [
       "Installation",
       1
      ]
     ],
     "date": "২৬ নভেম্বর",
     "addr": "বাড্ডা",
     "msg": "বাথরুমের ড্রেন আটকে আছে"
    },
    {
     "ago": 1500,
     "status": "cancel",
     "name": "রাকিব হাসান",
     "phone": "01700005107",
     "svc": "General Repair",
     "svcArr": [
      [
       "General Repair",
       1
      ]
     ],
     "date": "২৩ নভেম্বর",
     "addr": "লালমাটিয়া",
     "msg": "গিজার কাজ করছে না"
    },
    {
     "ago": 2600,
     "status": "done",
     "name": "মৌমিতা দাস",
     "phone": "01700005108",
     "svc": "Emergency",
     "svcArr": [
      [
       "Emergency",
       1
      ]
     ],
     "date": "আজ",
     "addr": "মিরপুর ১০",
     "msg": "নতুন বেসিন বসাতে হবে"
    }
   ]
  }
 ]
};
