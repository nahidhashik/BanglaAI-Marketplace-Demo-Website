DATA = r'''# ---------------- data ----------------
CATS = [("tote", "Tote ও বড় ব্যাগ", "tote"), ("shoulder", "কাঁধের ব্যাগ", "shoulder"), ("cross", "Crossbody ও Mini", "cross"),
        ("evening", "পার্টি ও Clutch", "clutch"), ("work", "কাজ ও ভ্রমণ", "backpack"), ("small", "ওয়ালেট ও ছোট জিনিস", "wallet")]
CN = {c: n for c, n, _ in CATS}
COLORS = {"Cognac": "#9A5B2E", "Black": "#1B1917", "Tan": "#C08A55", "Taupe": "#8E7F70", "Ivory": "#EFE6D6", "Dark Brown": "#4A2E1D", "Burgundy": "#6E1F2B", "Cream": "#E9DFCD", "Olive": "#5E6241"}
PRODUCTS = [
 dict(id="tote", img="tote", cat="tote", n="Everyday চামড়ার Tote", p=8950, o=10500, r=4.9, rc=142, stock=14, badge="বেস্ট সেলার", colors=["Cognac", "Black", "Taupe"], set=None,
      d="পুরো দিনের জন্য একটাই ব্যাগ — ল্যাপটপ, পানির বোতল আর দিনের সব জিনিস ধরে। শক্ত গড়ন, নরম full-grain চামড়া।",
      spec=["মাপ: ৩৮ × ২৯ × ১৪ সেমি", "উপাদান: full-grain গরুর চামড়া, cotton lining", "ভেতরে zip পকেট আর ল্যাপটপ sleeve (১৪″)", "হাতে সেলাই করা হাতল"]),
 dict(id="shoulder", img="shoulder", cat="shoulder", n="Crescent কাঁধের ব্যাগ", p=7500, o=None, r=4.8, rc=96, stock=9, badge="নতুন", colors=["Black", "Cognac"], set=None,
      d="অর্ধচন্দ্র আকারের নরম কাঁধের ব্যাগ — অফিস থেকে দাওয়াত, সব পোশাকে মানায়।",
      spec=["মাপ: ৩২ × ১৮ × ৯ সেমি", "উপাদান: নরম nappa চামড়া", "চুম্বকের বোতাম, ভেতরে ২টা পকেট", "কাঁধের strap ২৪ সেমি"]),
 dict(id="cross", img="cross", cat="cross", n="Mini Crossbody ব্যাগ", p=5900, o=6900, r=4.8, rc=118, stock=21, badge="-১৪%", colors=["Tan", "Black", "Olive"], set=None,
      d="ফোন, কার্ড আর চাবি — যা লাগে শুধু সেটুকু। হাত খালি রেখে বাইরে ঘোরার জন্য।",
      spec=["মাপ: ২১ × ১৪ × ৬ সেমি", "উপাদান: full-grain চামড়া", "লম্বা করা যায় এমন strap (১১০–১৩০ সেমি)", "পেছনে কার্ড পকেট"]),
 dict(id="bucket", img="bucket", cat="shoulder", n="Drawstring Bucket ব্যাগ", p=6800, o=None, r=4.7, rc=64, stock=7, badge=None, colors=["Taupe", "Cognac"], set=None,
      d="দড়ি টেনে বন্ধ করার bucket ব্যাগ — হালকা, গোল তলা, ভেতরে অনেক জায়গা।",
      spec=["মাপ: ২৬ × ২৪ × ১৬ সেমি", "উপাদান: নরম suede-finish চামড়া", "চামড়ার দড়ি, ছোট ভেতরের pouch", "কাঁধে বা crossbody দুইভাবে"]),
 dict(id="clutch", img="clutch", cat="evening", n="Evening Clutch", p=4500, o=5200, r=4.6, rc=38, stock=12, badge="উপহারের জন্য", colors=["Ivory", "Black"], set=None,
      d="বিয়ে আর দাওয়াতের জন্য ছোট clutch — সোনালি clasp, সাথে লুকানো chain strap।",
      spec=["মাপ: ২৪ × ১৩ × ৫ সেমি", "উপাদান: মসৃণ চামড়া, satin lining", "খুলে ফেলা যায় এমন chain strap", "উপহারের বাক্সে"]),
 dict(id="backpack", img="backpack", cat="work", n="City চামড়ার Backpack", p=9500, o=None, r=4.8, rc=57, stock=6, badge=None, colors=["Dark Brown", "Black"], set=None,
      d="অফিস আর ছোট ভ্রমণের backpack — ল্যাপটপ sleeve, পানি-প্রতিরোধী তলা আর পিঠে আরামের padding।",
      spec=["মাপ: ৪২ × ৩০ × ১৩ সেমি", "উপাদান: waxed চামড়া", "১৫″ ল্যাপটপ sleeve", "YKK zip"]),
 dict(id="laptop", img="laptop", cat="work", n="Work ল্যাপটপ ব্যাগ", p=10500, o=12000, r=4.9, rc=73, stock=8, badge="-১৩%", colors=["Black", "Cognac"], set=["১৪ ইঞ্চি", "১৬ ইঞ্চি"],
      d="Meeting-এ পরিচ্ছন্ন দেখাতে slim briefcase — ল্যাপটপ, ফাইল আর charger আলাদা ঘরে।",
      spec=["মাপ: ১৪″ বা ১৬″ ল্যাপটপ", "উপাদান: full-grain চামড়া, padded ভেতর", "খুলে ফেলা যায় এমন কাঁধের strap", "trolley-তে বসানোর strap"]),
 dict(id="wallet", img="wallet", cat="small", n="Long Zip ওয়ালেট", p=2950, o=None, r=4.7, rc=88, stock=30, badge=None, colors=["Burgundy", "Black", "Tan"], set=None,
      d="১২টা কার্ড, টাকা আর ফোন — সব এক zip ওয়ালেটে।",
      spec=["মাপ: ১৯ × ১০ সেমি", "১২টা কার্ড slot, coin পকেট", "উপাদান: full-grain চামড়া", "RFID-blocking lining"]),
 dict(id="card", img="card", cat="small", n="Slim কার্ড হোল্ডার", p=1250, o=None, r=4.8, rc=154, stock=45, badge="উপহারের জন্য", colors=["Tan", "Black", "Burgundy"], set=None,
      d="পকেটে রাখার পাতলা কার্ড হোল্ডার — ৬টা কার্ড আর ভাঁজ করা নোট।",
      spec=["মাপ: ১০.৫ × ৭.৫ সেমি", "৪টা slot + মাঝের পকেট", "উপাদান: veg-tan চামড়া", "নাম খোদাই করা যায় (৳৩০০, demo)"]),
 dict(id="belt", img="belt", cat="small", n="Classic চামড়ার বেল্ট", p=2200, o=None, r=4.6, rc=47, stock=26, badge=None, colors=["Dark Brown", "Black"], set=["৩২", "৩৪", "৩৬", "৩৮"],
      d="এক টুকরো চামড়ার মোটা বেল্ট — brass buckle, বছরের পর বছর চলে।",
      spec=["চওড়া: ৩.৫ সেমি", "উপাদান: full-grain চামড়া, brass buckle", "কোমরের মাপ ৩২–৩৮", "পাশ হাতে রং করা"]),
 dict(id="duffel", img="duffel", cat="work", n="Weekender Duffel", p=12500, o=14500, r=4.9, rc=31, stock=4, badge="-১৪%", colors=["Cognac"], set=None,
      d="২–৩ দিনের ভ্রমণের duffel — জুতার আলাদা ঘর আর কাঁধের padded strap।",
      spec=["মাপ: ৫০ × ২৮ × ২৫ সেমি (৪০ লিটার)", "উপাদান: waxed চামড়া, canvas lining", "আলাদা জুতার ঘর", "brass-এর পা তলায়"]),
 dict(id="hobo", img="hobo", cat="shoulder", n="Soft Hobo ব্যাগ", p=7200, o=None, r=4.7, rc=42, stock=0, badge=None, colors=["Cream"], set=None,
      d="নরম ঝুলে থাকা hobo ব্যাগ — হালকা, আরামদায়ক, সারাদিন কাঁধে রাখা যায়।",
      spec=["মাপ: ৩৬ × ৩০ × ১২ সেমি", "উপাদান: নরম nappa চামড়া", "ভেতরে zip পকেট", "চওড়া কাঁধের strap"]),
]
PI = {p["id"]: p for p in PRODUCTS}
ORDER_POP = ["tote", "cross", "card", "laptop", "shoulder", "wallet", "backpack", "bucket", "clutch", "duffel", "belt", "hobo"]
ORDER_NEW = ["shoulder", "bucket", "duffel", "clutch", "laptop", "backpack", "belt", "cross", "hobo", "card", "wallet", "tote"]

REVIEWS = [("চামড়ার গন্ধ আর সেলাই দেখেই বোঝা যায় যত্ন করে বানানো। এক বছর ধরে প্রতিদিন tote-টা ব্যবহার করছি।", "সাবরিনা, ধানমন্ডি", 5),
           ("বাবার জন্মদিনে ওয়ালেট আর বেল্ট দিয়েছি — বাক্স আর কার্ড দেখে বাবা খুব খুশি।", "তানভীর, রাজশাহী", 5),
           ("রং ছবির মতোই, ডেলিভারি দ্রুত। strap-টা আরেকটু লম্বা হলে ভালো হতো।", "নাদিয়া, উত্তরা", 4)]

FAQ = [("ডেলিভারি কত দিনে পাব?", "ঢাকার ভেতরে ১–২ দিন, ঢাকার বাইরে ২–৪ দিন। অর্ডার নিশ্চিত হলে SMS-এ tracking নম্বর পাঠাই।"),
       ("ডেলিভারি চার্জ কত?", "ঢাকার ভেতরে ৳৮০, বাইরে ৳১৫০। ৳৫,০০০-এর বেশি কেনাকাটায় ডেলিভারি ফ্রি।"),
       ("আসল চামড়া তো?", "হ্যাঁ — full-grain গরুর চামড়া, দেশের ট্যানারি থেকে (demo)। প্রতিটা ব্যাগের সাথে চামড়ার কার্ড দিই।"),
       ("কীভাবে payment করব?", "Cash on Delivery, bKash বা Nagad — যেটা সুবিধা।"),
       ("নাম খোদাই (monogram) করা যায়?", "যায় — ওয়ালেট, কার্ড হোল্ডার আর বেল্টে ৳৩০০-তে (demo)। checkout-এর নির্দেশনায় লিখুন।"),
       ("Warranty আছে?", "সেলাই আর hardware-এ ১ বছরের warranty (demo)। সমস্যা হলে বিনা খরচে মেরামত করে দিই।"),
       ("ফেরত দেওয়া যায়?", "ব্যবহার না করা পণ্য ৭ দিনের মধ্যে ফেরত দেওয়া যায়। বিস্তারিত Shipping ও Return page-এ।")]
'''
