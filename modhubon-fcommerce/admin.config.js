// মধুবন admin panel — website-এর অর্ডার এখানে আসে, স্টক নিজে থেকে কমে
window.ADMIN = {
 "brand": "মধুবন",
 "prefix": "modhubon",
 "site": "index.html",
 "colors": {
  "line": "#0F766E",
  "p": "#163A24",
  "p2": "#405D4B",
  "a": "#E9A21B",
  "onA": "#1A1A1A"
 },
 "mark": "<svg width=\"22\" height=\"22\" viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.9\" stroke-linecap=\"round\" stroke-linejoin=\"round\" aria-hidden=\"true\"><path d=\"M12 2.5l8.2 4.75v9.5L12 21.5l-8.2-4.75v-9.5z\"/><path d=\"M12 7.2c1.9 2.6 3 4.3 3 5.8a3 3 0 0 1-6 0c0-1.5 1.1-3.2 3-5.8z\"/></svg>",
 "chart": {
  "section": "orders",
  "field": "itemsArr",
  "title": "কোন প্যাকেজ বেশি চলে"
 },
 "stock": {
  "section": "orders",
  "field": "itemsArr",
  "hint": "গুদামের মধু — শুরুর স্টক + নতুন চালান − website বিক্রি (বাতিল বাদে)। কম হলে মৌয়ালদের আগে থেকে জানান।",
  "items": [
   [
    "৫০০ গ্রাম",
    60,
    25,
    "বোতল"
   ],
   [
    "১ কেজি",
    45,
    20,
    "বোতল"
   ],
   [
    "২ কেজি",
    14,
    10,
    "জার"
   ]
  ]
 },
 "finance": {
  "mode": "retail",
  "months": 24,
  "base": 1100000,
  "growth": 0.014,
  "inflation": 0.004,
  "target": 1260000,
  "avgOrder": 1100,
  "season": [
   1.25,
   1.1,
   0.85,
   1.0,
   1.05,
   0.95,
   0.85,
   0.88,
   0.92,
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
  "dayLabel": "Website + Facebook",
  "revName": "মধু বিক্রি",
  "cogsName": "মধু কেনা, বোতল ও কুরিয়ার",
  "unit": "অর্ডার",
  "payHint": "COD-র টাকা কুরিয়ার থেকে, আর bKash/Nagad অগ্রিম।",
  "expHint": "মৌয়ালদের কাছ থেকে মধু, বোতল, কুরিয়ার, বিজ্ঞাপন — সব খরচ।",
  "methods": [
   [
    "cod",
    "কুরিয়ার COD",
    0.6
   ],
   [
    "bkash",
    "bKash",
    0.3
   ],
   [
    "nagad",
    "Nagad",
    0.1
   ]
  ],
  "refundRate": 0.04,
  "refundWhy": [
   "কুরিয়ারে ফেরত",
   "বোতল ভাঙা"
  ],
  "cats": [
   [
    "honey",
    "মৌয়ালদের কাছ থেকে মধু",
    "#B45309",
    1
   ],
   [
    "bottle",
    "বোতল, লেবেল, প্যাকেজিং",
    "#CA8A04",
    1
   ],
   [
    "courier",
    "কুরিয়ার চার্জ",
    "#7C3AED",
    1
   ],
   [
    "ads",
    "Facebook বিজ্ঞাপন",
    "#DB2777"
   ],
   [
    "salary",
    "স্টাফ বেতন",
    "#163A24"
   ],
   [
    "rent",
    "গুদাম ভাড়া",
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
    "৪ জন স্টাফ (প্যাকিং + কল)"
   ],
   [
    "rent",
    40000,
    5,
    "গুদাম ভাড়া"
   ],
   [
    "other",
    18000,
    20,
    "বিদ্যুৎ, ইন্টারনেট, অন্যান্য"
   ]
  ],
  "variable": [
   [
    "honey",
    0.45,
    "মৌয়ালদের কাছ থেকে মধু কেনা",
    15
   ],
   [
    "bottle",
    0.06,
    "বোতল ও লেবেল",
    15
   ],
   [
    "courier",
    0.08,
    "কুরিয়ার বিল",
    7
   ],
   [
    "ads",
    0.1,
    "Facebook বিজ্ঞাপন",
    7
   ]
  ],
  "oneOff": [
   [
    4,
    "other",
    60000,
    "মধু পরীক্ষার ল্যাব রিপোর্ট"
   ]
  ],
  "source": {
   "section": "orders",
   "amount": "total",
   "paid": [
    "done"
   ],
   "due": [
    "shipped"
   ],
   "method": "cod"
  }
 },
 "sections": [
  {
   "id": "orders",
   "key": "modhubon-admin:orders",
   "prefix": "MD",
   "emoji": "🍯",
   "label": "অর্ডার",
   "kpiLabel": "আজকের অর্ডার",
   "title": "name",
   "hint": "Website-এর অর্ডার form — কল করে কনফার্ম, কুরিয়ারে দিলে \"কুরিয়ারে\", টাকা পেলে \"ডেলিভারি হয়েছে\"।",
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
     "shipped",
     "কুরিয়ারে",
     "#7C3AED"
    ],
    [
     "done",
     "ডেলিভারি হয়েছে",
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
     "অর্ডার নং",
     ""
    ],
    [
     "name",
     "গ্রাহক",
     ""
    ],
    [
     "pkg",
     "প্যাকেজ",
     ""
    ],
    [
     "addr",
     "ঠিকানা",
     "",
     1
    ],
    [
     "total",
     "মোট",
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
     "গ্রাহক"
    ],
    [
     "phone",
     "ফোন"
    ],
    [
     "addr",
     "ঠিকানা"
    ],
    [
     "pkg",
     "প্যাকেজ"
    ],
    [
     "total",
     "মোট (ডেলিভারিসহ)",
     "money"
    ],
    [
     "pay",
     "পেমেন্ট"
    ]
   ],
   "amount": "total",
   "amountLabel": "আজকের বিক্রি",
   "cancel": "cancel",
   "seed": [
    {
     "ago": 8,
     "status": "new",
     "name": "শাকিল খান",
     "phone": "01700007101",
     "pkg": "১ কেজি × 2",
     "itemsArr": [
      [
       "১ কেজি",
       2
      ]
     ],
     "addr": "মিরপুর, ঢাকা",
     "total": 2020,
     "pay": "ক্যাশ অন ডেলিভারি"
    },
    {
     "ago": 35,
     "status": "done",
     "name": "তাহমিনা রহমান",
     "phone": "01700007102",
     "pkg": "৫০০ গ্রাম × 1",
     "itemsArr": [
      [
       "৫০০ গ্রাম",
       1
      ]
     ],
     "addr": "আগ্রাবাদ, চট্টগ্রাম",
     "total": 580,
     "pay": "ক্যাশ অন ডেলিভারি"
    },
    {
     "ago": 95,
     "status": "new",
     "name": "রাকিব হাসান",
     "phone": "01700007103",
     "pkg": "২ কেজি × 1",
     "itemsArr": [
      [
       "২ কেজি",
       1
      ]
     ],
     "addr": "জিন্দাবাজার, সিলেট",
     "total": 1850,
     "pay": "ক্যাশ অন ডেলিভারি"
    },
    {
     "ago": 210,
     "status": "shipped",
     "name": "শাকিল খান",
     "phone": "01700007101",
     "pkg": "১ কেজি × 2",
     "itemsArr": [
      [
       "১ কেজি",
       2
      ]
     ],
     "addr": "ধানমন্ডি, ঢাকা",
     "total": 1960,
     "pay": "ক্যাশ অন ডেলিভারি"
    },
    {
     "ago": 480,
     "status": "cancel",
     "name": "ইমতিয়াজ করিম",
     "phone": "01700007105",
     "pkg": "৫০০ গ্রাম × 1",
     "itemsArr": [
      [
       "৫০০ গ্রাম",
       1
      ]
     ],
     "addr": "রাজশাহী সদর",
     "total": 640,
     "pay": "ক্যাশ অন ডেলিভারি"
    },
    {
     "ago": 900,
     "status": "confirmed",
     "name": "তাহমিনা রহমান",
     "phone": "01700007102",
     "pkg": "২ কেজি × 1",
     "itemsArr": [
      [
       "২ কেজি",
       1
      ]
     ],
     "addr": "খুলনা সদর",
     "total": 1850,
     "pay": "ক্যাশ অন ডেলিভারি"
    },
    {
     "ago": 1500,
     "status": "done",
     "name": "সোহেল রানা",
     "phone": "01700007107",
     "pkg": "১ কেজি × 2",
     "itemsArr": [
      [
       "১ কেজি",
       2
      ]
     ],
     "addr": "উত্তরা, ঢাকা",
     "total": 2020,
     "pay": "ক্যাশ অন ডেলিভারি"
    },
    {
     "ago": 2600,
     "status": "new",
     "name": "জান্নাতুল ফেরদৌস",
     "phone": "01700007108",
     "pkg": "৫০০ গ্রাম × 1",
     "itemsArr": [
      [
       "৫০০ গ্রাম",
       1
      ]
     ],
     "addr": "বগুড়া সদর",
     "total": 580,
     "pay": "ক্যাশ অন ডেলিভারি"
    }
   ]
  }
 ]
};
