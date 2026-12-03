// TripNest admin panel — website-এর trip request আর newsletter subscriber এখানে আসে
window.ADMIN = {
 "brand": "TripNest",
 "prefix": "tripnest",
 "site": "index.html",
 "colors": {
  "line": "#0F766E",
  "p": "#2A1446",
  "p2": "#503E67",
  "a": "#FF6B4A",
  "onA": "#1A1A1A"
 },
 "mark": "<svg width=\"22\" height=\"22\" viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.9\" stroke-linecap=\"round\" stroke-linejoin=\"round\" aria-hidden=\"true\"><path d=\"M3.5 15.5c2.4 3 5.3 4.5 8.5 4.5s6.1-1.5 8.5-4.5\"/><path d=\"M6 15.5c1.8 1.8 3.8 2.6 6 2.6s4.2-.8 6-2.6\"/><path d=\"M5 9.5l13-5-3.6 9-2.9-3.3z\"/><path d=\"M11.5 10.2l6.5-5.7\"/></svg>",
 "chart": {
  "section": "trips",
  "field": "destArr",
  "title": "কোন গন্তব্যের চাহিদা বেশি"
 },
 "finance": {
  "mode": "retail",
  "months": 24,
  "base": 3000000,
  "growth": 0.014,
  "inflation": 0.004,
  "target": 3450000,
  "avgOrder": 45000,
  "season": [
   1.3,
   1.15,
   0.7,
   0.85,
   0.9,
   0.95,
   0.85,
   0.9,
   0.95,
   1.05,
   1.2,
   1.4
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
  "dayLabel": "Travel desk",
  "revName": "ট্যুর প্যাকেজ বিক্রি",
  "cogsName": "হোটেল, টিকিট ও গাড়ির খরচ",
  "unit": "বুকিং",
  "payHint": "গ্রাহকের ব্যাংক ট্রান্সফার, bKash আর কার্ড — প্যাকেজের অগ্রিম ও বাকি টাকা।",
  "expHint": "হোটেল, এয়ার টিকিট, বেতন, বিজ্ঞাপন — সব খরচ।",
  "methods": [
   [
    "bank",
    "ব্যাংক ট্রান্সফার",
    0.45
   ],
   [
    "bkash",
    "bKash",
    0.3
   ],
   [
    "card",
    "কার্ড",
    0.25
   ]
  ],
  "refundRate": 0.04,
  "refundWhy": [
   "ট্রিপ বাতিল",
   "Visa হয়নি"
  ],
  "cats": [
   [
    "hotel",
    "হোটেল ও রিসোর্ট",
    "#B45309",
    1
   ],
   [
    "ticket",
    "এয়ার/বাস টিকিট",
    "#CA8A04",
    1
   ],
   [
    "transport",
    "স্থানীয় গাড়ি ও গাইড",
    "#0E7490",
    1
   ],
   [
    "salary",
    "বেতন",
    "#2A1446"
   ],
   [
    "rent",
    "অফিস ভাড়া",
    "#1D4ED8"
   ],
   [
    "marketing",
    "বিজ্ঞাপন",
    "#DB2777"
   ],
   [
    "software",
    "Booking software",
    "#7C3AED"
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
    "৮ জন travel consultant"
   ],
   [
    "rent",
    80000,
    5,
    "অফিস ভাড়া — বনানী"
   ],
   [
    "marketing",
    90000,
    12,
    "Facebook ও Instagram"
   ],
   [
    "software",
    25000,
    8,
    "GDS ও booking software"
   ],
   [
    "other",
    30000,
    20,
    "বিল, অন্যান্য"
   ]
  ],
  "variable": [
   [
    "hotel",
    0.4,
    "হোটেল পেমেন্ট",
    7
   ],
   [
    "ticket",
    0.28,
    "এয়ারলাইন্স টিকিট",
    7
   ],
   [
    "transport",
    0.06,
    "স্থানীয় গাড়ি ও গাইড",
    15
   ]
  ],
  "oneOff": []
 },
 "sections": [
  {
   "id": "trips",
   "key": "tripnest-admin:trips",
   "prefix": "TN",
   "emoji": "✈️",
   "label": "Trip request",
   "kpiLabel": "আজকের trip request",
   "title": "name",
   "hint": "Website-এর \"Plan my trip\" — প্যাকেজ বানিয়ে quote পাঠান, টাকা পেলে \"বুক হয়েছে\"।",
   "statuses": [
    [
     "new",
     "নতুন",
     "#1D4ED8"
    ],
    [
     "quote",
     "Quote পাঠানো",
     "#B45309"
    ],
    [
     "booked",
     "বুক হয়েছে",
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
     "dest",
     "গন্তব্য",
     ""
    ],
    [
     "date",
     "কবে",
     "",
     1
    ],
    [
     "pax",
     "কতজন",
     ""
    ],
    [
     "budget",
     "বাজেট",
     "",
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
     "dest",
     "গন্তব্য"
    ],
    [
     "date",
     "কবে"
    ],
    [
     "pax",
     "কতজন"
    ],
    [
     "budget",
     "বাজেট"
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
     "name": "মাহমুদুল হাসান",
     "phone": "01700009901",
     "dest": "Cox's Bazar",
     "destArr": [
      [
       "Cox's Bazar",
       1
      ]
     ],
     "date": "২০ ডিসেম্বর",
     "pax": "2",
     "budget": "Under ৳20,000",
     "msg": "হানিমুন প্যাকেজ চাই"
    },
    {
     "ago": 35,
     "status": "new",
     "name": "সাদিয়া ইসলাম",
     "phone": "01700009902",
     "dest": "Phuket",
     "destArr": [
      [
       "Phuket",
       1
      ]
     ],
     "date": "২৫ ডিসেম্বর",
     "pax": "4",
     "budget": "Above ৳1,20,000",
     "msg": "পরিবার নিয়ে, হোটেল সমুদ্রের পাশে"
    },
    {
     "ago": 95,
     "status": "lost",
     "name": "আরিফ হোসেন",
     "phone": "01700009903",
     "dest": "Istanbul",
     "destArr": [
      [
       "Istanbul",
       1
      ]
     ],
     "date": "জানুয়ারির শুরু",
     "pax": "1",
     "budget": "৳60,000 – ৳1,20,000",
     "msg": "Visa সহ পুরো প্যাকেজ"
    },
    {
     "ago": 210,
     "status": "booked",
     "name": "মাহমুদুল হাসান",
     "phone": "01700009901",
     "dest": "Sajek Valley",
     "destArr": [
      [
       "Sajek Valley",
       1
      ]
     ],
     "date": "১৬ ডিসেম্বর",
     "pax": "5+",
     "budget": "৳20,000 – ৳60,000",
     "msg": "অফিস ট্যুর"
    },
    {
     "ago": 480,
     "status": "quote",
     "name": "শাকিল খান",
     "phone": "01700009905",
     "dest": "Maldives",
     "destArr": [
      [
       "Maldives",
       1
      ]
     ],
     "date": "ফেব্রুয়ারি",
     "pax": "3",
     "budget": "Under ৳20,000",
     "msg": "হানিমুন প্যাকেজ চাই"
    },
    {
     "ago": 900,
     "status": "new",
     "name": "সাদিয়া ইসলাম",
     "phone": "01700009902",
     "dest": "Bali",
     "destArr": [
      [
       "Bali",
       1
      ]
     ],
     "date": "মার্চ",
     "pax": "2",
     "budget": "Above ৳1,20,000",
     "msg": "পরিবার নিয়ে, হোটেল সমুদ্রের পাশে"
    },
    {
     "ago": 1500,
     "status": "lost",
     "name": "রাকিব হাসান",
     "phone": "01700009907",
     "dest": "Cox's Bazar",
     "destArr": [
      [
       "Cox's Bazar",
       1
      ]
     ],
     "date": "২২ ডিসেম্বর",
     "pax": "4",
     "budget": "৳60,000 – ৳1,20,000",
     "msg": "Visa সহ পুরো প্যাকেজ"
    },
    {
     "ago": 2600,
     "status": "booked",
     "name": "মৌমিতা দাস",
     "phone": "01700009908",
     "dest": "Phuket",
     "destArr": [
      [
       "Phuket",
       1
      ]
     ],
     "date": "২০ ডিসেম্বর",
     "pax": "1",
     "budget": "৳20,000 – ৳60,000",
     "msg": "অফিস ট্যুর"
    }
   ]
  },
  {
   "id": "subs",
   "key": "tripnest-admin:subs",
   "prefix": "NL",
   "emoji": "✉️",
   "label": "Newsletter subscriber",
   "kpiLabel": "আজকের subscriber",
   "title": "email",
   "hint": "Footer-এর newsletter — অফার আর last-minute deal পাঠাতে।",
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
    ]
   ],
   "seed": [
    {
     "ago": 70,
     "status": "new",
     "name": "",
     "phone": "",
     "email": "traveller1@demo.com"
    },
    {
     "ago": 1200,
     "status": "added",
     "name": "",
     "phone": "",
     "email": "traveller2@demo.com"
    },
    {
     "ago": 4000,
     "status": "added",
     "name": "",
     "phone": "",
     "email": "traveller3@demo.com"
    }
   ]
  }
 ]
};
