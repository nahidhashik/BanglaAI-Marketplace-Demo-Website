import pathlib, re
HELP = '''<script>
/* Demo admin panel (admin.html): form-এর তথ্য শুধু এই browser-এর localStorage-এ জমা হয়, কোথাও পাঠানো হয় না */
window.adminSave = (key, rec) => { try { const a = JSON.parse(localStorage.getItem(key) || "[]"); a.unshift(Object.assign({ t: Date.now(), status: "new", mine: true }, rec)); localStorage.setItem(key, JSON.stringify(a.slice(0, 200))); } catch (e) {} };
window.fv = id => { const e = document.getElementById(id); if (!e) return ""; return e.tagName === "SELECT" ? ((e.options[e.selectedIndex] || {}).text || "").trim() : (e.value || "").trim(); };
window.aid = p => p + "-" + String(Date.now()).slice(-5);
window.fdate = id => { const v = fv(id); return v ? new Date(v + "T00:00").toLocaleDateString("bn-BD", { day: "numeric", month: "long" }) : "—"; };
</script>
'''
BN_LINK = '<a href="admin.html#demo" class="adm-go" style="display:inline-block;font-weight:700;text-decoration:underline;margin:4px 0">🔐 Admin panel-এ দেখুন →</a>'
EN_LINK = '<a href="admin.html#demo" class="adm-go" style="display:inline-block;font-weight:700;text-decoration:underline;margin:4px 0">🔐 See it in the Admin panel →</a>'
NONAME = '"নাম দেওয়া হয়নি"'
def patch(demo, edits, ok_after, footer, en):
    p = pathlib.Path("demos") / demo / "index.html"; s = p.read_text(encoding="utf-8")
    if "window.adminSave" in s: print("skip (already)", demo); return
    s = s.replace("</head>", HELP + "</head>", 1)
    for old, new in edits:
        assert s.count(old) == 1, (demo, s.count(old), old[:60]); s = s.replace(old, old + new)
    for anchor in ok_after:
        assert s.count(anchor) == 1, (demo, "ok", anchor[:60]); s = s.replace(anchor, anchor + "\n    " + (EN_LINK if en else BN_LINK))
    fo, fn = footer; assert s.count(fo) == 1, (demo, "footer", fo[:60]); s = s.replace(fo, fn)
    p.write_text(s, encoding="utf-8"); print("wired", demo)
LI = lambda en: '<li><a href="admin.html">Admin panel (demo)</a></li>'

patch("arogya-clinic", [
  ('const dt = $("b-date").value ? new Date($("b-date").value + "T00:00").toLocaleDateString("bn-BD", { day:"numeric", month:"long", weekday:"long" }) : "";',
   '\n    adminSave("arogya-admin:appts", { id: aid("AP"), name: name || ' + NONAME + ', phone: fv("b-phone"), dept: pkg || fv("b-dept"), deptArr: [[pkg || fv("b-dept"), 1]], doc: docTxt, date: dt || "—", slot, type: fv("b-type"), fee: doc && !pkg ? doc.fee : 0 });')],
  ['<p>আপনার সিরিয়াল বুক হয়েছে। নির্ধারিত সময়ের ১৫ মিনিট আগে চলে আসুন।</p>'],
  ('<li><a href="#tele">টেলিমেডিসিন</a></li></ul>', '<li><a href="#tele">টেলিমেডিসিন</a></li>' + LI(0) + '</ul>'), False)

patch("labonno-beauty", [
  ('const list = [...sel.values()].map(v => v[0]).join(", ") || "পার্লারে এসে ঠিক করবেন";',
   '\n    adminSave("labonno-admin:appts", { id: aid("LB"), name: name || ' + NONAME + ', phone: fv("b-phone"), svc: list, svcArr: [...sel.values()].map(v => [v[0], 1]), date: dt || "—", slot, where: $("b-home").checked ? "হোম সার্ভিস" : "পার্লারে এসে", total });')],
  ['<p>আপনার অ্যাপয়েন্টমেন্ট রিকোয়েস্ট পেয়েছি। কিছুক্ষণের মধ্যেই কল করে কনফার্ম করা হবে।</p>'],
  ('<li><a href="#bridal">ব্রাইডাল প্যাকেজ</a></li></ul>', '<li><a href="#bridal">ব্রাইডাল প্যাকেজ</a></li>' + LI(0) + '</ul>'), False)

patch("brightnest-cleaning", [
  ('    const name = document.getElementById("b-name").value.trim();\n',
   '    adminSave("brightnest-admin:bookings", { id: aid("BN"), name: name || ' + NONAME + ', phone: fv("b-phone"), svc: fv("b-svc"), svcArr: [[fv("b-svc"), 1]], date: fdate("b-date"), addr: fv("b-addr") || "—" });\n'),
  ('    const name = document.getElementById("q-name").value.trim();\n',
   '    adminSave("brightnest-admin:quotes", { id: aid("QT"), name: name || ' + NONAME + ', phone: fv("q-phone"), svc: fv("q-svc"), svcArr: [[fv("q-svc"), 1]], size: fv("q-size"), msg: fv("q-msg") || "—" });\n')],
  ["<p>Your booking request is received. We'll call you shortly to confirm the time.</p>"],
  ('<li><a href="#services">Move-in / out</a></li></ul>', '<li><a href="#services">Move-in / out</a></li>' + LI(1) + '</ul>'), True)

patch("claude-masterclass", [
  ('submit.textContent = "পাঠানো হচ্ছে…";\n    const name = val("name").value.trim();\n',
   '    adminSave("masterclass-admin:enroll", { id: aid("EN"), name: name || ' + NONAME + ', phone: fv("f-phone"), email: fv("f-email") || "—", job: fv("f-job") || "—", src: fv("f-src") || "—", srcArr: [[fv("f-src") || "অন্যান্য", 1]], msg: fv("f-msg") || "—", fee: 199 });\n')],
  ['<h3>ধন্যবাদ<span id="d-name"></span>!</h3>'],
  ('<small><a href="https://www.banglaai.io">www.banglaai.io</a> · ', '<small><a href="https://www.banglaai.io">www.banglaai.io</a> · <a href="admin.html">Admin panel (demo)</a> · '), False)

patch("fixflow-plumbing", [
  ('    const name = document.getElementById("b-name").value.trim();\n',
   '    adminSave("fixflow-admin:requests", { id: aid("FX"), name: name || ' + NONAME + ', phone: fv("b-phone"), svc: fv("b-svc"), svcArr: [[fv("b-svc"), 1]], date: fdate("b-date"), addr: fv("b-addr") || "—", msg: fv("b-msg") || "—" });\n')],
  ['<p>Your request has been received. Our team will call you shortly to confirm the visit.</p>'],
  ('<li><a href="#services">Drain Cleaning</a></li>', '<li><a href="#services">Drain Cleaning</a></li>' + LI(1)), True)

patch("haventa-real-estate", [
  ('    const name = $("b-name").value.trim();\n',
   '    adminSave("haventa-admin:visits", { id: aid("HV"), name: name || ' + NONAME + ', phone: fv("b-phone"), type: fv("b-type"), typeArr: [[fv("b-type"), 1]], project: $("m-proj").textContent, date: fdate("b-date"), msg: fv("b-msg") || "—" });\n'),
  ('$("h-go").addEventListener("click", () => {', ' if (fv("h-mail")) adminSave("haventa-admin:subs", { id: aid("NL"), email: fv("h-mail"), from: "Hero form" });'),
  ('$("n-go").addEventListener("click", () => {', ' if (fv("n-mail")) adminSave("haventa-admin:subs", { id: aid("NL"), email: fv("n-mail"), from: "Newsletter" });')],
  ['<p>Your request is received. Our property advisor will call you shortly.</p>'],
  ('<li><a href="#faq">FAQ</a></li></ul></div>\n    <div><h3>Services</h3>', '<li><a href="#faq">FAQ</a></li>' + LI(1) + '</ul></div>\n    <div><h3>Services</h3>'), True)

patch("modhubon-fcommerce", [
  ('    const r = calc();\n',
   '    adminSave("modhubon-admin:orders", { id: aid("MD"), name: name || ' + NONAME + ', phone, addr: addr || "—", pkg: r.p.name + " × " + bn(qty), itemsArr: [[r.p.name, qty]], total: r.tot, pay: "ক্যাশ অন ডেলিভারি" });\n')],
  ['<div class="box" id="t-box"></div>'],
  ('<li><a href="#top">রিটার্ন পলিসি</a></li></ul>', '<li><a href="#top">রিটার্ন পলিসি</a></li>' + LI(0) + '</ul>'), False)

patch("nexora-agency", [
  ('    const name = document.getElementById("b-name").value.trim();\n',
   '    adminSave("nexora-admin:leads", { id: aid("NX"), name: name || ' + NONAME + ', phone: fv("b-phone"), biz: fv("b-biz") || "—", svc: fv("b-svc"), svcArr: [[fv("b-svc"), 1]], msg: fv("b-msg") || "—" });\n')],
  ['<p>Your request is received. Our strategist will call you within one working day.</p>'],
  ('<li><a href="#services">Brand Identity</a></li></ul>', '<li><a href="#services">Brand Identity</a></li>' + LI(1) + '</ul>'), True)

patch("reelora-streaming", [
  ('    const name = $("s-name").value.trim();\n',
   '    { const pl = fv("s-plan"), k = (pl.match(/Mobile|Standard|Premium/) || ["Standard"])[0]; adminSave("reelora-admin:signups", { id: aid("RL"), status: "trial", name: name || ' + NONAME + ', phone: fv("s-phone"), plan: k, planArr: [[k, 1]], price: { Mobile: 149, Standard: 299, Premium: 449 }[k] }); }\n')],
  ['<p>Your free trial is ready. Enjoy unlimited movies for the next 7 days.</p>'],
  ('<li><a href="#faq">Help Center</a></li></ul>', '<li><a href="#faq">Help Center</a></li>' + LI(1) + '</ul>'), True)

FARE = '{ "Toyota Axio": 4500, "Toyota Premio": 5500, "Honda Vezel": 7000, "Toyota Land Cruiser Prado": 12000, "Toyota Noah": 8500, "Luxury Sedan": 15000, Sedan: 5000, SUV: 9000, Microbus: 8500, Luxury: 15000 }'
patch("rydora-car-rental", [
  ('    const name = document.getElementById("b-name").value.trim();\n',
   '    { const car = (mCar.textContent || "").replace(/^an? /, "").trim() || "যেকোনো গাড়ি"; adminSave("rydora-admin:bookings", { id: aid("RY"), name: name || ' + NONAME + ', phone: fv("b-phone"), car, carArr: [[car, 1]], from: "—", drv: fv("b-drv"), date: fdate("b-from"), msg: fv("b-msg") || "—", fare: ' + FARE + '[car] || 5000 }); }\n')],
  [],
  ('<li><a href="#vehicles">Luxury</a></li></ul>', '<li><a href="#vehicles">Luxury</a></li>' + LI(1) + '</ul>'), True)

patch("tripnest-travel", [
  ('    const name = document.getElementById("b-name").value.trim();\n',
   '    adminSave("tripnest-admin:trips", { id: aid("TN"), name: name || ' + NONAME + ', phone: fv("b-phone"), dest: fv("b-dest"), destArr: [[fv("b-dest"), 1]], date: fdate("b-date"), pax: fv("b-pax"), budget: fv("b-bud"), msg: fv("b-msg") || "—" });\n'),
  ('document.getElementById("subBtn").addEventListener("click", () => {', ' if (fv("s-mail")) adminSave("tripnest-admin:subs", { id: aid("NL"), email: fv("s-mail") });')],
  [],
  ('<li><a href="#faq">FAQ</a></li></ul></div>\n    <div><h3>Explore</h3>', '<li><a href="#faq">FAQ</a></li>' + LI(1) + '</ul></div>\n    <div><h3>Explore</h3>'), True)
