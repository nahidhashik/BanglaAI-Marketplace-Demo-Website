// BanglaAI Claude Masterclass admin panel — website-এর Enroll form এখানে আসে
window.ADMIN = {
 "brand": "BanglaAI Masterclass",
 "prefix": "masterclass",
 "site": "index.html",
 "colors": {
  "line": "#0F766E",
  "p": "#0A1228",
  "p2": "#363D4F",
  "a": "#F97316",
  "onA": "#1A1A1A"
 },
 "mark": "<svg width=\"22\" height=\"22\" viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.9\" stroke-linecap=\"round\" stroke-linejoin=\"round\" aria-hidden=\"true\"><rect x=\"3\" y=\"5\" width=\"18\" height=\"14\" rx=\"4\"/><path d=\"M10.2 9.2v5.6l4.6-2.8z\"/></svg>",
 "chart": {
  "section": "enroll",
  "field": "srcArr",
  "title": "শিক্ষার্থীরা কোথা থেকে আসছেন"
 },
 "finance": {
  "mode": "retail",
  "months": 24,
  "base": 450000,
  "growth": 0.03,
  "inflation": 0.004,
  "target": 520000,
  "avgOrder": 199,
  "season": [
   1.15,
   1.05,
   0.75,
   0.8,
   0.95,
   1.0,
   1.1,
   1.05,
   0.95,
   1.0,
   1.05,
   1.1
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
  "dayLabel": "Online Enroll",
  "revName": "কোর্স ফি",
  "cogsName": "Payment gateway চার্জ",
  "unit": "Enroll",
  "payHint": "bKash, Nagad আর কার্ডে আসা কোর্স ফি।",
  "expHint": "Instructor, বিজ্ঞাপন, software — সব খরচ।",
  "methods": [
   [
    "bkash",
    "bKash",
    0.6
   ],
   [
    "nagad",
    "Nagad",
    0.3
   ],
   [
    "card",
    "কার্ড",
    0.1
   ]
  ],
  "refundRate": 0.02,
  "refundWhy": [
   "ভুল করে দুইবার পেমেন্ট"
  ],
  "cats": [
   [
    "gateway",
    "Payment gateway চার্জ",
    "#B45309",
    1
   ],
   [
    "ads",
    "Facebook/YouTube বিজ্ঞাপন",
    "#DB2777"
   ],
   [
    "salary",
    "Instructor ও support টিম",
    "#0A1228"
   ],
   [
    "software",
    "Zoom, LMS, AI subscription",
    "#7C3AED"
   ],
   [
    "rent",
    "অফিস ভাড়া",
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
    "salary",
    120000,
    28,
    "Instructor + ২ জন support"
   ],
   [
    "software",
    25000,
    8,
    "Zoom Pro, LMS, Claude Pro"
   ],
   [
    "rent",
    30000,
    5,
    "ছোট অফিস ভাড়া"
   ],
   [
    "other",
    10000,
    20,
    "ইন্টারনেট, অন্যান্য"
   ]
  ],
  "variable": [
   [
    "ads",
    0.25,
    "Facebook / YouTube বিজ্ঞাপন",
    7
   ],
   [
    "gateway",
    0.015,
    "Payment gateway চার্জ",
    30
   ]
  ],
  "oneOff": [],
  "source": {
   "section": "enroll",
   "amount": "fee",
   "paid": [
    "paid",
    "joined"
   ],
   "due": [
    "new"
   ],
   "method": "bkash"
  }
 },
 "sections": [
  {
   "id": "enroll",
   "key": "masterclass-admin:enroll",
   "prefix": "EN",
   "emoji": "🎓",
   "label": "Enroll",
   "kpiLabel": "আজকের Enroll",
   "title": "name",
   "hint": "Website-এর Enroll form — bKash/Nagad-এ ফি পেলে \"পেমেন্ট হয়েছে\", class-এর link পাঠিয়ে \"ক্লাসে যোগ দিয়েছেন\" করুন।",
   "statuses": [
    [
     "new",
     "নতুন",
     "#1D4ED8"
    ],
    [
     "paid",
     "পেমেন্ট হয়েছে",
     "#B45309"
    ],
    [
     "joined",
     "ক্লাসে যোগ দিয়েছেন",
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
     "শিক্ষার্থী",
     ""
    ],
    [
     "job",
     "পেশা",
     "",
     1
    ],
    [
     "src",
     "কোথা থেকে",
     "",
     1
    ],
    [
     "fee",
     "ফি",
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
     "email",
     "ইমেইল"
    ],
    [
     "job",
     "পেশা"
    ],
    [
     "src",
     "কোথা থেকে শুনেছেন"
    ],
    [
     "msg",
     "বার্তা"
    ],
    [
     "fee",
     "ফি",
     "money"
    ]
   ],
   "amount": "fee",
   "amountLabel": "আজকের ফি",
   "cancel": "cancel",
   "seed": [
    {
     "ago": 8,
     "status": "new",
     "name": "রাকিব হাসান",
     "phone": "01700004101",
     "email": "student1@demo.com",
     "job": "শিক্ষার্থী",
     "src": "Facebook",
     "srcArr": [
      [
       "Facebook",
       1
      ]
     ],
     "fee": 199
    },
    {
     "ago": 35,
     "status": "new",
     "name": "মৌমিতা দাস",
     "phone": "01700004102",
     "email": "student2@demo.com",
     "job": "চাকরিজীবী",
     "src": "WhatsApp group",
     "srcArr": [
      [
       "WhatsApp group",
       1
      ]
     ],
     "fee": 199
    },
    {
     "ago": 95,
     "status": "cancel",
     "name": "ইমতিয়াজ করিম",
     "phone": "01700004103",
     "email": "student3@demo.com",
     "job": "ব্যবসায়ী",
     "src": "YouTube",
     "srcArr": [
      [
       "YouTube",
       1
      ]
     ],
     "fee": 199
    },
    {
     "ago": 210,
     "status": "joined",
     "name": "রাকিব হাসান",
     "phone": "01700004101",
     "email": "student4@demo.com",
     "job": "Freelancer",
     "src": "Google",
     "srcArr": [
      [
       "Google",
       1
      ]
     ],
     "fee": 199
    },
    {
     "ago": 480,
     "status": "paid",
     "name": "সোহেল রানা",
     "phone": "01700004105",
     "email": "student5@demo.com",
     "job": "শিক্ষক",
     "src": "বন্ধুর কাছে",
     "srcArr": [
      [
       "বন্ধুর কাছে",
       1
      ]
     ],
     "fee": 199
    },
    {
     "ago": 900,
     "status": "new",
     "name": "মৌমিতা দাস",
     "phone": "01700004102",
     "email": "student6@demo.com",
     "job": "শিক্ষার্থী",
     "src": "Facebook",
     "srcArr": [
      [
       "Facebook",
       1
      ]
     ],
     "fee": 199
    },
    {
     "ago": 1500,
     "status": "cancel",
     "name": "নাঈম ইসলাম",
     "phone": "01700004107",
     "email": "student7@demo.com",
     "job": "চাকরিজীবী",
     "src": "WhatsApp group",
     "srcArr": [
      [
       "WhatsApp group",
       1
      ]
     ],
     "fee": 199
    },
    {
     "ago": 2600,
     "status": "joined",
     "name": "রাফিয়া সুলতানা",
     "phone": "01700004108",
     "email": "student8@demo.com",
     "job": "ব্যবসায়ী",
     "src": "YouTube",
     "srcArr": [
      [
       "YouTube",
       1
      ]
     ],
     "fee": 199
    }
   ]
  }
 ]
};
