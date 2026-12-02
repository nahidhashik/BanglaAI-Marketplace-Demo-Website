exec(open('tools/admin_setup/gen.py', encoding='utf-8').read())
CASH=["cash","ক্যাশ"]; 
# ---------- আরোগ্য ক্লিনিক ----------
DEP=[("মেডিসিন","ডা. ফারহানা ইসলাম",800),("শিশু রোগ","ডা. সাকিব হাসান",700),("গাইনী ও প্রসূতি","ডা. নাসরিন আক্তার",1000),("হৃদরোগ","ডা. মাহবুব আলম",1000),("অর্থোপেডিক","ডা. রেজাউল করিম",800),("ডেন্টাল","ডা. তাসলিমা খান",700)]
SL=["সকাল ১০:০০","সকাল ১১:৩০","বিকাল ৪:০০","সন্ধ্যা ৬:৩০","রাত ৮:০০"]
def ar(i,r):
    d=DEP[(i*5)%len(DEP)]; return {"dept":d[0],"deptArr":[[d[0],1]],"doc":d[1],"date":["আজ","আজ","আগামীকাল","গতকাল","৩০ নভেম্বর","২৮ নভেম্বর","২৫ নভেম্বর"][i%7],"slot":SL[i%5],"type":"ভিডিও কনসালটেশন" if i%4==2 else "ক্লিনিকে এসে","fee":d[2]}
ST=[ST_NEW,["confirmed","কনফার্ম","#B45309"],["arrived","এসেছেন","#7C3AED"],["done","দেখা হয়েছে","#15803D"],ST_CAN]
write("arogya-clinic","আরোগ্য admin panel — website-এর সিরিয়াল/অ্যাপয়েন্টমেন্ট এখানে আসে","আরোগ্য","arogya",["#0F1F5C","#FF6A55"],
 [section("appts","সিরিয়াল / অ্যাপয়েন্টমেন্ট","🩺","AP","arogya-admin:appts","আজকের সিরিয়াল","Website থেকে নেওয়া সিরিয়াল — রোগী এলে \"এসেছেন\", ডাক্তার দেখালে \"দেখা হয়েছে\" করুন।",ST,
   [["id","সিরিয়াল নং",""],["name","রোগী",""],["dept","বিভাগ","",1],["doc","ডাক্তার",""],["date","তারিখ",""],["slot","সময়","",1]],
   [["name","রোগী"],["phone","ফোন"],["dept","বিভাগ"],["doc","ডাক্তার"],["date","তারিখ"],["slot","সময়"],["type","ধরন"],["fee","ফি","money"]],
   seeds(8,R,ar,[s[0] for s in ST],11), amount="fee", amountLabel="আজকের ফি", cancel="cancel")],
 fin("retail",2600000,900,"রোগী ফি, টেস্ট ও প্যাকেজ","ওষুধ, রিএজেন্ট ও ডাক্তারের ভাগ","রোগী","কাউন্টার + website","রিসেপশনের ক্যাশ, bKash, কার্ড — ডাক্তারের ফি, টেস্ট আর হেলথ প্যাকেজের সব টাকা এক জায়গায়।","বেতন, ভাড়া, রিএজেন্ট, ডাক্তারের ভাগ — প্রতিটা খরচ লিখুন, লাভ-ক্ষতি নিজে হিসাব হবে।",
  [["cash","ক্যাশ",0.5],["bkash","bKash",0.25],["card","কার্ড",0.2],["nagad","Nagad",0.05],["bank","ব্যাংক / ইনস্যুরেন্স",0]],
  [["doctor","ডাক্তারদের ভাগ (ফি-র অংশ)","#B45309",1],["reagent","ল্যাব রিএজেন্ট ও consumable","#CA8A04",1],["medicine","ওষুধ ও সরঞ্জাম","#0E7490",1],["salary","নার্স ও স্টাফ বেতন","#0F1F5C"],["rent","ভাড়া","#1D4ED8"],["utility","বিদ্যুৎ, পানি, জেনারেটর","#0891B2"],["marketing","মার্কেটিং","#DB2777"],["maint","যন্ত্রপাতি মেরামত","#4B5563"],["other","অন্যান্য","#9CA3AF"]],
  [["salary",650000,28,"২৪ জন নার্স ও স্টাফের বেতন"],["rent",250000,5,"ক্লিনিক ভাড়া — ধানমন্ডি"],["utility",90000,10,"বিদ্যুৎ + জেনারেটর ডিজেল + পানি"],["marketing",40000,12,"Facebook বিজ্ঞাপন, লিফলেট"],["other",20000,20,"ইন্টারনেট, software, অন্যান্য"]],
  [["doctor",0.25,"ডাক্তারদের সাপ্তাহিক ভাগ",7],["reagent",0.12,"ল্যাব রিএজেন্ট সাপ্লায়ার",10],["medicine",0.1,"ওষুধ ও consumable",15]],
  [1.08,1.02,0.82,0.95,1.0,1.05,1.12,1.1,1.0,0.98,1.02,1.08],oneOff=[[6,"maint",180000,"নতুন ECG মেশিন"],[17,"maint",95000,"আল্ট্রাসাউন্ড সার্ভিসিং"]],
  source={"section":"appts","amount":"fee","paid":["done"],"due":["arrived"],"method":"cash"},refund=0.03,why=["সিরিয়াল বাতিল","ডাক্তার ছুটিতে"]),
 chart={"section":"appts","field":"deptArr","title":"কোন বিভাগে রোগী বেশি"})

# ---------- লাবণ্য ----------
SV=[("হেয়ার কাট ও স্টাইল",800),("ফেসিয়াল (গোল্ড)",2500),("পার্টি মেকআপ",4500),("মেহেদি",1500),("হেয়ার স্পা",1800),("ব্রাইডাল প্যাকেজ",18000)]
def lb(i,r):
    a=SV[(i*4)%6]; b=SV[(i*5+1)%6]; items=[a] if i%3 else [a,b]
    return {"svc":", ".join(x[0] for x in items),"svcArr":[[x[0],1] for x in items],"date":["আজ","আগামীকাল","আজ","গতকাল","২৯ নভেম্বর","২৭ নভেম্বর","২৪ নভেম্বর"][i%7],"slot":["সকাল ১১টা","দুপুর ২টা","বিকাল ৪টা","সন্ধ্যা ৬টা"][i%4],"where":"হোম সার্ভিস" if i%4==1 else "পার্লারে এসে","total":sum(x[1] for x in items)}
ST=[ST_NEW,["confirmed","কনফার্ম","#B45309"],["done","সার্ভিস হয়েছে","#15803D"],ST_CAN]
write("labonno-beauty","লাবণ্য admin panel — website-এর অ্যাপয়েন্টমেন্ট এখানে আসে","লাবণ্য","labonno",["#2E0F27","#D4567F"],
 [section("appts","অ্যাপয়েন্টমেন্ট","💄","LB","labonno-admin:appts","আজকের অ্যাপয়েন্টমেন্ট","Website-এ বুক করা সার্ভিস — কল করে কনফার্ম করুন, সার্ভিস শেষে \"সার্ভিস হয়েছে\" করলে আয়ে যোগ হবে।",ST,
   [["id","নং",""],["name","গ্রাহক",""],["svc","সার্ভিস",""],["date","তারিখ",""],["slot","সময়","",1],["total","আনুমানিক","money"]],
   [["name","গ্রাহক"],["phone","ফোন"],["svc","সার্ভিস"],["date","তারিখ"],["slot","সময়"],["where","কোথায়"],["total","আনুমানিক মোট","money"]],
   seeds(8,R,lb,[s[0] for s in ST],21), amount="total", amountLabel="আজকের আনুমানিক আয়", cancel="cancel")],
 fin("retail",900000,1800,"সার্ভিস বিক্রি","প্রোডাক্ট ও বিউটিশিয়ানের কমিশন","সার্ভিস","পার্লার + হোম সার্ভিস","কাউন্টারের ক্যাশ, bKash আর কার্ড — প্রতিদিনের সব সার্ভিসের টাকা।","প্রোডাক্ট, বেতন, ভাড়া, বিল — সব খরচ লিখুন।",
  [["cash","ক্যাশ",0.45],["bkash","bKash",0.35],["card","কার্ড",0.15],["nagad","Nagad",0.05]],
  [["product","স্কিন/হেয়ার প্রোডাক্ট","#B45309",1],["commission","বিউটিশিয়ানের কমিশন","#CA8A04",1],["salary","স্টাফ বেতন","#2E0F27"],["rent","ভাড়া","#1D4ED8"],["utility","বিদ্যুৎ, পানি, AC","#0E7490"],["marketing","মার্কেটিং","#DB2777"],["other","অন্যান্য","#9CA3AF"]],
  [["salary",280000,28,"১০ জন বিউটিশিয়ান ও স্টাফ"],["rent",120000,5,"পার্লার ভাড়া — বনানী"],["utility",35000,10,"বিদ্যুৎ + AC + পানি"],["marketing",30000,12,"Instagram ও Facebook বিজ্ঞাপন"],["other",10000,20,"অন্যান্য"]],
  [["product",0.18,"প্রোডাক্ট সাপ্লায়ার",10],["commission",0.12,"বিউটিশিয়ানের সাপ্তাহিক কমিশন",7]],
  [1.25,1.15,0.7,0.85,0.95,1.0,0.9,0.92,0.95,1.05,1.15,1.3],oneOff=[[9,"other",85000,"নতুন হেয়ার ওয়াশ চেয়ার"]],
  source={"section":"appts","amount":"total","paid":["done"],"due":[],"method":"cash"},refund=0.02,why=["অ্যাপয়েন্টমেন্ট বাতিল"]),
 chart={"section":"appts","field":"svcArr","title":"কোন সার্ভিস বেশি চলে"})

# ---------- BrightNest ----------
BS=["Home Cleaning","Office Cleaning","Deep Cleaning","Kitchen Cleaning","Bathroom Cleaning","Move-in / Move-out"]
def bn_(i,r): s=BS[(i*5)%6]; return {"svc":s,"svcArr":[[s,1]],"date":["আজ","আগামীকাল","৫ ডিসেম্বর","গতকাল","২৯ নভেম্বর","২৬ নভেম্বর","২২ নভেম্বর"][i%7],"addr":["গুলশান-২","ধানমন্ডি ২৭","উত্তরা সেক্টর ৪","মিরপুর DOHS","বনানী","বসুন্ধরা R/A","মোহাম্মদপুর"][i%7]}
def bq(i,r): s=BS[(i*2+1)%6]; return {"svc":s,"svcArr":[[s,1]],"size":["1–2 bedrooms","3 bedrooms","4+ bedrooms","Office"][i%4],"msg":["সপ্তাহে একবার লাগবে","ঈদের আগে deep clean","নতুন ফ্ল্যাটে উঠছি","অফিস ৩,০০০ sq ft"][i%4]}
ST=[ST_NEW,["confirmed","কনফার্ম","#B45309"],["done","কাজ শেষ","#15803D"],ST_CAN]; SQ=[ST_NEW,["sent","দাম পাঠানো","#B45309"],["won","বুকিং হয়েছে","#15803D"],["lost","বাদ","#6B7280"]]
write("brightnest-cleaning","BrightNest admin panel — website-এর cleaning booking আর free quote এখানে আসে","BrightNest","brightnest",["#4F46E5","#FFDD3C"],
 [section("bookings","Cleaning বুকিং","🧽","BN","brightnest-admin:bookings","আজকের বুকিং","Website-এর \"Book a Cleaning\" — কল করে সময় কনফার্ম করুন, টিম পাঠিয়ে কাজ শেষ হলে \"কাজ শেষ\" করুন।",ST,
   [["id","নং",""],["name","গ্রাহক",""],["svc","সার্ভিস",""],["date","তারিখ",""],["addr","এলাকা","",1],["t","সময়","time",1]],
   [["name","গ্রাহক"],["phone","ফোন"],["svc","সার্ভিস"],["date","তারিখ"],["addr","ঠিকানা"]],seeds(8,R,bn_,[s[0] for s in ST],31)),
  section("quotes","Free quote","💬","QT","brightnest-admin:quotes","আজকের quote request","Hero-র \"Get My Free Quote\" form — বাড়ির মাপ দেখে দাম জানিয়ে দিন।",SQ,
   [["id","নং",""],["name","নাম",""],["svc","সার্ভিস",""],["size","মাপ",""],["t","সময়","time",1]],
   [["name","নাম"],["phone","ফোন"],["svc","সার্ভিস"],["size","মাপ"],["msg","বার্তা"]],seeds(5,R,bq,[s[0] for s in SQ],37,False))],
 fin("retail",1200000,4500,"Cleaning সার্ভিস","কর্মীদের মজুরি ও সাপ্লাই","কাজ","Cleaning টিম","গ্রাহকের ক্যাশ, bKash আর অফিস client-দের ব্যাংক ট্রান্সফার।","মজুরি, সাপ্লাই, যাতায়াত, ভাড়া — সব খরচ।",
  [["cash","ক্যাশ",0.3],["bkash","bKash",0.45],["bank","ব্যাংক ট্রান্সফার",0.25],["nagad","Nagad",0]],
  [["wage","Cleaner-দের মজুরি (প্রতি কাজে)","#B45309",1],["supply","কেমিক্যাল ও সাপ্লাই","#CA8A04",1],["transport","যাতায়াত / ভ্যান","#7C3AED"],["salary","অফিস স্টাফ বেতন","#4F46E5"],["rent","অফিস ও গুদাম ভাড়া","#1D4ED8"],["utility","বিল","#0E7490"],["marketing","মার্কেটিং","#DB2777"],["other","অন্যান্য","#9CA3AF"]],
  [["salary",260000,28,"সুপারভাইজার ও অফিস স্টাফ"],["rent",60000,5,"অফিস + গুদাম ভাড়া"],["utility",20000,10,"বিদ্যুৎ, ইন্টারনেট"],["marketing",50000,12,"Google ও Facebook বিজ্ঞাপন"],["other",15000,20,"অন্যান্য"]],
  [["wage",0.35,"Cleaner-দের সাপ্তাহিক মজুরি",7],["supply",0.08,"কেমিক্যাল সাপ্লায়ার",15],["transport",0.05,"ভ্যান ও যাতায়াত",7]],
  [1.0,0.95,1.2,1.15,0.95,1.25,0.9,0.92,0.95,1.0,1.05,1.12],oneOff=[[11,"other",120000,"নতুন floor scrubber মেশিন"]],refund=0.03),
 chart={"section":"bookings","field":"svcArr","title":"কোন সার্ভিসের চাহিদা বেশি"})

# ---------- Claude Masterclass ----------
JB=["শিক্ষার্থী","চাকরিজীবী","ব্যবসায়ী","Freelancer","শিক্ষক"]; SR=["Facebook","YouTube","বন্ধুর কাছে","WhatsApp group","Google"]
def cm(i,r): s=SR[(i*3)%5]; return {"email":f"student{i+1}@demo.com","job":JB[i%5],"src":s,"srcArr":[[s,1]],"fee":199}
ST=[ST_NEW,["paid","পেমেন্ট হয়েছে","#B45309"],["joined","ক্লাসে যোগ দিয়েছেন","#15803D"],ST_CAN]
write("claude-masterclass","BanglaAI Claude Masterclass admin panel — website-এর Enroll form এখানে আসে","BanglaAI Masterclass","masterclass",["#0A1228","#F97316"],
 [section("enroll","Enroll","🎓","EN","masterclass-admin:enroll","আজকের Enroll","Website-এর Enroll form — bKash/Nagad-এ ফি পেলে \"পেমেন্ট হয়েছে\", class-এর link পাঠিয়ে \"ক্লাসে যোগ দিয়েছেন\" করুন।",ST,
   [["id","নং",""],["name","শিক্ষার্থী",""],["job","পেশা","",1],["src","কোথা থেকে","",1],["fee","ফি","money"],["t","সময়","time",1]],
   [["name","নাম"],["phone","ফোন"],["email","ইমেইল"],["job","পেশা"],["src","কোথা থেকে শুনেছেন"],["msg","বার্তা"],["fee","ফি","money"]],
   seeds(8,R,cm,[s[0] for s in ST],41), amount="fee", amountLabel="আজকের ফি", cancel="cancel")],
 fin("retail",450000,199,"কোর্স ফি","Payment gateway চার্জ","Enroll","Online Enroll","bKash, Nagad আর কার্ডে আসা কোর্স ফি।","Instructor, বিজ্ঞাপন, software — সব খরচ।",
  [["bkash","bKash",0.6],["nagad","Nagad",0.3],["card","কার্ড",0.1]],
  [["gateway","Payment gateway চার্জ","#B45309",1],["ads","Facebook/YouTube বিজ্ঞাপন","#DB2777"],["salary","Instructor ও support টিম","#0A1228"],["software","Zoom, LMS, AI subscription","#7C3AED"],["rent","অফিস ভাড়া","#1D4ED8"],["other","অন্যান্য","#9CA3AF"]],
  [["salary",120000,28,"Instructor + ২ জন support"],["software",25000,8,"Zoom Pro, LMS, Claude Pro"],["rent",30000,5,"ছোট অফিস ভাড়া"],["other",10000,20,"ইন্টারনেট, অন্যান্য"]],
  [["ads",0.25,"Facebook / YouTube বিজ্ঞাপন",7],["gateway",0.015,"Payment gateway চার্জ",30]],
  [1.15,1.05,0.75,0.8,0.95,1.0,1.1,1.05,0.95,1.0,1.05,1.1],growth=0.03,refund=0.02,why=["ভুল করে দুইবার পেমেন্ট"],
  source={"section":"enroll","amount":"fee","paid":["paid","joined"],"due":["new"],"method":"bkash"}),
 chart={"section":"enroll","field":"srcArr","title":"শিক্ষার্থীরা কোথা থেকে আসছেন"})

# ---------- FixFlow ----------
FS=["General Repair","Installation","Leak Detection","Drain Cleaning","Water Heater","Emergency"]
def ff(i,r): s=FS[(i*5)%6]; return {"svc":s,"svcArr":[[s,1]],"date":["আজ","আগামীকাল","আজ","গতকাল","২৯ নভেম্বর","২৬ নভেম্বর","২৩ নভেম্বর"][i%7],"addr":["মিরপুর ১০","ধানমন্ডি ৯/এ","উত্তরা সেক্টর ১১","গুলশান-১","মগবাজার","বাড্ডা","লালমাটিয়া"][i%7],"msg":["রান্নাঘরের পাইপ লিক","বাথরুমের ড্রেন আটকে আছে","গিজার কাজ করছে না","নতুন বেসিন বসাতে হবে"][i%4]}
ST=[ST_NEW,["scheduled","Visit ঠিক হয়েছে","#B45309"],["done","কাজ শেষ","#15803D"],ST_CAN]
write("fixflow-plumbing","FixFlow admin panel — website-এর service request এখানে আসে","FixFlow","fixflow",["#06302F","#FFC233"],
 [section("requests","Service request","🔧","FX","fixflow-admin:requests","আজকের request","Website-এর \"Book a Service\" — কল করে visit-এর সময় ঠিক করুন, কাজ শেষে \"কাজ শেষ\" করুন।",ST,
   [["id","নং",""],["name","গ্রাহক",""],["svc","সার্ভিস",""],["date","তারিখ",""],["addr","এলাকা","",1],["t","সময়","time",1]],
   [["name","গ্রাহক"],["phone","ফোন"],["svc","সার্ভিস"],["date","তারিখ"],["addr","ঠিকানা"],["msg","সমস্যা"]],seeds(8,R,ff,[s[0] for s in ST],51))],
 fin("retail",1400000,3500,"Plumbing সার্ভিস","পার্টস ও টেকনিশিয়ান কমিশন","কাজ","টেকনিশিয়ান টিম","গ্রাহকের ক্যাশ, bKash আর কোম্পানির ব্যাংক বিল।","পার্টস, বেতন, জ্বালানি, ভাড়া — সব খরচ।",
  [["cash","ক্যাশ",0.4],["bkash","bKash",0.35],["bank","ব্যাংক ট্রান্সফার",0.25]],
  [["parts","পাইপ, ফিটিংস ও পার্টস","#B45309",1],["commission","টেকনিশিয়ান কমিশন","#CA8A04",1],["fuel","গাড়ি ও জ্বালানি","#7C3AED"],["salary","বেতন","#06302F"],["rent","অফিস ও গুদাম","#1D4ED8"],["utility","বিল","#0E7490"],["marketing","মার্কেটিং","#DB2777"],["other","অন্যান্য","#9CA3AF"]],
  [["salary",320000,28,"১২ জন টেকনিশিয়ান ও স্টাফ"],["rent",70000,5,"অফিস + পার্টস গুদাম"],["utility",20000,10,"বিদ্যুৎ, ফোন বিল"],["marketing",45000,12,"Google বিজ্ঞাপন"],["other",15000,20,"অন্যান্য"]],
  [["parts",0.3,"পার্টস সাপ্লায়ার",7],["commission",0.15,"টেকনিশিয়ানের সাপ্তাহিক কমিশন",7],["fuel",0.06,"পিকআপ ভ্যানের জ্বালানি",7]],
  [1.05,0.95,1.0,1.1,1.15,1.2,1.0,0.95,0.92,0.95,1.0,1.05],oneOff=[[8,"fuel",160000,"ভ্যানের ইঞ্জিন মেরামত"]],refund=0.02),
 chart={"section":"requests","field":"svcArr","title":"কোন কাজ বেশি আসে"})

# ---------- Haventa ----------
HT=["Buy a home","Sell property","Rent / manage"]; HP=["Lakeview Residence, Gulshan","Green Court, Bashundhara","Haventa Heights, Uttara","Palm Grove, Dhanmondi"]
def hv(i,r): t=HT[i%3]; return {"type":t,"typeArr":[[t,1]],"project":HP[i%4],"date":["৬ ডিসেম্বর","৭ ডিসেম্বর","আজ","গতকাল","২৯ নভেম্বর","২৫ নভেম্বর","২০ নভেম্বর"][i%7],"msg":["৩ বেডরুম, ১,৬০০ sq ft খুঁজছি","কিস্তির সুবিধা আছে?","নিজের ফ্ল্যাট বিক্রি করতে চাই","ভাড়া manage করে দেবেন?"][i%4]}
ST=[ST_NEW,["confirmed","Visit কনফার্ম","#B45309"],["visited","ভিজিট হয়েছে","#7C3AED"],["deal","বুকিং দিয়েছেন","#15803D"],["lost","বাদ","#6B7280"]]
def em(i,r): return {"email":f"buyer{i+1}@demo.com","from":["Hero form","Newsletter"][i%2]}
write("haventa-real-estate","Haventa admin panel — website-এর site visit request আর ইমেইল subscriber এখানে আসে","Haventa","haventa",["#1F4D3A","#E0784E"],
 [section("visits","Site visit request","🏠","HV","haventa-admin:visits","আজকের visit request","Website-এর \"Book a site visit\" — advisor কল করে সময় ঠিক করবেন; বুকিং দিলে \"বুকিং দিয়েছেন\" করুন।",ST,
   [["id","নং",""],["name","নাম",""],["type","চাহিদা",""],["project","প্রজেক্ট","",1],["date","তারিখ",""],["t","সময়","time",1]],
   [["name","নাম"],["phone","ফোন"],["type","চাহিদা"],["project","প্রজেক্ট"],["date","পছন্দের তারিখ"],["msg","বার্তা"]],seeds(8,R,hv,[s[0] for s in ST],61)),
  section("subs","ইমেইল subscriber","✉️","NL","haventa-admin:subs","আজকের subscriber","Hero আর newsletter form-এর ইমেইল — নতুন প্রজেক্টের খবর পাঠাতে।",[ST_NEW,["added","তালিকায় যোগ","#15803D"]],
   [["id","নং",""],["email","ইমেইল",""],["from","কোথা থেকে",""],["t","সময়","time",1]],[["email","ইমেইল"],["from","কোথা থেকে"]],
   [dict(ago=a,status=s,name="",phone="",**em(i,R)) for i,(a,s) in enumerate([(50,"new"),(700,"added"),(2900,"added"),(5100,"added")])])],
 fin("invoice",5200000,0,"Commission, বুকিং ও ভাড়া ব্যবস্থাপনা","Agent-দের কমিশন ও সাইট খরচ","বিল","","Flat বিক্রির কমিশন, বুকিং মানি আর ভাড়া ব্যবস্থাপনার মাসিক ফি।","বেতন, বিজ্ঞাপন, agent কমিশন — সব খরচ।",
  [["bank","ব্যাংক ট্রান্সফার",0],["cheque","চেক",0],["bkash","bKash",0],["cash","ক্যাশ",0]],
  [["agent","Agent কমিশন","#B45309",1],["site","সাইট ভিজিট ও শো-ফ্ল্যাট","#CA8A04",1],["salary","বেতন","#1F4D3A"],["rent","অফিস ভাড়া","#1D4ED8"],["utility","বিল","#0E7490"],["marketing","বিজ্ঞাপন ও মেলা","#DB2777"],["other","অন্যান্য","#9CA3AF"]],
  [["salary",900000,28,"২২ জন advisor ও স্টাফ"],["rent",220000,5,"অফিস ভাড়া — গুলশান"],["utility",40000,10,"বিল"],["marketing",350000,12,"Facebook, Bikroy, billboard"],["other",30000,20,"অন্যান্য"]],
  [["agent",0.22,"Agent-দের মাসিক কমিশন",30],["site",0.04,"গাড়ি, শো-ফ্ল্যাট সাজানো",30]],
  [1.2,1.1,0.7,0.75,0.9,0.95,0.9,0.95,1.0,1.05,1.15,1.25],oneOff=[[12,"marketing",450000,"Real Estate মেলায় স্টল"]],projectAvg=320000,
  clients=[["Shanta Tower Owners' Assoc.","ভাড়া ব্যবস্থাপনা",120000,0],["Rupnagar Apartments","ভাড়া ব্যবস্থাপনা",80000,3],["Banani Court","ভাড়া ব্যবস্থাপনা",95000,9]],
  projects=[["Flat বিক্রির কমিশন",650000],["বুকিং মানি (developer অংশ)",900000],["জমি বিক্রির কমিশন",500000],["Commercial space লিজ",350000]],
  projectClients=["Lakeview Residence","Green Court","Haventa Heights","Palm Grove","Bay View Tower"]),
 chart={"section":"visits","field":"typeArr","title":"কী চাইছেন — কেনা, বেচা না ভাড়া"})

# ---------- মধুবন ----------
PK=[("৫০০ গ্রাম",520),("১ কেজি",950),("২ কেজি",1850)]
def md(i,r):
    p=PK[(i*2+1)%3]; q=1+(i%3==0); tot=p[1]*q+(0 if p[0]=="২ কেজি" else (60 if i%2 else 120))
    return {"pkg":p[0]+" × "+str(q),"itemsArr":[[p[0],q]],"addr":["মিরপুর, ঢাকা","আগ্রাবাদ, চট্টগ্রাম","জিন্দাবাজার, সিলেট","ধানমন্ডি, ঢাকা","রাজশাহী সদর","খুলনা সদর","উত্তরা, ঢাকা","বগুড়া সদর"][i%8],"total":tot,"pay":"ক্যাশ অন ডেলিভারি"}
ST=[ST_NEW,["confirmed","কনফার্ম","#B45309"],["shipped","কুরিয়ারে","#7C3AED"],["done","ডেলিভারি হয়েছে","#15803D"],ST_CAN]
write("modhubon-fcommerce","মধুবন admin panel — website-এর অর্ডার এখানে আসে, স্টক নিজে থেকে কমে","মধুবন","modhubon",["#163A24","#E9A21B"],
 [section("orders","অর্ডার","🍯","MD","modhubon-admin:orders","আজকের অর্ডার","Website-এর অর্ডার form — কল করে কনফার্ম, কুরিয়ারে দিলে \"কুরিয়ারে\", টাকা পেলে \"ডেলিভারি হয়েছে\"।",ST,
   [["id","অর্ডার নং",""],["name","গ্রাহক",""],["pkg","প্যাকেজ",""],["addr","ঠিকানা","",1],["total","মোট","money"],["t","সময়","time",1]],
   [["name","গ্রাহক"],["phone","ফোন"],["addr","ঠিকানা"],["pkg","প্যাকেজ"],["total","মোট (ডেলিভারিসহ)","money"],["pay","পেমেন্ট"]],
   seeds(8,R,md,[s[0] for s in ST],71), amount="total", amountLabel="আজকের বিক্রি", cancel="cancel")],
 fin("retail",1100000,1100,"মধু বিক্রি","মধু কেনা, বোতল ও কুরিয়ার","অর্ডার","Website + Facebook","COD-র টাকা কুরিয়ার থেকে, আর bKash/Nagad অগ্রিম।","মৌয়ালদের কাছ থেকে মধু, বোতল, কুরিয়ার, বিজ্ঞাপন — সব খরচ।",
  [["cod","কুরিয়ার COD",0.6],["bkash","bKash",0.3],["nagad","Nagad",0.1]],
  [["honey","মৌয়ালদের কাছ থেকে মধু","#B45309",1],["bottle","বোতল, লেবেল, প্যাকেজিং","#CA8A04",1],["courier","কুরিয়ার চার্জ","#7C3AED",1],["ads","Facebook বিজ্ঞাপন","#DB2777"],["salary","স্টাফ বেতন","#163A24"],["rent","গুদাম ভাড়া","#1D4ED8"],["other","অন্যান্য","#9CA3AF"]],
  [["salary",120000,28,"৪ জন স্টাফ (প্যাকিং + কল)"],["rent",40000,5,"গুদাম ভাড়া"],["other",18000,20,"বিদ্যুৎ, ইন্টারনেট, অন্যান্য"]],
  [["honey",0.45,"মৌয়ালদের কাছ থেকে মধু কেনা",15],["bottle",0.06,"বোতল ও লেবেল",15],["courier",0.08,"কুরিয়ার বিল",7],["ads",0.1,"Facebook বিজ্ঞাপন",7]],
  [1.25,1.1,0.85,1.0,1.05,0.95,0.85,0.88,0.92,1.0,1.1,1.25],oneOff=[[4,"other",60000,"মধু পরীক্ষার ল্যাব রিপোর্ট"]],refund=0.04,why=["কুরিয়ারে ফেরত","বোতল ভাঙা"],
  source={"section":"orders","amount":"total","paid":["done"],"due":["shipped"],"method":"cod"}),
 chart={"section":"orders","field":"itemsArr","title":"কোন প্যাকেজ বেশি চলে"},
 stock={"section":"orders","field":"itemsArr","hint":"গুদামের মধু — শুরুর স্টক + নতুন চালান − website বিক্রি (বাতিল বাদে)। কম হলে মৌয়ালদের আগে থেকে জানান।","items":[["৫০০ গ্রাম",60,25,"বোতল"],["১ কেজি",45,20,"বোতল"],["২ কেজি",14,10,"জার"]]})

# ---------- Nexora ----------
NS=["Content Marketing","Graphic Design","Digital Marketing","Web Design","IT Consulting","Brand Identity"]; NB=["Kacchi House","Urban Threads","Nirvana Spa","Shapla Electronics","Dhaka Dental Care","Ghorer Bazar","Petpal BD"]
def nx(i,r): s=NS[(i*5)%6]; return {"biz":NB[i%7],"svc":s,"svcArr":[[s,1]],"msg":["মাসে ২০টা post আর reels লাগবে","নতুন website, bKash payment সহ","Brand logo আর packaging","Google Ads চালাতে চাই"][i%4]}
ST=[ST_NEW,["call","কল হয়েছে","#B45309"],["proposal","Proposal পাঠানো","#7C3AED"],["won","Client হয়েছেন","#15803D"],["lost","বাদ","#6B7280"]]
write("nexora-agency","Nexora admin panel — website-এর consultation request এখানে আসে","Nexora","nexora",["#0E0F0C","#C6F432"],
 [section("leads","Consultation lead","🚀","NX","nexora-admin:leads","আজকের lead","Website-এর \"Request Consultation\" — strategist কল করবেন, proposal পাঠিয়ে status বদলান।",ST,
   [["id","নং",""],["name","নাম",""],["biz","ব্যবসা",""],["svc","সেবা",""],["t","সময়","time",1]],
   [["name","নাম"],["phone","ফোন"],["biz","ব্যবসা"],["svc","সেবা"],["msg","বার্তা"]],seeds(8,R,nx,[s[0] for s in ST],81))],
 fin("invoice",2400000,0,"Retainer ও প্রজেক্ট ফি","Freelancer ও প্রজেক্টের সরাসরি খরচ","বিল","","Client-দের মাসিক retainer আর প্রজেক্টের বিল — কে দিয়েছেন, কার বাকি।","বেতন, software, freelancer — সব খরচ।",
  [["bank","ব্যাংক ট্রান্সফার",0],["bkash","bKash",0],["cheque","চেক",0],["cash","ক্যাশ",0]],
  [["freelance","Freelancer ও stock asset","#B45309",1],["salary","টিমের বেতন","#0E0F0C"],["rent","অফিস ভাড়া","#1D4ED8"],["software","Adobe, Figma, tools","#7C3AED"],["marketing","নিজের মার্কেটিং","#DB2777"],["other","অন্যান্য","#9CA3AF"]],
  [["salary",950000,28,"১৬ জনের টিম"],["rent",150000,5,"অফিস ভাড়া — বনানী"],["software",60000,8,"Adobe CC, Figma, Canva, hosting"],["marketing",40000,12,"LinkedIn ও Facebook"],["other",30000,20,"অন্যান্য"]],
  [["freelance",0.1,"Freelancer ও stock asset",30]],
  [1.1,1.05,0.75,0.8,1.0,0.95,1.0,1.0,1.05,1.1,1.1,1.15],projectAvg=150000,
  clients=[["Kacchi House","Social media retainer",120000,0],["Urban Threads","Digital marketing retainer",150000,2],["Nirvana Spa","Content retainer",70000,6],["Shapla Electronics","Ads management",180000,0],["Dhaka Dental Care","SEO retainer",60000,10],["Ghorer Bazar","Content + ads",140000,4]],
  projects=[["Website design ও development",350000],["Brand identity",180000],["Product photoshoot",90000],["Launch campaign",250000]],
  projectClients=["Petpal BD","Bhai Bhai Sweets","Arshi Fashion","Medibox Pharmacy","Tech Haat","Shonali Tea"]),
 chart={"section":"leads","field":"svcArr","title":"কোন সেবার চাহিদা বেশি"})

# ---------- Reelora ----------
PL=[("Mobile",149),("Standard",299),("Premium",449)]
def rl(i,r): p=PL[(i*2)%3]; return {"plan":p[0],"planArr":[[p[0],1]],"price":p[1]}
ST=[["trial","ফ্রি ট্রায়াল","#1D4ED8"],["paid","Subscribe করেছেন","#15803D"],["cancel","বাতিল","#B91C1C"]]
write("reelora-streaming","Reelora admin panel — website-এর sign up (free trial) এখানে আসে","Reelora","reelora",["#08070D","#FF2E88"],
 [section("signups","Sign up / subscriber","🎬","RL","reelora-admin:signups","আজকের sign up","Website-এর \"Start Watching\" — ৭ দিনের ট্রায়াল শেষে টাকা দিলে \"Subscribe করেছেন\"।",ST,
   [["id","নং",""],["name","নাম",""],["plan","Plan",""],["price","মাসিক","money"],["t","সময়","time",1]],
   [["name","নাম"],["phone","ফোন"],["plan","Plan"],["price","মাসিক ফি","money"]],seeds(8,R,rl,[s[0] for s in ST],91), amount="price", amountLabel="আজকের নতুন subscription", cancel="cancel")],
 fin("retail",3500000,299,"Subscription","Content license ও streaming খরচ","subscription","App + website","bKash, Nagad, কার্ডে আসা মাসিক subscription।","Content license, server, বেতন, বিজ্ঞাপন — সব খরচ।",
  [["bkash","bKash",0.45],["nagad","Nagad",0.2],["card","কার্ড",0.3],["bank","ব্যাংক",0.05]],
  [["license","Movie/series license","#B45309",1],["cdn","Server ও CDN","#CA8A04",1],["gateway","Payment চার্জ","#0E7490",1],["salary","বেতন","#08070D"],["marketing","বিজ্ঞাপন","#DB2777"],["rent","অফিস","#1D4ED8"],["other","অন্যান্য","#9CA3AF"]],
  [["license",1400000,3,"মাসিক content license"],["salary",700000,28,"৩০ জনের টিম"],["marketing",350000,12,"Facebook, YouTube, influencer"],["rent",120000,5,"অফিস ভাড়া"],["other",40000,20,"অন্যান্য"]],
  [["cdn",0.12,"Server ও CDN বিল",30],["gateway",0.02,"Payment gateway চার্জ",30]],
  [1.0,0.98,1.1,1.15,1.05,1.0,1.05,1.02,0.98,1.0,1.02,1.08],growth=0.02,refund=0.03,why=["ভুল plan","দুইবার কাটা"],
  source={"section":"signups","amount":"price","paid":["paid"],"due":[],"method":"bkash"}),
 chart={"section":"signups","field":"planArr","title":"কোন plan বেশি নেয়"})

# ---------- Rydora ----------
CR=[("Toyota Axio",4500),("Toyota Premio",5500),("Honda Vezel",7000),("Toyota Land Cruiser Prado",12000),("Toyota Noah",8500),("Luxury Sedan",15000)]
def ry(i,r): c=CR[(i*5)%6]; return {"car":c[0],"carArr":[[c[0],1]],"from":["Dhaka — Gulshan","Dhaka — Airport","Dhaka — Dhanmondi","Chattogram","Sylhet"][i%5],"drv":"Self-drive" if i%5==3 else "With driver","date":["আজ","আগামীকাল","৬ ডিসেম্বর","গতকাল","২৮ নভেম্বর","২৪ নভেম্বর","২১ নভেম্বর"][i%7],"fare":c[1],"msg":["Airport pickup সকাল ৬টায়","কক্সবাজার ৩ দিনের ট্যুর","বিয়ের গাড়ি, ফুল দিয়ে সাজানো","অফিস ট্রিপ"][i%4]}
ST=[ST_NEW,["confirmed","কনফার্ম","#B45309"],["ontrip","যাত্রায়","#7C3AED"],["done","শেষ","#15803D"],ST_CAN]
write("rydora-car-rental","Rydora admin panel — website-এর গাড়ি বুকিং এখানে আসে","Rydora","rydora",["#111318","#E11D48"],
 [section("bookings","গাড়ি বুকিং","🚗","RY","rydora-admin:bookings","আজকের বুকিং","Website-এর বুকিং — গাড়ি আর ড্রাইভার ঠিক করে কনফার্ম করুন; ট্রিপ শেষে \"শেষ\" করলে আয়ে যোগ হবে।",ST,
   [["id","নং",""],["name","গ্রাহক",""],["car","গাড়ি",""],["from","কোথা থেকে","",1],["date","তারিখ",""],["fare","ভাড়া (দিন)","money"]],
   [["name","গ্রাহক"],["phone","ফোন"],["car","গাড়ি"],["from","পিকআপ"],["drv","ড্রাইভার"],["date","তারিখ"],["msg","বার্তা"],["fare","আনুমানিক ভাড়া (প্রতিদিন)","money"]],
   seeds(8,R,ry,[s[0] for s in ST],95), amount="fare", amountLabel="আজকের বুকিংয়ের ভাড়া", cancel="cancel")],
 fin("retail",2200000,6500,"গাড়ি ভাড়া","জ্বালানি ও ড্রাইভার ভাতা","ট্রিপ","Rental desk","গ্রাহকের ক্যাশ, bKash আর কোম্পানির ব্যাংক বিল।","জ্বালানি, ড্রাইভার, গাড়ির কিস্তি, মেরামত — সব খরচ।",
  [["cash","ক্যাশ",0.3],["bkash","bKash",0.4],["bank","ব্যাংক ট্রান্সফার",0.3]],
  [["fuel","জ্বালানি (CNG/অকটেন)","#B45309",1],["driver","ড্রাইভারের ট্রিপ ভাতা","#CA8A04",1],["maint","গাড়ি মেরামত ও সার্ভিসিং","#4B5563"],["emi","গাড়ির কিস্তি","#7C3AED"],["insurance","ইনস্যুরেন্স ও কাগজপত্র","#0E7490"],["salary","বেতন","#111318"],["rent","গ্যারেজ ও অফিস","#1D4ED8"],["marketing","মার্কেটিং","#DB2777"],["other","অন্যান্য","#9CA3AF"]],
  [["salary",420000,28,"১৮ জন ড্রাইভার ও স্টাফ"],["emi",380000,10,"৬টা গাড়ির ব্যাংক কিস্তি"],["rent",120000,5,"গ্যারেজ + অফিস ভাড়া"],["insurance",90000,15,"ইনস্যুরেন্স, ফিটনেস, ট্যাক্স টোকেন"],["marketing",50000,12,"Facebook ও Google"],["other",20000,20,"অন্যান্য"]],
  [["fuel",0.18,"জ্বালানি",7],["driver",0.12,"ড্রাইভারের ট্রিপ ভাতা",7],["maint",0.06,"গাড়ি সার্ভিসিং",15]],
  [1.2,1.1,0.8,1.15,0.95,1.15,0.9,0.92,0.95,1.0,1.1,1.25],oneOff=[[7,"maint",220000,"Microbus-এর ইঞ্জিন overhaul"],[19,"maint",140000,"নতুন টায়ার (৪ গাড়ি)"]],refund=0.03,
  source={"section":"bookings","amount":"fare","paid":["done"],"due":["ontrip"],"method":"cash"}),
 chart={"section":"bookings","field":"carArr","title":"কোন গাড়ির চাহিদা বেশি"})

# ---------- TripNest ----------
TD=["Cox's Bazar","Bali","Maldives","Sajek Valley","Istanbul","Phuket"]; BU=["Under ৳20,000","৳20,000 – ৳60,000","৳60,000 – ৳1,20,000","Above ৳1,20,000"]
def tp(i,r): d=TD[(i*5)%6]; return {"dest":d,"destArr":[[d,1]],"date":["২০ ডিসেম্বর","২৫ ডিসেম্বর","জানুয়ারির শুরু","১৬ ডিসেম্বর","ফেব্রুয়ারি","মার্চ","২২ ডিসেম্বর"][i%7],"pax":["2","4","1","5+","3"][i%5],"budget":BU[(i*3)%4],"msg":["হানিমুন প্যাকেজ চাই","পরিবার নিয়ে, হোটেল সমুদ্রের পাশে","Visa সহ পুরো প্যাকেজ","অফিস ট্যুর"][i%4]}
ST=[ST_NEW,["quote","Quote পাঠানো","#B45309"],["booked","বুক হয়েছে","#15803D"],["lost","বাদ","#6B7280"]]
write("tripnest-travel","TripNest admin panel — website-এর trip request আর newsletter subscriber এখানে আসে","TripNest","tripnest",["#2A1446","#FF6B4A"],
 [section("trips","Trip request","✈️","TN","tripnest-admin:trips","আজকের trip request","Website-এর \"Plan my trip\" — প্যাকেজ বানিয়ে quote পাঠান, টাকা পেলে \"বুক হয়েছে\"।",ST,
   [["id","নং",""],["name","নাম",""],["dest","গন্তব্য",""],["date","কবে","",1],["pax","কতজন",""],["budget","বাজেট","",1]],
   [["name","নাম"],["phone","ফোন"],["dest","গন্তব্য"],["date","কবে"],["pax","কতজন"],["budget","বাজেট"],["msg","বার্তা"]],seeds(8,R,tp,[s[0] for s in ST],99)),
  section("subs","Newsletter subscriber","✉️","NL","tripnest-admin:subs","আজকের subscriber","Footer-এর newsletter — অফার আর last-minute deal পাঠাতে।",[ST_NEW,["added","তালিকায় যোগ","#15803D"]],
   [["id","নং",""],["email","ইমেইল",""],["t","সময়","time",1]],[["email","ইমেইল"]],
   [dict(ago=a,status=s,name="",phone="",email=f"traveller{i+1}@demo.com") for i,(a,s) in enumerate([(70,"new"),(1200,"added"),(4000,"added")])])],
 fin("retail",3000000,45000,"ট্যুর প্যাকেজ বিক্রি","হোটেল, টিকিট ও গাড়ির খরচ","বুকিং","Travel desk","গ্রাহকের ব্যাংক ট্রান্সফার, bKash আর কার্ড — প্যাকেজের অগ্রিম ও বাকি টাকা।","হোটেল, এয়ার টিকিট, বেতন, বিজ্ঞাপন — সব খরচ।",
  [["bank","ব্যাংক ট্রান্সফার",0.45],["bkash","bKash",0.3],["card","কার্ড",0.25]],
  [["hotel","হোটেল ও রিসোর্ট","#B45309",1],["ticket","এয়ার/বাস টিকিট","#CA8A04",1],["transport","স্থানীয় গাড়ি ও গাইড","#0E7490",1],["salary","বেতন","#2A1446"],["rent","অফিস ভাড়া","#1D4ED8"],["marketing","বিজ্ঞাপন","#DB2777"],["software","Booking software","#7C3AED"],["other","অন্যান্য","#9CA3AF"]],
  [["salary",260000,28,"৮ জন travel consultant"],["rent",80000,5,"অফিস ভাড়া — বনানী"],["marketing",90000,12,"Facebook ও Instagram"],["software",25000,8,"GDS ও booking software"],["other",30000,20,"বিল, অন্যান্য"]],
  [["hotel",0.4,"হোটেল পেমেন্ট",7],["ticket",0.28,"এয়ারলাইন্স টিকিট",7],["transport",0.06,"স্থানীয় গাড়ি ও গাইড",15]],
  [1.3,1.15,0.7,0.85,0.9,0.95,0.85,0.9,0.95,1.05,1.2,1.4],refund=0.04,why=["ট্রিপ বাতিল","Visa হয়নি"]),
 chart={"section":"trips","field":"destArr","title":"কোন গন্তব্যের চাহিদা বেশি"})
