// Reelora admin panel — website-এর sign up (free trial) এখানে আসে
window.ADMIN = {
 "brand": "Reelora",
 "prefix": "reelora",
 "site": "index.html",
 "colors": {
  "line": "#0F766E",
  "p": "#08070D",
  "p2": "#343439",
  "a": "#FF2E88",
  "onA": "#1A1A1A"
 },
 "mark": "<svg width=\"22\" height=\"22\" viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.9\" stroke-linecap=\"round\" stroke-linejoin=\"round\" aria-hidden=\"true\"><circle cx=\"12\" cy=\"12\" r=\"9\"/><path d=\"M10 8.6v6.8l5.6-3.4z\"/><circle cx=\"12\" cy=\"4.9\" r=\".9\"/><circle cx=\"12\" cy=\"19.1\" r=\".9\"/><circle cx=\"4.9\" cy=\"12\" r=\".9\"/><circle cx=\"19.1\" cy=\"12\" r=\".9\"/></svg>",
 "chart": {
  "section": "signups",
  "field": "planArr",
  "title": "কোন plan বেশি নেয়"
 },
 "finance": {
  "mode": "retail",
  "months": 24,
  "base": 3500000,
  "growth": 0.02,
  "inflation": 0.004,
  "target": 4020000,
  "avgOrder": 299,
  "season": [
   1.0,
   0.98,
   1.1,
   1.15,
   1.05,
   1.0,
   1.05,
   1.02,
   0.98,
   1.0,
   1.02,
   1.08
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
  "dayLabel": "App + website",
  "revName": "Subscription",
  "cogsName": "Content license ও streaming খরচ",
  "unit": "subscription",
  "payHint": "bKash, Nagad, কার্ডে আসা মাসিক subscription।",
  "expHint": "Content license, server, বেতন, বিজ্ঞাপন — সব খরচ।",
  "methods": [
   [
    "bkash",
    "bKash",
    0.45
   ],
   [
    "nagad",
    "Nagad",
    0.2
   ],
   [
    "card",
    "কার্ড",
    0.3
   ],
   [
    "bank",
    "ব্যাংক",
    0.05
   ]
  ],
  "refundRate": 0.03,
  "refundWhy": [
   "ভুল plan",
   "দুইবার কাটা"
  ],
  "cats": [
   [
    "license",
    "Movie/series license",
    "#B45309",
    1
   ],
   [
    "cdn",
    "Server ও CDN",
    "#CA8A04",
    1
   ],
   [
    "gateway",
    "Payment চার্জ",
    "#0E7490",
    1
   ],
   [
    "salary",
    "বেতন",
    "#08070D"
   ],
   [
    "marketing",
    "বিজ্ঞাপন",
    "#DB2777"
   ],
   [
    "rent",
    "অফিস",
    "#1D4ED8"
   ],
   [
    "other",
    "অন্যান্য",
    "#9CA3AF"
   ]
  ],
  "fixed": [
   [
    "license",
    1400000,
    3,
    "মাসিক content license"
   ],
   [
    "salary",
    700000,
    28,
    "৩০ জনের টিম"
   ],
   [
    "marketing",
    350000,
    12,
    "Facebook, YouTube, influencer"
   ],
   [
    "rent",
    120000,
    5,
    "অফিস ভাড়া"
   ],
   [
    "other",
    40000,
    20,
    "অন্যান্য"
   ]
  ],
  "variable": [
   [
    "cdn",
    0.12,
    "Server ও CDN বিল",
    30
   ],
   [
    "gateway",
    0.02,
    "Payment gateway চার্জ",
    30
   ]
  ],
  "oneOff": [],
  "source": {
   "section": "signups",
   "amount": "price",
   "paid": [
    "paid"
   ],
   "due": [],
   "method": "bkash"
  }
 },
 "sections": [
  {
   "id": "signups",
   "key": "reelora-admin:signups",
   "prefix": "RL",
   "emoji": "🎬",
   "label": "Sign up / subscriber",
   "kpiLabel": "আজকের sign up",
   "title": "name",
   "hint": "Website-এর \"Start Watching\" — ৭ দিনের ট্রায়াল শেষে টাকা দিলে \"Subscribe করেছেন\"।",
   "statuses": [
    [
     "trial",
     "ফ্রি ট্রায়াল",
     "#1D4ED8"
    ],
    [
     "paid",
     "Subscribe করেছেন",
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
     "নাম",
     ""
    ],
    [
     "plan",
     "Plan",
     ""
    ],
    [
     "price",
     "মাসিক",
     "money"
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
     "plan",
     "Plan"
    ],
    [
     "price",
     "মাসিক ফি",
     "money"
    ]
   ],
   "amount": "price",
   "amountLabel": "আজকের নতুন subscription",
   "cancel": "cancel",
   "seed": [
    {
     "ago": 8,
     "status": "trial",
     "name": "ইমতিয়াজ করিম",
     "phone": "01700009101",
     "plan": "Mobile",
     "planArr": [
      [
       "Mobile",
       1
      ]
     ],
     "price": 149
    },
    {
     "ago": 35,
     "status": "cancel",
     "name": "লাবিবা চৌধুরী",
     "phone": "01700009102",
     "plan": "Premium",
     "planArr": [
      [
       "Premium",
       1
      ]
     ],
     "price": 449
    },
    {
     "ago": 95,
     "status": "trial",
     "name": "সোহেল রানা",
     "phone": "01700009103",
     "plan": "Standard",
     "planArr": [
      [
       "Standard",
       1
      ]
     ],
     "price": 299
    },
    {
     "ago": 210,
     "status": "paid",
     "name": "ইমতিয়াজ করিম",
     "phone": "01700009101",
     "plan": "Mobile",
     "planArr": [
      [
       "Mobile",
       1
      ]
     ],
     "price": 149
    },
    {
     "ago": 480,
     "status": "cancel",
     "name": "নাঈম ইসলাম",
     "phone": "01700009105",
     "plan": "Premium",
     "planArr": [
      [
       "Premium",
       1
      ]
     ],
     "price": 449
    },
    {
     "ago": 900,
     "status": "trial",
     "name": "লাবিবা চৌধুরী",
     "phone": "01700009102",
     "plan": "Standard",
     "planArr": [
      [
       "Standard",
       1
      ]
     ],
     "price": 299
    },
    {
     "ago": 1500,
     "status": "paid",
     "name": "তানভীর আহমেদ",
     "phone": "01700009107",
     "plan": "Mobile",
     "planArr": [
      [
       "Mobile",
       1
      ]
     ],
     "price": 149
    },
    {
     "ago": 2600,
     "status": "cancel",
     "name": "নুসরাত জাহান",
     "phone": "01700009108",
     "plan": "Premium",
     "planArr": [
      [
       "Premium",
       1
      ]
     ],
     "price": 449
    }
   ]
  }
 ]
};
