// Haventa admin panel — website-এর site visit request আর ইমেইল subscriber এখানে আসে
window.ADMIN = {
 "brand": "Haventa",
 "prefix": "haventa",
 "site": "index.html",
 "colors": {
  "line": "#0F766E",
  "p": "#1F4D3A",
  "p2": "#476D5D",
  "a": "#E0784E",
  "onA": "#1A1A1A"
 },
 "mark": "<svg width=\"22\" height=\"22\" viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.9\" stroke-linecap=\"round\" stroke-linejoin=\"round\" aria-hidden=\"true\"><path d=\"M3.5 11L12 4l8.5 7\"/><path d=\"M6 9.5v10h12v-10\"/><path d=\"M12 19.5v-4.5c0-2.2 1.4-3.6 3.4-3.9-.2 2.2-1.4 3.6-3.4 3.9\"/></svg>",
 "chart": {
  "section": "visits",
  "field": "typeArr",
  "title": "কী চাইছেন — কেনা, বেচা না ভাড়া"
 },
 "finance": {
  "mode": "invoice",
  "months": 24,
  "base": 5200000,
  "growth": 0.014,
  "inflation": 0.004,
  "target": 5980000,
  "avgOrder": 0,
  "season": [
   1.2,
   1.1,
   0.7,
   0.75,
   0.9,
   0.95,
   0.9,
   0.95,
   1.0,
   1.05,
   1.15,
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
  "dayLabel": "",
  "revName": "Commission, বুকিং ও ভাড়া ব্যবস্থাপনা",
  "cogsName": "Agent-দের কমিশন ও সাইট খরচ",
  "unit": "বিল",
  "payHint": "Flat বিক্রির কমিশন, বুকিং মানি আর ভাড়া ব্যবস্থাপনার মাসিক ফি।",
  "expHint": "বেতন, বিজ্ঞাপন, agent কমিশন — সব খরচ।",
  "methods": [
   [
    "bank",
    "ব্যাংক ট্রান্সফার",
    0
   ],
   [
    "cheque",
    "চেক",
    0
   ],
   [
    "bkash",
    "bKash",
    0
   ],
   [
    "cash",
    "ক্যাশ",
    0
   ]
  ],
  "refundRate": 0.04,
  "refundWhy": [
   "বাতিল",
   "ভুল বুকিং"
  ],
  "cats": [
   [
    "agent",
    "Agent কমিশন",
    "#B45309",
    1
   ],
   [
    "site",
    "সাইট ভিজিট ও শো-ফ্ল্যাট",
    "#CA8A04",
    1
   ],
   [
    "salary",
    "বেতন",
    "#1F4D3A"
   ],
   [
    "rent",
    "অফিস ভাড়া",
    "#1D4ED8"
   ],
   [
    "utility",
    "বিল",
    "#0E7490"
   ],
   [
    "marketing",
    "বিজ্ঞাপন ও মেলা",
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
    900000,
    28,
    "২২ জন advisor ও স্টাফ"
   ],
   [
    "rent",
    220000,
    5,
    "অফিস ভাড়া — গুলশান"
   ],
   [
    "utility",
    40000,
    10,
    "বিল"
   ],
   [
    "marketing",
    350000,
    12,
    "Facebook, Bikroy, billboard"
   ],
   [
    "other",
    30000,
    20,
    "অন্যান্য"
   ]
  ],
  "variable": [
   [
    "agent",
    0.22,
    "Agent-দের মাসিক কমিশন",
    30
   ],
   [
    "site",
    0.04,
    "গাড়ি, শো-ফ্ল্যাট সাজানো",
    30
   ]
  ],
  "oneOff": [
   [
    12,
    "marketing",
    450000,
    "Real Estate মেলায় স্টল"
   ]
  ],
  "projectAvg": 320000,
  "clients": [
   [
    "Shanta Tower Owners' Assoc.",
    "ভাড়া ব্যবস্থাপনা",
    120000,
    0
   ],
   [
    "Rupnagar Apartments",
    "ভাড়া ব্যবস্থাপনা",
    80000,
    3
   ],
   [
    "Banani Court",
    "ভাড়া ব্যবস্থাপনা",
    95000,
    9
   ]
  ],
  "projects": [
   [
    "Flat বিক্রির কমিশন",
    650000
   ],
   [
    "বুকিং মানি (developer অংশ)",
    900000
   ],
   [
    "জমি বিক্রির কমিশন",
    500000
   ],
   [
    "Commercial space লিজ",
    350000
   ]
  ],
  "projectClients": [
   "Lakeview Residence",
   "Green Court",
   "Haventa Heights",
   "Palm Grove",
   "Bay View Tower"
  ]
 },
 "sections": [
  {
   "id": "visits",
   "key": "haventa-admin:visits",
   "prefix": "HV",
   "emoji": "🏠",
   "label": "Site visit request",
   "kpiLabel": "আজকের visit request",
   "title": "name",
   "hint": "Website-এর \"Book a site visit\" — advisor কল করে সময় ঠিক করবেন; বুকিং দিলে \"বুকিং দিয়েছেন\" করুন।",
   "statuses": [
    [
     "new",
     "নতুন",
     "#1D4ED8"
    ],
    [
     "confirmed",
     "Visit কনফার্ম",
     "#B45309"
    ],
    [
     "visited",
     "ভিজিট হয়েছে",
     "#7C3AED"
    ],
    [
     "deal",
     "বুকিং দিয়েছেন",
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
     "type",
     "চাহিদা",
     ""
    ],
    [
     "project",
     "প্রজেক্ট",
     "",
     1
    ],
    [
     "date",
     "তারিখ",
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
     "type",
     "চাহিদা"
    ],
    [
     "project",
     "প্রজেক্ট"
    ],
    [
     "date",
     "পছন্দের তারিখ"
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
     "name": "সোহেল রানা",
     "phone": "01700006101",
     "type": "Buy a home",
     "typeArr": [
      [
       "Buy a home",
       1
      ]
     ],
     "project": "Lakeview Residence, Gulshan",
     "date": "৬ ডিসেম্বর",
     "msg": "৩ বেডরুম, ১,৬০০ sq ft খুঁজছি"
    },
    {
     "ago": 35,
     "status": "deal",
     "name": "জান্নাতুল ফেরদৌস",
     "phone": "01700006102",
     "type": "Sell property",
     "typeArr": [
      [
       "Sell property",
       1
      ]
     ],
     "project": "Green Court, Bashundhara",
     "date": "৭ ডিসেম্বর",
     "msg": "কিস্তির সুবিধা আছে?"
    },
    {
     "ago": 95,
     "status": "new",
     "name": "নাঈম ইসলাম",
     "phone": "01700006103",
     "type": "Rent / manage",
     "typeArr": [
      [
       "Rent / manage",
       1
      ]
     ],
     "project": "Haventa Heights, Uttara",
     "date": "আজ",
     "msg": "নিজের ফ্ল্যাট বিক্রি করতে চাই"
    },
    {
     "ago": 210,
     "status": "visited",
     "name": "সোহেল রানা",
     "phone": "01700006101",
     "type": "Buy a home",
     "typeArr": [
      [
       "Buy a home",
       1
      ]
     ],
     "project": "Palm Grove, Dhanmondi",
     "date": "গতকাল",
     "msg": "ভাড়া manage করে দেবেন?"
    },
    {
     "ago": 480,
     "status": "lost",
     "name": "তানভীর আহমেদ",
     "phone": "01700006105",
     "type": "Sell property",
     "typeArr": [
      [
       "Sell property",
       1
      ]
     ],
     "project": "Lakeview Residence, Gulshan",
     "date": "২৯ নভেম্বর",
     "msg": "৩ বেডরুম, ১,৬০০ sq ft খুঁজছি"
    },
    {
     "ago": 900,
     "status": "confirmed",
     "name": "জান্নাতুল ফেরদৌস",
     "phone": "01700006102",
     "type": "Rent / manage",
     "typeArr": [
      [
       "Rent / manage",
       1
      ]
     ],
     "project": "Green Court, Bashundhara",
     "date": "২৫ নভেম্বর",
     "msg": "কিস্তির সুবিধা আছে?"
    },
    {
     "ago": 1500,
     "status": "deal",
     "name": "মাহমুদুল হাসান",
     "phone": "01700006107",
     "type": "Buy a home",
     "typeArr": [
      [
       "Buy a home",
       1
      ]
     ],
     "project": "Haventa Heights, Uttara",
     "date": "২০ নভেম্বর",
     "msg": "নিজের ফ্ল্যাট বিক্রি করতে চাই"
    },
    {
     "ago": 2600,
     "status": "new",
     "name": "সাদিয়া ইসলাম",
     "phone": "01700006108",
     "type": "Sell property",
     "typeArr": [
      [
       "Sell property",
       1
      ]
     ],
     "project": "Palm Grove, Dhanmondi",
     "date": "৬ ডিসেম্বর",
     "msg": "ভাড়া manage করে দেবেন?"
    }
   ]
  },
  {
   "id": "subs",
   "key": "haventa-admin:subs",
   "prefix": "NL",
   "emoji": "✉️",
   "label": "ইমেইল subscriber",
   "kpiLabel": "আজকের subscriber",
   "title": "email",
   "hint": "Hero আর newsletter form-এর ইমেইল — নতুন প্রজেক্টের খবর পাঠাতে।",
   "statuses": [
    [
     "new",
     "নতুন",
     "#1D4ED8"
    ],
    [
     "added",
     "তালিকায় যোগ",
     "#15803D"
    ]
   ],
   "cols": [
    [
     "id",
     "নং",
     ""
    ],
    [
     "email",
     "ইমেইল",
     ""
    ],
    [
     "from",
     "কোথা থেকে",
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
     "email",
     "ইমেইল"
    ],
    [
     "from",
     "কোথা থেকে"
    ]
   ],
   "seed": [
    {
     "ago": 50,
     "status": "new",
     "name": "",
     "phone": "",
     "email": "buyer1@demo.com",
     "from": "Hero form"
    },
    {
     "ago": 700,
     "status": "added",
     "name": "",
     "phone": "",
     "email": "buyer2@demo.com",
     "from": "Newsletter"
    },
    {
     "ago": 2900,
     "status": "added",
     "name": "",
     "phone": "",
     "email": "buyer3@demo.com",
     "from": "Hero form"
    },
    {
     "ago": 5100,
     "status": "added",
     "name": "",
     "phone": "",
     "email": "buyer4@demo.com",
     "from": "Newsletter"
    }
   ]
  }
 ]
};
