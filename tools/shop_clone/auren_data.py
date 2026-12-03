DATA = r'''# ---------------- data ----------------
CATS = [("women", "নারীদের ব্যাগ", "tote"), ("men", "পুরুষদের ব্যাগ", "briefcase"), ("acc", "Accessories", "folio"), ("shoes", "জুতা", "chelsea")]
CN = {c: n for c, n, _ in CATS}
COLORS = {"Cognac": "#9A5B2E", "Black": "#1B1917", "Tan": "#C08A55", "Dark Brown": "#4A2E1D", "Olive": "#5E6241", "Brown": "#6B3F24", "Navy": "#1F2A44"}
SHOE = ["৪০", "৪১", "৪২", "৪৩", "৪৪"]
PRODUCTS = [
 dict(id="briefcase", img="briefcase", cat="men", n="Classic Briefcase", p=14500, o=16500, r=4.9, rc=118, stock=9, badge="বেস্ট সেলার", colors=["Cognac", "Black"], set=["১৪ ইঞ্চি", "১৬ ইঞ্চি"], sa=1500,
      d="Meeting থেকে বিদেশ সফর — ল্যাপটপ, ফাইল আর charger আলাদা ঘরে। শক্ত গড়ন, full-grain চামড়া, খুলে ফেলা যায় এমন কাঁধের strap।",
      spec=["মাপ: ৪০ × ২৯ × ১০ সেমি", "উপাদান: full-grain গরুর চামড়া, cotton twill lining", "১৪″ বা ১৬″ ল্যাপটপ sleeve", "brass hardware, YKK zip"]),
 dict(id="luna", img="luna", cat="women", n="Luna Crossbody", p=8900, o=None, r=4.8, rc=96, stock=14, badge="নতুন", colors=["Black", "Cognac", "Tan"], set=None,
      d="Saddle আকারের ছোট crossbody — brass clasp, ফোন-কার্ড-চাবি সবই ধরে। অফিস থেকে দাওয়াত, সব জায়গায় মানায়।",
      spec=["মাপ: ২২ × ১৭ × ৭ সেমি", "উপাদান: মসৃণ full-grain চামড়া", "লম্বা করা যায় এমন strap (১০৫–১২৫ সেমি)", "ভেতরে zip পকেট"]),
 dict(id="folio", img="folio", cat="acc", n="চামড়ার Folio", p=3500, o=None, r=4.7, rc=64, stock=22, badge=None, colors=["Olive", "Black", "Brown"], set=None,
      d="A5 notebook, কলম, কার্ড আর passport — meeting আর ভ্রমণের গোছানো সঙ্গী।",
      spec=["মাপ: ২৪ × ১৮ সেমি", "A5 notebook আর কলমের loop", "৪টা কার্ড slot, passport পকেট", "উপাদান: veg-tan চামড়া"]),
 dict(id="loafer", img="loafer", cat="shoes", n="Signature Loafer", p=7800, o=8900, r=4.8, rc=152, stock=18, badge="-১২%", colors=["Brown", "Black"], set=SHOE,
      d="হাতে সেলাই করা penny loafer — নরম চামড়ার ভেতর, প্রথম দিন থেকেই আরাম।",
      spec=["সাইজ: ৪০–৪৪ (EU)", "উপাদান: full-grain চামড়া, চামড়ার lining", "চামড়া + রাবারের sole", "Blake stitch — sole বদলানো যায়"]),
 dict(id="tote", img="tote", cat="women", n="City Tote", p=9800, o=None, r=4.9, rc=131, stock=11, badge="বেস্ট সেলার", colors=["Cognac", "Black"], set=None,
      d="পুরো দিনের একটা ব্যাগ — ল্যাপটপ, পানির বোতল আর দিনের সব জিনিস। হাতে বা কাঁধে।",
      spec=["মাপ: ৪০ × ৩০ × ১৪ সেমি", "উপাদান: full-grain চামড়া", "ভেতরে zip পকেট আর ল্যাপটপ sleeve (১৪″)", "হাতে সেলাই করা হাতল"]),
 dict(id="chelsea", img="chelsea", cat="shoes", n="Chelsea Boot", p=11500, o=None, r=4.8, rc=73, stock=7, badge=None, colors=["Dark Brown", "Black"], set=SHOE,
      d="পাশে elastic, পেছনে টানার loop — শীতে আর বর্ষায় সারাদিনের boot।",
      spec=["সাইজ: ৪০–৪৪ (EU)", "উপাদান: waxed চামড়া", "Goodyear welt — বছরের পর বছর চলে", "রাবারের grip sole"]),
 dict(id="holdall", img="holdall", cat="men", n="Weekender Holdall", p=15800, o=17800, r=4.9, rc=41, stock=5, badge="-১১%", colors=["Tan", "Dark Brown"], set=None,
      d="২–৩ দিনের ভ্রমণের holdall — জুতার আলাদা ঘর, padded কাঁধের strap।",
      spec=["মাপ: ৫০ × ২৮ × ২৫ সেমি (৪০ লিটার)", "উপাদান: waxed চামড়া, canvas lining", "আলাদা জুতার ঘর", "brass-এর পা তলায়"]),
 dict(id="satchel", img="satchel", cat="women", n="Mini Satchel", p=7200, o=None, r=4.7, rc=58, stock=12, badge=None, colors=["Tan", "Black"], set=None,
      d="ছোট structured satchel — হাতে ধরুন বা কাঁধে নিন, দুই রকম strap।",
      spec=["মাপ: ২৪ × ১৮ × ৯ সেমি", "উপাদান: full-grain চামড়া", "উপরের হাতল + লম্বা strap", "চুম্বকের flap"]),
 dict(id="messenger", img="messenger", cat="men", n="Messenger ব্যাগ", p=10500, o=None, r=4.8, rc=67, stock=8, badge=None, colors=["Dark Brown", "Black"], set=None,
      d="রিকশা, বাস বা মোটরসাইকেল — কাঁধে আড়াআড়ি, হাত খালি। ১৩″ ল্যাপটপ ধরে।",
      spec=["মাপ: ৩৬ × ২৮ × ১০ সেমি", "উপাদান: waxed চামড়া", "১৩″ ল্যাপটপ sleeve", "চওড়া padded strap"]),
 dict(id="wallet", img="wallet", cat="acc", n="Bifold ওয়ালেট", p=2800, o=None, r=4.8, rc=210, stock=40, badge="উপহারের জন্য", colors=["Black", "Brown", "Tan"], set=None,
      d="পাতলা bifold — ৮টা কার্ড আর নোট, পেছনের পকেটেও উঁচু হয় না।",
      spec=["মাপ: ১১.৫ × ৯ সেমি", "৮টা কার্ড slot, ২টা নোটের ঘর", "RFID-blocking lining", "নাম খোদাই করা যায় (৳৩০০, demo)"]),
 dict(id="derby", img="derby", cat="shoes", n="Derby জুতা", p=9200, o=None, r=4.7, rc=49, stock=0, badge=None, colors=["Black"], set=SHOE,
      d="অফিস আর অনুষ্ঠানের classic derby — মসৃণ কালো চামড়া, আরামদায়ক গড়ন।",
      spec=["সাইজ: ৪০–৪৪ (EU)", "উপাদান: box-calf চামড়া", "চামড়ার sole", "Goodyear welt"]),
 dict(id="pouch", img="pouch", cat="acc", n="Travel Pouch", p=2400, o=2900, r=4.6, rc=37, stock=26, badge="-১৭%", colors=["Cognac", "Navy"], set=None,
      d="Toiletries বা charger-cable — ভ্রমণে সব ছোট জিনিস এক জায়গায়, ভেতরে পানি-প্রতিরোধী lining।",
      spec=["মাপ: ২৬ × ১৫ × ১০ সেমি", "উপাদান: full-grain চামড়া", "পানি-প্রতিরোধী lining", "পাশে বহনের loop"]),
]
PI = {p["id"]: p for p in PRODUCTS}
ORDER_POP = ["briefcase", "tote", "loafer", "wallet", "luna", "messenger", "chelsea", "satchel", "folio", "holdall", "pouch", "derby"]
ORDER_NEW = ["luna", "holdall", "pouch", "chelsea", "satchel", "folio", "messenger", "briefcase", "derby", "loafer", "wallet", "tote"]

REVIEWS = [("Briefcase-টা দুই বছর ধরে প্রতিদিন অফিসে নিচ্ছি — রং আরও সুন্দর হয়েছে, সেলাই একটুও ঢিলা হয়নি।", "ইমরান, মতিঝিল", 5),
           ("Bespoke loafer বানিয়েছি — পায়ের মাপ নিয়ে ৩ সপ্তাহে দিল, একদম মাপমতো।", "সামিয়া, বনানী", 5),
           ("Tote-এর মান চমৎকার, ডেলিভারি দ্রুত। ভেতরের পকেট আরেকটা থাকলে ভালো হতো।", "নুসরাত, চট্টগ্রাম", 4)]

FAQ = [("ডেলিভারি কত দিনে পাব?", "ঢাকার ভেতরে ১–২ দিন, ঢাকার বাইরে ২–৪ দিন। Bespoke অর্ডার ৩–৪ সপ্তাহ।"),
       ("ডেলিভারি চার্জ কত?", "ঢাকার ভেতরে ৳৮০, বাইরে ৳১৫০। ৳৫,০০০-এর বেশি কেনাকাটায় ডেলিভারি ফ্রি।"),
       ("জুতার সাইজ মিলবে কীভাবে?", "সাইজ EU ৪০–৪৪। না মিললে ৭ দিনের মধ্যে বিনা খরচে বদলে দিই (ব্যবহার না করা থাকলে)।"),
       ("Bespoke কী?", "আপনার মাপ আর পছন্দের চামড়া/রঙে বানানো ব্যাগ বা জুতা। Bespoke page-এ request দিন, আমরা কল করে মাপ নেব।"),
       ("কীভাবে payment করব?", "Cash on Delivery, bKash, Nagad বা কার্ড (demo)।"),
       ("Warranty আছে?", "সেলাই আর hardware-এ ১ বছর, জুতার sole-এ ৬ মাস (demo)।"),
       ("ফেরত দেওয়া যায়?", "ব্যবহার না করা পণ্য ৭ দিনের মধ্যে। Bespoke আর নাম খোদাই করা পণ্য ফেরত হয় না।")]
'''
