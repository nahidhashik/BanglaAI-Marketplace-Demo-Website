// Nexora admin panel — website-এর consultation request এখানে আসে
window.ADMIN = {
 "brand": "Nexora",
 "prefix": "nexora",
 "site": "index.html",
 "colors": {
  "line": "#0F766E",
  "p": "#0E0F0C",
  "p2": "#393A38",
  "a": "#C6F432",
  "onA": "#1A1A1A"
 },
 "mark": "<svg width=\"22\" height=\"22\" viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.9\" stroke-linecap=\"round\" stroke-linejoin=\"round\" aria-hidden=\"true\"><path d=\"M7 17V7l10 10V7\"/><ellipse cx=\"12\" cy=\"12\" rx=\"10\" ry=\"4.2\" transform=\"rotate(-25 12 12)\"/></svg>",
 "chart": {
  "section": "leads",
  "field": "svcArr",
  "title": "কোন সেবার চাহিদা বেশি"
 },
 "finance": {
  "mode": "invoice",
  "months": 24,
  "base": 2400000,
  "growth": 0.014,
  "inflation": 0.004,
  "target": 2760000,
  "avgOrder": 0,
  "season": [
   1.1,
   1.05,
   0.75,
   0.8,
   1.0,
   0.95,
   1.0,
   1.0,
   1.05,
   1.1,
   1.1,
   1.15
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
  "revName": "Retainer ও প্রজেক্ট ফি",
  "cogsName": "Freelancer ও প্রজেক্টের সরাসরি খরচ",
  "unit": "বিল",
  "payHint": "Client-দের মাসিক retainer আর প্রজেক্টের বিল — কে দিয়েছেন, কার বাকি।",
  "expHint": "বেতন, software, freelancer — সব খরচ।",
  "methods": [
   [
    "bank",
    "ব্যাংক ট্রান্সফার",
    0
   ],
   [
    "bkash",
    "bKash",
    0
   ],
   [
    "cheque",
    "চেক",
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
    "freelance",
    "Freelancer ও stock asset",
    "#B45309",
    1
   ],
   [
    "salary",
    "টিমের বেতন",
    "#0E0F0C"
   ],
   [
    "rent",
    "অফিস ভাড়া",
    "#1D4ED8"
   ],
   [
    "software",
    "Adobe, Figma, tools",
    "#7C3AED"
   ],
   [
    "marketing",
    "নিজের মার্কেটিং",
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
    950000,
    28,
    "১৬ জনের টিম"
   ],
   [
    "rent",
    150000,
    5,
    "অফিস ভাড়া — বনানী"
   ],
   [
    "software",
    60000,
    8,
    "Adobe CC, Figma, Canva, hosting"
   ],
   [
    "marketing",
    40000,
    12,
    "LinkedIn ও Facebook"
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
    "freelance",
    0.1,
    "Freelancer ও stock asset",
    30
   ]
  ],
  "oneOff": [],
  "projectAvg": 150000,
  "clients": [
   [
    "Kacchi House",
    "Social media retainer",
    120000,
    0
   ],
   [
    "Urban Threads",
    "Digital marketing retainer",
    150000,
    2
   ],
   [
    "Nirvana Spa",
    "Content retainer",
    70000,
    6
   ],
   [
    "Shapla Electronics",
    "Ads management",
    180000,
    0
   ],
   [
    "Dhaka Dental Care",
    "SEO retainer",
    60000,
    10
   ],
   [
    "Ghorer Bazar",
    "Content + ads",
    140000,
    4
   ]
  ],
  "projects": [
   [
    "Website design ও development",
    350000
   ],
   [
    "Brand identity",
    180000
   ],
   [
    "Product photoshoot",
    90000
   ],
   [
    "Launch campaign",
    250000
   ]
  ],
  "projectClients": [
   "Petpal BD",
   "Bhai Bhai Sweets",
   "Arshi Fashion",
   "Medibox Pharmacy",
   "Tech Haat",
   "Shonali Tea"
  ]
 },
 "sections": [
  {
   "id": "leads",
   "key": "nexora-admin:leads",
   "prefix": "NX",
   "emoji": "🚀",
   "label": "Consultation lead",
   "kpiLabel": "আজকের lead",
   "title": "name",
   "hint": "Website-এর \"Request Consultation\" — strategist কল করবেন, proposal পাঠিয়ে status বদলান।",
   "statuses": [
    [
     "new",
     "নতুন",
     "#1D4ED8"
    ],
    [
     "call",
     "কল হয়েছে",
     "#B45309"
    ],
    [
     "proposal",
     "Proposal পাঠানো",
     "#7C3AED"
    ],
    [
     "won",
     "Client হয়েছেন",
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
     "biz",
     "ব্যবসা",
     ""
    ],
    [
     "svc",
     "সেবা",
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
     "biz",
     "ব্যবসা"
    ],
    [
     "svc",
     "সেবা"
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
     "name": "তানভীর আহমেদ",
     "phone": "01700008101",
     "biz": "Kacchi House",
     "svc": "Content Marketing",
     "svcArr": [
      [
       "Content Marketing",
       1
      ]
     ],
     "msg": "মাসে ২০টা post আর reels লাগবে"
    },
    {
     "ago": 35,
     "status": "won",
     "name": "নুসরাত জাহান",
     "phone": "01700008102",
     "biz": "Urban Threads",
     "svc": "Brand Identity",
     "svcArr": [
      [
       "Brand Identity",
       1
      ]
     ],
     "msg": "নতুন website, bKash payment সহ"
    },
    {
     "ago": 95,
     "status": "new",
     "name": "মাহমুদুল হাসান",
     "phone": "01700008103",
     "biz": "Nirvana Spa",
     "svc": "IT Consulting",
     "svcArr": [
      [
       "IT Consulting",
       1
      ]
     ],
     "msg": "Brand logo আর packaging"
    },
    {
     "ago": 210,
     "status": "proposal",
     "name": "তানভীর আহমেদ",
     "phone": "01700008101",
     "biz": "Shapla Electronics",
     "svc": "Web Design",
     "svcArr": [
      [
       "Web Design",
       1
      ]
     ],
     "msg": "Google Ads চালাতে চাই"
    },
    {
     "ago": 480,
     "status": "lost",
     "name": "আরিফ হোসেন",
     "phone": "01700008105",
     "biz": "Dhaka Dental Care",
     "svc": "Digital Marketing",
     "svcArr": [
      [
       "Digital Marketing",
       1
      ]
     ],
     "msg": "মাসে ২০টা post আর reels লাগবে"
    },
    {
     "ago": 900,
     "status": "call",
     "name": "নুসরাত জাহান",
     "phone": "01700008102",
     "biz": "Ghorer Bazar",
     "svc": "Graphic Design",
     "svcArr": [
      [
       "Graphic Design",
       1
      ]
     ],
     "msg": "নতুন website, bKash payment সহ"
    },
    {
     "ago": 1500,
     "status": "won",
     "name": "শাকিল খান",
     "phone": "01700008107",
     "biz": "Petpal BD",
     "svc": "Content Marketing",
     "svcArr": [
      [
       "Content Marketing",
       1
      ]
     ],
     "msg": "Brand logo আর packaging"
    },
    {
     "ago": 2600,
     "status": "new",
     "name": "তাহমিনা রহমান",
     "phone": "01700008108",
     "biz": "Kacchi House",
     "svc": "Brand Identity",
     "svcArr": [
      [
       "Brand Identity",
       1
      ]
     ],
     "msg": "Google Ads চালাতে চাই"
    }
   ]
  }
 ]
};
