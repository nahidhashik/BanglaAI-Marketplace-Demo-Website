// ---------- forms ----------
const FORMS = window.FORMS = {};
const done = (msg, view) => { save(); closeDlg(); if (view && S.view !== view) location.hash = view; else rerender(); toast(msg); };
const formWrap = (id, html) => `<form id="${id}" class="form" novalidate>${html}</form>`;

FORMS.product = pid => { const p = pid ? P(pid) : null, x = p || { bn: "", en: "", sku: "", cat: "rice", unit: "pcs", cost: "", price: "", reorder: 10, sup: "S1", shelf: 0, emo: "📦" };
  openDlg(p ? t("পণ্য সম্পাদনা", "Edit product") : t("নতুন পণ্য", "New product"), p ? p.sku : t("SKU আর barcode নিজে থেকে তৈরি হবে", "SKU and barcode are generated for you"), formWrap("pf", `
  <div class="f2"><div><label for="pf1">${t("নাম (বাংলা)", "Name (Bangla)")} *</label><input id="pf1" value="${esc(x.bn)}" required></div><div><label for="pf2">${t("নাম (English)", "Name (English)")}</label><input id="pf2" value="${esc(x.en)}"></div></div>
  <div class="f3"><div><label for="pf3">Category</label>${sel("pf3", catOpts(), x.cat)}</div><div><label for="pf4">${t("একক", "Unit")}</label>${sel("pf4", unitOpts(), x.unit)}</div><div><label for="pf5">SKU</label><input id="pf5" value="${esc(x.sku)}" placeholder="${t("নিজে থেকে", "auto")}"></div></div>
  <div class="f3"><div><label for="pf6">${t("ক্রয় দাম", "Cost price")} *</label><input id="pf6" type="number" min="0" step="0.01" value="${x.cost}"></div><div><label for="pf7">${t("বিক্রয় দাম", "Selling price")} *</label><input id="pf7" type="number" min="0" step="0.01" value="${x.price}"></div><div><label for="pf8">Reorder level</label><input id="pf8" type="number" min="0" value="${x.reorder}"></div></div>
  <div class="f3"><div><label for="pf9">${t("প্রধান supplier", "Main supplier")}</label>${sel("pf9", supOpts(), x.sup)}</div><div><label for="pf10">${t("মেয়াদ (দিন, না থাকলে ০)", "Shelf life (days, 0 = none)")}</label><input id="pf10" type="number" min="0" value="${x.shelf}"></div><div><label for="pf11">${t("কীওয়ার্ড (Banglish)", "Keywords")}</label><input id="pf11" value="${esc(x.kw || "")}" placeholder="chal, rice…"></div></div>
  ${p ? "" : `<fieldset class="fs"><legend>${t("শুরুর স্টক (ঐচ্ছিক)", "Opening stock (optional)")}</legend><div class="f3"><div><label for="pf12">${t("গুদাম", "Warehouse")}</label>${sel("pf12", whOpts(), "W1")}</div><div><label for="pf13">${t("পরিমাণ", "Qty")}</label><input id="pf13" type="number" min="0" value="0"></div><div><label for="pf14">${t("মেয়াদ", "Expiry")}</label><input id="pf14" type="date"></div></div></fieldset>`}
  ${p ? `<label class="chk"><input type="checkbox" id="pf15" ${p.active ? "checked" : ""}> ${t("চালু আছে (বন্ধ করলে বিক্রির তালিকায় আসবে না)", "Active (inactive products are hidden from sales)")}</label>` : ""}
  ${fbar(p ? t("সেভ করুন", "Save") : t("পণ্য যোগ করুন", "Add product"))}`));
  $("#pf").addEventListener("submit", e => { e.preventDefault(); const v = id => $("#" + id).value.trim(), bn = v("pf1"), cost = +v("pf6"), price = +v("pf7");
    if (!bn) return ferr(t("বাংলা নাম দিন", "Enter the Bangla name")); if (!(cost > 0) || !(price > 0)) return ferr(t("ক্রয় আর বিক্রয় দাম দিন", "Enter cost and selling price")); if (price < cost && !confirm(t("বিক্রয় দাম ক্রয় দামের চেয়ে কম — তবুও সেভ করবেন?", "Selling price is below cost — save anyway?"))) return;
    let sku = v("pf5").toUpperCase(); if (!sku) sku = (v("pf2") || "ITEM").replace(/[^A-Za-z]/g, "").slice(0, 3).toUpperCase().padEnd(3, "X") + "-" + String(DB.products.length + 1).padStart(3, "0");
    if (DB.products.some(q => q.sku === sku && q !== p)) return ferr(t("এই SKU আগে থেকে আছে", "This SKU already exists"));
    const o = { bn, en: v("pf2") || bn, cat: v("pf3"), unit: v("pf4"), sku, cost, price, reorder: +v("pf8") || 0, sup: v("pf9"), shelf: +v("pf10") || 0, kw: v("pf11") };
    if (p) { Object.assign(p, o, { active: $("#pf15").checked }); act(t(`পণ্য সম্পাদনা: ${bn}`, `Edited product: ${o.en}`)); return done(t("সেভ হয়েছে ✓", "Saved ✓")); }
    const np = Object.assign({ id: "P" + String(DB.products.length + 1).padStart(3, "0"), emo: C(o.cat).id === "home" ? "🧴" : "📦", img: "", pop: 3, barcode: ean("200" + String(1000 + DB.products.length).padStart(9, "0")), active: true }, o); DB.products.push(np);
    const q = +v("pf13"); if (q > 0) { addBatch(np.id, v("pf12"), q, cost, fromIso(v("pf14")), "OPEN"); mv({ type: "open", pid: np.id, wh: v("pf12"), qty: q, cost, ref: "OPEN" }); }
    act(t(`নতুন পণ্য যোগ: ${bn}`, `Added product: ${o.en}`)); done(t("পণ্য যোগ হয়েছে ✓", "Product added ✓"), "products"); });
};

FORMS.in = pre => { pre = pre || {};
  openDlg(t("মাল কেনা লিখুন", "Record a purchase"), t("Supplier-এর চালান দেখে লিখুন — ক্রয় দাম বদলালে পণ্যের দামও আপডেট হয়।", "Enter from the supplier's invoice — the product cost updates too."), formWrap("gf", `
  <div class="f3"><div><label for="g1">Supplier</label>${sel("g1", supOpts(), pre.sup || "S1")}</div><div><label for="g2">${t("কোন গুদামে", "Into warehouse")}</label>${sel("g2", whOpts(), pre.wh || "W2")}</div><div><label for="g3">${t("Supplier-এর চালান নং", "Supplier invoice no.")}</label><input id="g3" placeholder="SI-…"></div></div>
  ${linesBox("gl", "in", "g2")}
  <div class="f3"><div><label for="g4">${t("এখন কত টাকা দিলেন", "Paid now")}</label><input id="g4" type="number" min="0" placeholder="${t("পুরোটা", "full amount")}"></div><div><label for="g5">${t("মাধ্যম", "Method")}</label>${sel("g5", [["cash", t("নগদ", "Cash")], ["bank", "Bank"], ["bkash", "bKash"]], "cash")}</div><div><label for="g6">${t("নোট", "Note")}</label><input id="g6"></div></div>
  ${fbar(t("গ্রহণ করুন — স্টকে যোগ", "Receive into stock"))}`), true);
  (pre.lines || [{}]).forEach(l => addLine("gl", l));
  $("#gf").addEventListener("submit", e => { e.preventDefault(); const ls = getLines("gl"); if (!ls.length) return ferr(t("অন্তত একটা পণ্য আর পরিমাণ দিন", "Add at least one product and quantity")); if (ls.some(l => !(l.cost > 0))) return ferr(t("প্রতিটা পণ্যের ক্রয় দাম দিন", "Enter a cost for every line"));
    const sup = $("#g1").value, wh = $("#g2").value, id = docNo("GRN"), tot = ls.reduce((a, l) => a + l.qty * l.cost, 0), paid = $("#g4").value === "" ? tot : Math.min(tot, +$("#g4").value);
    ls.forEach(l => { addBatch(l.pid, wh, l.qty, l.cost, l.exp, id); mv({ type: "in", pid: l.pid, wh, qty: l.qty, cost: l.cost, ref: id }); const p = P(l.pid); p.cost = l.cost; });
    DB.grns.push({ id, t: now(), sup, wh, lines: ls, total: tot, paid, inv: $("#g3").value, note: $("#g6").value, user: S.user.name, po: pre.po || "" }); SUP(sup).due += tot - paid;
    if (pre.po) { const o = DB.pos.find(x => x.id === pre.po); ls.forEach(l => { const pl = o.lines.find(x => x.pid === l.pid); if (pl) pl.recv = (pl.recv || 0) + l.qty; }); o.status = o.lines.every(x => (x.recv || 0) >= x.qty) ? "received" : "partial"; }
    act(t(`মাল গ্রহণ ${id} — ${L(SUP(sup))}, ${TK(tot)}`, `Received ${id} from ${L(SUP(sup))}, ${TK(tot)}`)); done(t(`${id} — স্টকে যোগ হয়েছে ✓`, `${id} — added to stock ✓`), "in"); });
};

FORMS.sale = () => {
  openDlg(t("নতুন বিক্রি", "New sale"), t("Barcode scan করুন বা নাম লিখে Enter — স্টকের বেশি দিলে লাল হবে।", "Scan a barcode or type a name + Enter — lines turn red if stock is short."), formWrap("sf", `
  <div class="f3"><div><label for="s1">${t("ক্রেতা", "Customer")}</label>${sel("s1", cusOpts(), "C0")}</div><div><label for="s2">${t("কোন গুদাম/দোকান থেকে", "From warehouse/shop")}</label>${sel("s2", whOpts(), "W2")}</div><div><label for="s3">${t("মাধ্যম", "Method")}</label>${sel("s3", [["cash", t("নগদ", "Cash")], ["bkash", "bKash"], ["nagad", "Nagad"], ["card", "Card"], ["due", t("বাকি", "On credit")]], "cash")}</div></div>
  ${linesBox("sl", "sale", "s2")}
  <div class="f3"><div><label for="s4">${t("ছাড় (৳)", "Discount (৳)")}</label><input id="s4" type="number" min="0" value="0"></div><div><label for="s5">${t("কত টাকা পেলেন", "Amount received")}</label><input id="s5" type="number" min="0" placeholder="${t("পুরোটা", "full amount")}"></div><div class="sumbox"><span>${t("দিতে হবে", "Payable")}</span><b id="spay">৳০</b><small id="schg"></small></div></div>
  ${fbar(t("বিক্রি করুন ও invoice", "Complete sale & invoice"))}`), true);
  addLine("sl"); $(".scan").focus();
  const upd = () => { const tot = +($("#sl").dataset.total || 0), d = +$("#s4").value || 0, vat = DB.settings.vat ? (tot - d) * DB.settings.vat / 100 : 0, pay = Math.max(0, tot - d + vat), rc = $("#s5").value === "" ? pay : +$("#s5").value; $("#spay").textContent = TK(pay) + (vat ? ` (VAT ${TK(vat)})` : ""); $("#schg").textContent = rc > pay ? t("ফেরত দিন ", "Change ") + TK(rc - pay) : rc < pay ? t("বাকি থাকবে ", "Due ") + TK(pay - rc) : ""; };
  $("#sf").addEventListener("input", () => setTimeout(upd, 0)); $("#s3").addEventListener("change", () => { if ($("#s3").value === "due") $("#s5").value = 0; upd(); });
  $("#sf").addEventListener("submit", e => { e.preventDefault(); const ls = getLines("sl"), wh = $("#s2").value, cus = $("#s1").value; if (!ls.length) return ferr(t("অন্তত একটা পণ্য দিন", "Add at least one product"));
    const short = ls.filter(l => stock(l.pid, wh) < l.qty); if (short.length) return ferr(t("স্টক কম: ", "Not enough stock: ") + short.map(l => `${pn(P(l.pid))} (${t("আছে", "have")} ${N(stock(l.pid, wh))})`).join(", ") + t(" — অন্য গুদাম থেকে transfer করুন", " — transfer from another warehouse"));
    const sub = ls.reduce((a, l) => a + l.qty * l.price, 0), d = Math.min(sub, +$("#s4").value || 0), vat = DB.settings.vat ? (sub - d) * DB.settings.vat / 100 : 0, tot = Math.round(sub - d + vat), method = $("#s3").value;
    let paid = $("#s5").value === "" ? tot : Math.min(tot, +$("#s5").value); if (method === "due") paid = Math.min(paid, +$("#s5").value || 0);
    if (CUS(cus).walk && paid < tot) return ferr(t("নগদ ক্রেতাকে বাকি দেওয়া যায় না — customer বাছুন", "Walk-in customers can't buy on credit — choose a customer"));
    const c = CUS(cus); if (c.limit && c.due + tot - paid > c.limit && !confirm(t(`${L(c)}-এর বাকির সীমা ${TK(c.limit)} পার হবে — তবুও বিক্রি করবেন?`, `${L(c)} will exceed the credit limit of ${TK(c.limit)} — continue?`))) return;
    const id = docNo("INV"); let cogs = 0;
    ls.forEach(l => { const parts = take(l.pid, wh, l.qty), cc = DB.settings.costing === "avg" ? avgCost(l.pid) * l.qty : parts.reduce((a, x) => a + x.qty * x.cost, 0); l.cost = cc; cogs += cc; mv({ type: "out", pid: l.pid, wh, qty: -l.qty, cost: cc / l.qty, ref: id }); });
    const s = { id, t: now(), cus, wh, lines: ls, disc: d, vat, total: tot, paid, cogs, method, user: S.user.name }; DB.sales.push(s); c.due += tot - paid;
    act(t(`বিক্রি ${id} — ${L(c)}, ${TK(tot)}`, `Sale ${id} — ${L(c)}, ${TK(tot)}`)); save(); rerender(); viewDoc("inv:" + id); toast(t(`${id} সম্পন্ন ✓`, `${id} completed ✓`)); });
};

FORMS.adjust = pid => {
  openDlg(t("Stock adjustment", "Stock adjustment"), t("কেন স্টক বদলাচ্ছেন তা লিখে রাখুন — report-এ ক্ষতি হিসেবে যায়।", "Record why stock is changing — losses appear in reports."), formWrap("af", `
  <div class="f2"><div><label for="a1">${t("পণ্য", "Product")}</label><select id="a1">${prodOpts()}</select></div><div><label for="a2">${t("গুদাম", "Warehouse")}</label>${sel("a2", whOpts(), "W1")}</div></div>
  <div class="f3"><div><label for="a3">${t("কারণ", "Reason")}</label>${sel("a3", Object.keys(WHY).map(k => [k, t(...WHY[k])]), "damage")}</div><div><label for="a4">${t("পরিমাণ", "Quantity")}</label><input id="a4" type="number" min="0" step="any" value="1"></div><div class="sumbox"><span>${t("এখন আছে", "Now in stock")}</span><b id="anow"></b><small id="aval"></small></div></div>
  <label for="a5">${t("নোট (কী হয়েছে)", "Note (what happened)")}</label><input id="a5" placeholder="${t("যেমন: ইঁদুরে বস্তা কেটেছে", "e.g. sack torn by rats")}">
  ${fbar(t("সেভ করুন", "Save"))}`));
  if (pid) $("#a1").value = pid;
  const up = () => { const p = P($("#a1").value), plus = ["found", "correction"].includes($("#a3").value) && $("#a3").value === "found"; $("#anow").innerHTML = qtyU(stock(p.id, $("#a2").value), p); $("#aval").textContent = (plus ? "+" : "−") + TK((+$("#a4").value || 0) * avgCost(p.id)); };
  ["#a1", "#a2", "#a3", "#a4"].forEach(s => $(s).addEventListener("input", up)); up();
  $("#a3").insertAdjacentHTML("afterend", `<label class="chk"><input type="checkbox" id="a6"> ${t("স্টক বাড়বে (পাওয়া গেছে / কম লেখা ছিল)", "Increase stock (found / under-counted)")}</label>`);
  $("#a3").addEventListener("change", () => { $("#a6").checked = $("#a3").value === "found"; up(); });
  $("#af").addEventListener("submit", e => { e.preventDefault(); const p = P($("#a1").value), wh = $("#a2").value, q = +$("#a4").value, why = $("#a3").value, plus = $("#a6").checked || why === "found";
    if (!(q > 0)) return ferr(t("পরিমাণ দিন", "Enter a quantity")); if (!plus && stock(p.id, wh) < q) return ferr(t(`এই গুদামে আছে মাত্র ${bnd(stock(p.id, wh))}`, `Only ${stock(p.id, wh)} in this warehouse`));
    const id = docNo("ADJ"); let val;
    if (plus) { val = q * avgCost(p.id); addBatch(p.id, wh, q, avgCost(p.id), p.shelf ? now() + p.shelf * DAY : 0, id); } else { val = take(p.id, wh, q).reduce((a, x) => a + x.qty * x.cost, 0); }
    mv({ type: "adj", pid: p.id, wh, qty: plus ? q : -q, cost: val / q, ref: id, note: why }); DB.adjs.push({ id, t: now(), wh, pid: p.id, qty: plus ? q : -q, why, value: val, note: $("#a5").value, user: S.user.name });
    act(t(`Adjustment ${id}: ${pn(p)} ${plus ? "+" : "−"}${bnd(q)} (${WHY[why][0]})`, `Adjustment ${id}: ${p.en} ${plus ? "+" : "−"}${q} (${WHY[why][1]})`)); done(t("স্টক বদলানো হয়েছে ✓", "Stock adjusted ✓"), "adjust"); });
};

FORMS.transfer = pre => { pre = pre || {};
  openDlg(t("গুদাম থেকে গুদামে transfer", "Transfer between warehouses"), t("Batch ও মেয়াদ সাথে যায়। শোরুমে কোন মাল কম সেটা \"শোরুমের কম মাল\" বোতাম দিয়ে নিজে থেকে বসান।", "Batches and expiry move with the goods. Use \"Fill showroom shortages\" to auto-fill."), formWrap("tf", `
  <div class="f2"><div><label for="t1">${t("কোথা থেকে", "From")}</label>${sel("t1", whOpts(), pre.from || "W2")}</div><div><label for="t2">${t("কোথায়", "To")}</label>${sel("t2", whOpts(), pre.to || "W1")}</div></div>
  ${linesBox("tl", "move", "t1")}<label for="t3">${t("নোট / গাড়ি", "Note / vehicle")}</label><input id="t3">
  ${fbar(t("Transfer করুন", "Transfer"), `<button type="button" class="btn line" id="tfill">✨ ${t("গন্তব্যের কম মাল বসান", "Fill destination shortages")}</button>`)}`), true);
  addLine("tl");
  $("#tfill").addEventListener("click", () => { const f = $("#t1").value, to = $("#t2").value; $("#tl tbody").innerHTML = ""; let n = 0; DB.products.forEach(p => { const need = Math.ceil(p.reorder * (to === "W2" ? 2 : 1.6)) - stock(p.id, to), have = stock(p.id, f); if (need > 0 && have > 0) { addLine("tl", { pid: p.id, qty: Math.min(need, have) }); n++; } }); if (!n) { addLine("tl"); toast(t("গন্তব্যে কিছু কম নেই", "Nothing short at destination")); } else toast(t(`${bnd(n)}টা পণ্য বসানো হয়েছে`, `${n} products filled`)); });
  $("#tf").addEventListener("submit", e => { e.preventDefault(); const f = $("#t1").value, to = $("#t2").value, ls = getLines("tl"); if (f === to) return ferr(t("একই গুদামে transfer হয় না", "Source and destination must differ")); if (!ls.length) return ferr(t("অন্তত একটা পণ্য দিন", "Add at least one product"));
    const short = ls.filter(l => stock(l.pid, f) < l.qty); if (short.length) return ferr(t("স্টক কম: ", "Not enough stock: ") + short.map(l => pn(P(l.pid))).join(", "));
    const id = docNo("TRF"); ls.forEach(l => { take(l.pid, f, l.qty).forEach(x => addBatch(l.pid, to, x.qty, x.cost, x.exp, id, x.recv)); mv({ type: "tout", pid: l.pid, wh: f, qty: -l.qty, ref: id }); mv({ type: "tin", pid: l.pid, wh: to, qty: l.qty, ref: id }); });
    DB.trfs.push({ id, t: now(), from: f, to, lines: ls, note: $("#t3").value, user: S.user.name, status: "done" }); act(t(`Transfer ${id}: ${wn(W(f))} → ${wn(W(to))}`, `Transfer ${id}: ${wn(W(f))} → ${wn(W(to))}`)); done(t(`${id} — transfer হয়েছে ✓`, `${id} — transferred ✓`), "transfer"); });
};

FORMS.count = cid => { const c = cid ? DB.counts.find(x => x.id === cid) : null;
  if (!c) { openDlg(t("নতুন physical count", "New stock count"), t("কোন গুদাম গুনবেন?", "Which warehouse are you counting?"), formWrap("cf0", `<div class="f2"><div><label for="c1">${t("গুদাম", "Warehouse")}</label>${sel("c1", whOpts(), "W1")}</div><div><label for="c2">Category</label>${sel("c2", catOpts(true), "")}</div></div>${fbar(t("গণনার তালিকা বানান →", "Create count sheet →"))}`));
    return $("#cf0").addEventListener("submit", e => { e.preventDefault(); const wh = $("#c1").value, cat = $("#c2").value, n = { id: docNo("CNT"), t: now(), wh, cat, status: "draft", lines: DB.products.filter(p => p.active && (!cat || p.cat === cat)).map(p => ({ pid: p.id, sys: stock(p.id, wh), real: null })), user: S.user.name, items: 0, diffN: 0, diffVal: 0 }; DB.counts.push(n); save(); FORMS.count(n.id); }); }
  const row = l => { const p = P(l.pid), d = l.real == null ? null : l.real - l.sys; return `<tr data-pid="${l.pid}" class="${d ? "diff" : ""}"><td><span class="pl">${img(p, 28)}<span>${esc(pn(p))}<small class="mono">${p.sku}</small></span></span></td><td class="r mono">${N(l.sys)}</td><td class="r"><input type="number" min="0" step="any" class="cr" value="${l.real == null ? "" : l.real}" aria-label="${esc(pn(p))} — ${t("আসলে আছে", "counted")}"></td><td class="r mono cd ${d < 0 ? "neg" : d > 0 ? "pos" : ""}">${d == null ? "" : (d > 0 ? "+" : d < 0 ? "−" : "") + N(Math.abs(d))}</td>${can("cost") ? `<td class="r mono hm cv">${d ? TK(d * avgCost(l.pid)) : ""}</td>` : ""}</tr>`; };
  openDlg(`${c.id} — ${esc(L(W(c.wh)))}`, t("\"আসলে আছে\" ঘরে গোনা সংখ্যা লিখুন। খালি রাখলে সেই পণ্য বদলাবে না। Draft নিজে থেকে সেভ হয়।", "Type the counted quantity. Blank rows are left unchanged. The draft saves automatically."), `<div class="cbar"><input type="search" id="cq" placeholder="${t("পণ্য খুঁজুন", "Find product")}" aria-label="${t("পণ্য খুঁজুন", "Find product")}"><button type="button" class="btn line sm" id="cfill">${t("বাকিগুলো system-এর সমান", "Fill blanks with system qty")}</button><b id="csum"></b></div>
  <div class="tw tall"><table class="tbl sm"><thead><tr><th>${t("পণ্য", "Product")}</th><th class="r">System</th><th class="r">${t("আসলে আছে", "Counted")}</th><th class="r">${t("পার্থক্য", "Diff")}</th>${can("cost") ? `<th class="r hm">${t("মূল্য", "Value")}</th>` : ""}</tr></thead><tbody id="ctb">${c.lines.map(row).join("")}</tbody></table></div>
  <form id="cf">${fbar(t("স্টক ঠিক করুন (apply)", "Apply to stock"), `<button type="button" class="btn line" id="cdraft">💾 ${t("Draft রেখে বন্ধ", "Save draft & close")}</button>`)}</form>`, true);
  const sum = () => { const ds = c.lines.filter(l => l.real != null), df = ds.filter(l => l.real !== l.sys), v = df.reduce((a, l) => a + (l.real - l.sys) * avgCost(l.pid), 0); $("#csum").textContent = t(`গোনা ${bnd(ds.length)}/${bnd(c.lines.length)} · পার্থক্য ${bnd(df.length)}টা`, `Counted ${ds.length}/${c.lines.length} · ${df.length} differences`) + (can("cost") ? " · " + TK(v) : ""); c.items = ds.length; c.diffN = df.length; c.diffVal = Math.round(v); };
  $("#ctb").addEventListener("input", e => { if (!e.target.matches(".cr")) return; const tr = e.target.closest("tr"), l = c.lines.find(x => x.pid === tr.dataset.pid); l.real = e.target.value === "" ? null : +e.target.value; const d = l.real == null ? null : l.real - l.sys, cd = tr.querySelector(".cd"); cd.textContent = d == null ? "" : (d > 0 ? "+" : d < 0 ? "−" : "") + N(Math.abs(d)); cd.className = "r mono cd " + (d < 0 ? "neg" : d > 0 ? "pos" : ""); const cv = tr.querySelector(".cv"); if (cv) cv.textContent = d ? TK(d * avgCost(l.pid)) : ""; tr.classList.toggle("diff", !!d); sum(); save(); });
  $("#cq").addEventListener("input", e => $$("#ctb tr").forEach(tr => { const p = P(tr.dataset.pid); tr.hidden = !match([p.bn, p.en, p.sku, p.kw].join(" "), e.target.value); }));
  $("#cfill").addEventListener("click", () => { c.lines.forEach(l => { if (l.real == null) l.real = l.sys; }); save(); FORMS.count(c.id); });
  $("#cdraft").addEventListener("click", () => { save(); closeDlg(); rerender(); toast(t("Draft সেভ হয়েছে", "Draft saved")); }); sum();
  $("#cf").addEventListener("submit", e => { e.preventDefault(); const df = c.lines.filter(l => l.real != null && l.real !== stock(l.pid, c.wh)); if (!c.lines.some(l => l.real != null)) return ferr(t("অন্তত একটা পণ্য গুনে লিখুন", "Count at least one product"));
    if (!confirm(t(`${bnd(df.length)}টা পণ্যের স্টক বদলাবে। নিশ্চিত?`, `${df.length} products will change. Continue?`))) return;
    df.forEach(l => { const cur = stock(l.pid, c.wh), d = l.real - cur; if (d > 0) addBatch(l.pid, c.wh, d, avgCost(l.pid), P(l.pid).shelf ? now() + P(l.pid).shelf * DAY : 0, c.id); else take(l.pid, c.wh, -d); mv({ type: "count", pid: l.pid, wh: c.wh, qty: d, cost: avgCost(l.pid), ref: c.id }); });
    c.status = "done"; c.t = now(); act(t(`Count ${c.id} apply — ${bnd(df.length)}টা পার্থক্য`, `Count ${c.id} applied — ${df.length} differences`)); done(t("স্টক মিলিয়ে নেওয়া হয়েছে ✓", "Stock reconciled ✓"), "count"); });
};

FORMS.ret = kind => { const isIn = kind !== "rout";
  openDlg(isIn ? t("ক্রেতার ফেরত", "Customer return") : t("Supplier-কে ফেরত", "Return to supplier"), isIn ? t("ভালো মাল স্টকে ফেরে; ক্রেতার বাকি কমে বা টাকা ফেরত যায়।", "Good items go back into stock; the customer's due is reduced or refunded.") : t("মাল স্টক থেকে বের হয়, supplier-এর কাছে দেনা কমে।", "Items leave stock and your supplier balance goes down."), formWrap("rf", `
  <div class="f3"><div><label for="r1">${isIn ? t("ক্রেতা", "Customer") : "Supplier"}</label>${sel("r1", isIn ? cusOpts() : supOpts(), isIn ? "C1" : "S1")}</div><div><label for="r2">${t("গুদাম", "Warehouse")}</label>${sel("r2", whOpts(), isIn ? "W1" : "W2")}</div><div><label for="r3">${t("কারণ", "Reason")}</label>${sel("r3", [["bad", t("নষ্ট / ভুল মাল", "Damaged / wrong item")], ["exp", t("মেয়াদ শেষের কাছে", "Near expiry")], ["extra", t("বেশি এসেছে / লাগবে না", "Excess / not needed")]], "bad")}</div></div>
  ${linesBox("rl", isIn ? "rin" : "rout", "r2")}${isIn ? `<label class="chk"><input type="checkbox" id="r4" checked> ${t("মাল ভালো আছে — আবার বিক্রি করা যাবে (স্টকে যোগ)", "Item is resellable — add back to stock")}</label>` : ""}
  ${fbar(t("ফেরত সেভ করুন", "Save return"))}`), true);
  addLine("rl");
  $("#rf").addEventListener("submit", e => { e.preventDefault(); const ls = getLines("rl"), party = $("#r1").value, wh = $("#r2").value; if (!ls.length) return ferr(t("অন্তত একটা পণ্য দিন", "Add at least one product"));
    if (!isIn) { const sh = ls.filter(l => stock(l.pid, wh) < l.qty); if (sh.length) return ferr(t("স্টক কম: ", "Not enough stock: ") + sh.map(l => pn(P(l.pid))).join(", ")); }
    const id = docNo("RET"), tot = ls.reduce((a, l) => a + l.qty * (isIn ? l.price : l.cost), 0), back = isIn && $("#r4").checked;
    ls.forEach(l => { if (isIn) { if (back) { addBatch(l.pid, wh, l.qty, avgCost(l.pid), P(l.pid).shelf ? now() + 30 * DAY : 0, id); mv({ type: "rin", pid: l.pid, wh, qty: l.qty, cost: avgCost(l.pid), ref: id }); } } else { take(l.pid, wh, l.qty); mv({ type: "rout", pid: l.pid, wh, qty: -l.qty, cost: l.cost, ref: id }); } });
    if (isIn) { const c = CUS(party); c.due = Math.max(0, c.due - tot); } else { const s = SUP(party); s.due -= tot; }
    DB.rets.push({ id, t: now(), kind: isIn ? "rin" : "rout", party, wh, lines: ls, total: tot, note: $("#r3").selectedOptions[0].textContent, back, user: S.user.name });
    act(t(`ফেরত ${id} — ${TK(tot)}`, `Return ${id} — ${TK(tot)}`)); done(t(`${id} সেভ হয়েছে ✓`, `${id} saved ✓`), "returns"); });
};

FORMS.po = (pid, pre) => { pre = pre || {}; const p0 = pid && P(pid);
  openDlg(t("নতুন purchase order", "New purchase order"), t("Supplier-কে কী কী লাগবে — মাল এলে PO খুলে \"গ্রহণ করুন\" চাপুন।", "What you need from the supplier — open the PO and press Receive when goods arrive."), formWrap("of", `
  <div class="f3"><div><label for="o1">Supplier</label>${sel("o1", supOpts(), pre.sup || (p0 ? p0.sup : "S1"))}</div><div><label for="o2">${t("কোন গুদামে আসবে", "Deliver to")}</label>${sel("o2", whOpts(), "W2")}</div><div><label for="o3">${t("কবে আসার কথা", "Expected on")}</label><input id="o3" type="date" value="${iso(now() + ((SUP(pre.sup || (p0 ? p0.sup : "S1")) || {}).lead || 3) * DAY)}"></div></div>
  ${linesBox("ol", "po", "o2")}<label for="o4">${t("নোট", "Note")}</label><input id="o4">
  ${fbar(t("অর্ডার দিন", "Place order"), `<button type="button" class="btn line" id="odraft">${t("Draft রাখুন", "Save as draft")}</button>`)}`), true);
  (pre.lines || (p0 ? [{ pid: p0.id, qty: Math.max(p0.reorder * 2 - stock(p0.id), p0.reorder), cost: Math.round(avgCost(p0.id)) }] : [{}])).forEach(l => addLine("ol", l));
  const save1 = st => { const ls = getLines("ol"); if (!ls.length) return ferr(t("অন্তত একটা পণ্য দিন", "Add at least one product")); const id = docNo("PO"); DB.pos.push({ id, t: now(), sup: $("#o1").value, wh: $("#o2").value, eta: fromIso($("#o3").value) || now() + 3 * DAY, status: st, lines: ls.map(l => Object.assign(l, { recv: 0 })), note: $("#o4").value, user: S.user.name }); act(t(`PO ${id} — ${L(SUP($("#o1").value))}`, `PO ${id} — ${L(SUP($("#o1").value))}`)); done(t(`${id} তৈরি হয়েছে ✓`, `${id} created ✓`), "po"); };
  $("#odraft").addEventListener("click", () => save1("draft")); $("#of").addEventListener("submit", e => { e.preventDefault(); save1("ordered"); });
};
function reorderAll() { const rr = reorderRows(); if (!rr.length) return toast(t("এখন কিছু কেনার দরকার নেই", "Nothing to reorder")); const by = {}; rr.forEach(r => (by[r.p.sup] = by[r.p.sup] || []).push({ pid: r.p.id, qty: r.sug, cost: Math.round(avgCost(r.p.id)), recv: 0 }));
  const ids = Object.keys(by).map(s => { const id = docNo("PO"); DB.pos.push({ id, t: now(), sup: s, wh: "W2", eta: now() + (SUP(s).lead || 3) * DAY, status: "draft", lines: by[s], note: t("কম স্টক থেকে নিজে থেকে", "Auto from low stock"), user: S.user.name }); return id; });
  act(t(`কম স্টক থেকে ${bnd(ids.length)}টা PO draft`, `${ids.length} draft POs from low stock`)); save(); location.hash = "po"; rerender(); toast(t(`${bnd(ids.length)}টা PO draft তৈরি — দেখে "অর্ডার দিন" চাপুন`, `${ids.length} draft POs created — review and place them`)); }

FORMS.party = kind => { const isS = kind === "s";
  openDlg(isS ? t("নতুন supplier", "New supplier") : t("নতুন customer", "New customer"), "", formWrap("yf", `<div class="f2"><div><label for="y1">${t("নাম (বাংলা)", "Name (Bangla)")} *</label><input id="y1"></div><div><label for="y2">${t("নাম (English)", "Name (English)")}</label><input id="y2"></div></div><div class="f2"><div><label for="y3">${t("মোবাইল", "Mobile")}</label><input id="y3" inputmode="tel" placeholder="01XXXXXXXXX"></div><div><label for="y4">${isS ? t("মাল আসতে কত দিন লাগে", "Lead time (days)") : t("বাকির সীমা (৳)", "Credit limit (৳)")}</label><input id="y4" type="number" min="0" value="${isS ? 3 : 20000}"></div></div><label for="y5">${t("শুরুর বাকি (৳)", "Opening balance (৳)")}</label><input id="y5" type="number" min="0" value="0">${fbar(t("যোগ করুন", "Add"))}`));
  $("#yf").addEventListener("submit", e => { e.preventDefault(); const bn = $("#y1").value.trim(), ph = $("#y3").value.replace(/\D/g, ""); if (!bn) return ferr(t("নাম দিন", "Enter a name")); if (ph && !/^01\d{9}$/.test(ph)) return ferr(t("১১ অঙ্কের মোবাইল নম্বর দিন", "Enter an 11-digit mobile number"));
    const list = isS ? DB.suppliers : DB.customers, id = (isS ? "S" : "C") + (list.length + 1); list.push(Object.assign({ id, bn, en: $("#y2").value.trim() || bn, phone: ph, due: +$("#y5").value || 0 }, isS ? { lead: +$("#y4").value || 3 } : { limit: +$("#y4").value || 0, walk: false }));
    act(t(`${isS ? "Supplier" : "Customer"} যোগ: ${bn}`, `Added ${isS ? "supplier" : "customer"}: ${bn}`)); done(t("যোগ হয়েছে ✓", "Added ✓"), isS ? "suppliers" : "customers"); });
};
function payForm(key) { const [k, id] = key.split(":"), isS = k === "s", x = isS ? SUP(id) : CUS(id);
  openDlg(isS ? t("Supplier-কে টাকা দিন", "Pay supplier") : t("ক্রেতার কাছ থেকে টাকা পেলাম", "Receive payment"), `${esc(L(x))} · ${t("বাকি", "due")} ${TK(x.due)}`, formWrap("payf", `<div class="f2"><div><label for="q1">${t("কত টাকা", "Amount")}</label><input id="q1" type="number" min="1" value="${Math.round(x.due)}"></div><div><label for="q2">${t("মাধ্যম", "Method")}</label>${sel("q2", [["cash", t("নগদ", "Cash")], ["bkash", "bKash"], ["nagad", "Nagad"], ["bank", "Bank"]], "cash")}</div></div>${fbar(t("সেভ করুন", "Save"))}`));
  $("#payf").addEventListener("submit", e => { e.preventDefault(); const a = +$("#q1").value; if (!(a > 0) || a > x.due + 0.5) return ferr(t("সঠিক টাকার পরিমাণ দিন (বাকির বেশি না)", "Enter a valid amount (not more than the due)")); x.due -= a; DB.pays.push({ id: docNo("PAY"), t: now(), kind: k, party: id, amount: a, method: $("#q2").value, user: S.user.name }); act(t(`${isS ? "টাকা দেওয়া" : "টাকা পাওয়া"}: ${L(x)} — ${TK(a)}`, `${isS ? "Paid" : "Received"}: ${L(x)} — ${TK(a)}`)); done(t("পেমেন্ট সেভ হয়েছে ✓", "Payment saved ✓")); });
}
function addSet(k) {
  if (k === "user") { openDlg(t("নতুন user", "New user"), "", formWrap("uf", `<div class="f2"><div><label for="u1">${t("নাম (বাংলা)", "Name (Bangla)")}</label><input id="u1"></div><div><label for="u2">${t("নাম (English)", "Name (English)")}</label><input id="u2"></div></div><div class="f2"><div><label for="u3">${t("মোবাইল", "Mobile")}</label><input id="u3"></div><div><label for="u4">Role</label>${sel("u4", Object.keys(ROLES).map(r => [r, t(...ROLES[r])]), "staff")}</div></div>${fbar(t("যোগ করুন", "Add"))}`));
    return $("#uf").addEventListener("submit", e => { e.preventDefault(); const n = $("#u1").value.trim(); if (!n) return ferr(t("নাম দিন", "Enter a name")); DB.users.push({ id: "u" + (DB.users.length + 1), name: n, nameEn: $("#u2").value.trim() || n, phone: $("#u3").value, role: $("#u4").value }); act(t(`User যোগ: ${n}`, `Added user: ${n}`)); done(t("User যোগ হয়েছে ✓", "User added ✓")); }); }
  const lab = { wh: t("নতুন গুদাম / শাখা", "New warehouse / branch"), cat: t("নতুন category", "New category"), unit: t("নতুন একক", "New unit") }[k];
  openDlg(lab, "", formWrap("xf", `<div class="f2"><div><label for="x1">${t("নাম (বাংলা)", "Name (Bangla)")}</label><input id="x1"></div><div><label for="x2">${t("নাম (English)", "Name (English)")}</label><input id="x2"></div></div>${k === "cat" ? `<label for="x3">${t("রং", "Colour")}</label><input id="x3" type="color" value="#B7791F">` : ""}${fbar(t("যোগ করুন", "Add"))}`));
  $("#xf").addEventListener("submit", e => { e.preventDefault(); const bn = $("#x1").value.trim(), en = $("#x2").value.trim() || bn; if (!bn) return ferr(t("নাম দিন", "Enter a name"));
    if (k === "wh") DB.warehouses.push({ id: "W" + (DB.warehouses.length + 1), bn, en, short: { bn: bn.split(/[—-]/)[0].trim(), en: en.split(/[—-]/)[0].trim() } });
    if (k === "cat") DB.cats.push({ id: "c" + now().toString(36), bn, en, c: $("#x3").value }); if (k === "unit") DB.units.push({ id: "u" + now().toString(36), bn, en });
    act(t(`যোগ করা হয়েছে: ${bn}`, `Added: ${en}`)); done(t("যোগ হয়েছে ✓", "Added ✓")); });
}
function expOut(bid) { const b = DB.batches.find(x => x.id === bid); if (!b) return; const p = P(b.pid), gone = b.exp < now();
  if (!gone) { if (!confirm(t(`${pn(p)} — ${bnd(b.qty)}টা এখনো বিক্রি করা যায়। ছাড়ে বিক্রির জন্য রেখে দিতে "Cancel", এখনই সরাতে "OK"।`, `${p.en} — ${b.qty} can still be sold. Cancel to keep for discount sale, OK to write off now.`))) { location.hash = "sale"; return setTimeout(() => FORMS.sale(), 50); } }
  const id = docNo("ADJ"), q = b.qty, val = q * b.cost; DB.batches = DB.batches.filter(x => x !== b); mv({ type: "adj", pid: p.id, wh: b.wh, qty: -q, cost: b.cost, ref: id, note: "expired" }); DB.adjs.push({ id, t: now(), wh: b.wh, pid: p.id, qty: -q, why: "expired", value: val, note: t("মেয়াদ শেষ batch সরানো", "Expired batch written off"), user: S.user.name });
  act(t(`মেয়াদ শেষ মাল সরানো: ${pn(p)} ${bnd(q)}টা`, `Wrote off expired: ${p.en} × ${q}`)); save(); rerender(); toast(t(`সরানো হয়েছে — ক্ষতি ${TK(val)}`, `Written off — loss ${TK(val)}`)); }

// ---------- documents (invoice / GRN / PO) ----------
function viewDoc(key) { const [k, id] = key.split(":");
  if (k === "cnt") return FORMS.count(id);
  const d = k === "inv" ? DB.sales.find(x => x.id === id) : k === "grn" ? DB.grns.find(x => x.id === id) : DB.pos.find(x => x.id === id); if (!d) return;
  const isInv = k === "inv", isPo = k === "po", who = isInv ? CUS(d.cus) : SUP(d.sup), sub = d.lines.reduce((a, l) => a + l.qty * (isInv ? l.price : l.cost), 0);
  openDlg(`${isInv ? "Invoice" : isPo ? "Purchase order" : "GRN"} ${d.id}`, tstr(d.t) + (isPo ? ` · <span class="pill" style="--c:${POS[d.status][2]}">${t(POS[d.status][0], POS[d.status][1])}</span>` : ""), `<div class="doc" id="doc"><div class="dhd"><div><b>${esc(S.lang === "en" ? DB.settings.bizEn : DB.settings.biz)}</b><small>${esc(DB.settings.addr)} · ${esc(DB.settings.phone)}</small></div><div class="r"><b>${isInv ? "INVOICE" : isPo ? "PURCHASE ORDER" : "GOODS RECEIPT"}</b><small class="mono">${d.id} · ${dstr(d.t)}</small></div></div>
  <p><b>${isInv ? t("ক্রেতা", "Bill to") : "Supplier"}:</b> ${esc(L(who))}${who.phone ? " · " + esc(who.phone) : ""} · <b>${t("গুদাম", "Warehouse")}:</b> ${esc(L(W(d.wh)))}${isPo ? ` · <b>${t("আসার কথা", "ETA")}:</b> ${dstr(d.eta)}` : ""}</p>
  <table class="tbl sm"><thead><tr><th>#</th><th>${t("পণ্য", "Item")}</th><th class="r">${t("পরিমাণ", "Qty")}</th>${isPo ? `<th class="r">${t("এসেছে", "Received")}</th>` : ""}${!isInv && k === "grn" ? `<th>${t("মেয়াদ", "Expiry")}</th>` : ""}<th class="r">${t("দর", "Rate")}</th><th class="r">${t("মোট", "Amount")}</th></tr></thead><tbody>${d.lines.map((l, i) => `<tr><td>${N(i + 1)}</td><td>${esc(pn(P(l.pid)))} <small class="mono">${P(l.pid).sku}</small></td><td class="r mono">${N(l.qty)} ${esc(L(U(P(l.pid).unit)))}</td>${isPo ? `<td class="r mono">${N(l.recv || 0)}</td>` : ""}${k === "grn" ? `<td>${l.exp ? dstr(l.exp) : "—"}</td>` : ""}<td class="r mono">${TK(isInv ? l.price : l.cost)}</td><td class="r mono">${TK(l.qty * (isInv ? l.price : l.cost))}</td></tr>`).join("")}</tbody></table>
  <div class="dsum">${isInv && d.disc ? `<span>${t("উপমোট", "Subtotal")}</span><b>${TK(sub)}</b><span>${t("ছাড়", "Discount")}</span><b>−${TK(d.disc)}</b>` : ""}${isInv && d.vat ? `<span>VAT</span><b>${TK(d.vat)}</b>` : ""}<span>${t("মোট", "Total")}</span><b class="big">${TK(isPo ? sub : d.total)}</b>${!isPo ? `<span>${t("পরিশোধ", "Paid")}</span><b>${TK(d.paid)}</b><span>${t("বাকি", "Due")}</span><b class="${d.total - d.paid > 0 ? "neg" : ""}">${TK(d.total - d.paid)}</b>` : ""}</div>
  ${isInv ? `<p class="center muted">${esc(DB.settings.invNote)}</p>` : ""}<p class="center tiny">Designed &amp; developed by www.banglaai.io</p></div>
  <div class="dbar">${isPo && (d.status === "draft") ? `<button class="btn line" data-poact="place:${d.id}">📤 ${t("অর্ডার দিন", "Place order")}</button>` : ""}${isPo && (d.status === "ordered" || d.status === "partial") && can("po") ? `<button class="btn line" data-poact="cancel:${d.id}">${t("বাতিল", "Cancel PO")}</button><button class="btn acc" data-poact="recv:${d.id}">📥 ${t("মাল গ্রহণ করুন", "Receive goods")}</button>` : ""}${isPo && who.phone ? `<a class="btn line" target="_blank" rel="noopener" href="https://wa.me/88${who.phone}?text=${encodeURIComponent(`${DB.settings.biz} — PO ${d.id}\n` + d.lines.map(l => `• ${P(l.pid).bn} × ${l.qty}`).join("\n") + `\nআসার তারিখ: ${dstr(d.eta)}`)}">💬 WhatsApp</a>` : ""}<button class="btn ${isPo && d.status !== "received" ? "line" : "acc"}" id="dprint">🖨️ Print</button></div>`, true);
  $("#dprint").addEventListener("click", () => { document.body.classList.add("printdoc"); print(); setTimeout(() => document.body.classList.remove("printdoc"), 500); });
}
function poAct(v) { const [a, id] = v.split(":"), o = DB.pos.find(x => x.id === id);
  if (a === "place") { o.status = "ordered"; act(t(`PO ${id} অর্ডার দেওয়া হয়েছে`, `PO ${id} placed`)); return done(t("অর্ডার দেওয়া হয়েছে ✓", "Order placed ✓")); }
  if (a === "cancel") { if (!confirm(t("PO বাতিল করবেন?", "Cancel this PO?"))) return; o.status = "cancel"; act(t(`PO ${id} বাতিল`, `PO ${id} cancelled`)); return done(t("বাতিল হয়েছে", "Cancelled")); }
  if (a === "recv") { closeDlg(); FORMS.in({ sup: o.sup, wh: o.wh, po: o.id, lines: o.lines.filter(l => l.qty > (l.recv || 0)).map(l => ({ pid: l.pid, qty: l.qty - (l.recv || 0), cost: l.cost, exp: P(l.pid).shelf ? now() + P(l.pid).shelf * DAY : 0 })) }); }
}

// ---------- CSV ----------
function exportCsv(k) {
  if (k === "exps") return csv("udyog-expenses", [["No.", "Date", "Category", "Amount", "Method", "Note", "By"]].concat(DB.exps.slice().reverse().map(e => [e.id, new Date(e.t).toISOString(), XC(e.cat).en, e.amount, e.method, e.note, e.user])));
  if (k === "customers") return csv("udyog-customers", [["ID", "Name", "Phone", "Type", "Orders", "Total spent", "Due", "Points", "Since"]].concat(DB.customers.filter(c => !c.walk).map(c => { const ss = DB.sales.filter(s => s.cus === c.id); return [c.id, c.en, c.phone, c.type, ss.length, ss.reduce((a, s) => a + s.total, 0), c.due, c.pts || 0, c.since ? iso(c.since) : ""]; })));
  if (k === "products") return csv("udyog-products", [["SKU", "Barcode", "Name (BN)", "Name (EN)", "Category", "Unit", "Cost", "Price", "Reorder"].concat(DB.warehouses.map(w => w.short.en)).concat(["Total", "Value"])].concat(DB.products.map(p => [p.sku, p.barcode, p.bn, p.en, C(p.cat).en, U(p.unit).en, Math.round(avgCost(p.id)), p.price, p.reorder].concat(DB.warehouses.map(w => stock(p.id, w.id))).concat([stock(p.id), Math.round(stockVal(p.id))]))));
  if (k === "moves") return csv("udyog-movements", [["Date", "SKU", "Product", "Type", "Warehouse", "Qty", "Ref", "By"]].concat(DB.moves.slice().reverse().map(m => [new Date(m.t).toISOString(), P(m.pid).sku, P(m.pid).en, (MT[m.type] || [m.type, m.type])[1], W(m.wh).short.en, m.qty, m.ref, m.user])));
  if (k === "sales") return csv("udyog-sales", [["Invoice", "Date", "Customer", "Channel", "Location", "Items", "Total", "Paid", "Due", "COGS", "Method"]].concat(DB.sales.slice().reverse().map(s => [s.id, new Date(s.t).toISOString(), custOf(s).en, s.ch, W(s.wh).short.en, s.lines.length, s.total, s.paid, s.total - s.paid, Math.round(s.cogs), s.method])));
  if (k === "expiry") return csv("udyog-expiry", [["SKU", "Product", "Warehouse", "Qty", "Cost", "Expiry", "Days left"]].concat(DB.batches.filter(b => b.exp).sort((a, b) => a.exp - b.exp).map(b => [P(b.pid).sku, P(b.pid).en, W(b.wh).short.en, b.qty, b.cost, iso(b.exp), Math.ceil((b.exp - now()) / DAY)])));
  if (k === "report") { const R = repData(); return csv("udyog-report-products", [["SKU", "Product", "Stock", "Value", "Units sold 90d", "Revenue 90d", "COGS 90d", "Profit 90d", "Units sold 30d", "Days of stock", "Turnover", "Last sale"]].concat(R.map(r => [r.p.sku, r.p.en, r.stock, Math.round(r.val), r.q90, r.rev, Math.round(r.cogs), Math.round(r.gp), r.q30, r.dos === Infinity ? "" : Math.round(r.dos), r.turn.toFixed(2), r.lastSale ? iso(r.lastSale) : ""]))); }
}
function importCsv(e) { const f = e.target.files[0]; if (!f) return; f.text().then(s => { const rows = s.replace(/^﻿/, "").split(/\r?\n/).filter(Boolean).map(r => r.split(",").map(x => x.replace(/^"|"$/g, "").trim())); const h = rows.shift().map(x => x.toLowerCase()); let add = 0, upd = 0;
  const ix = n => h.findIndex(x => x.includes(n)); const iS = ix("sku"), iB = ix("name (bn)") >= 0 ? ix("name (bn)") : ix("name"), iE = ix("name (en)"), iC = ix("cost"), iP = ix("price"), iR = ix("reorder"), iQ = ix("qty");
  if (iS < 0 || iB < 0) return toast(t("CSV-তে অন্তত SKU আর Name কলাম লাগবে", "CSV needs at least SKU and Name columns"));
  rows.forEach(r => { const sku = (r[iS] || "").toUpperCase(); if (!sku) return; let p = DB.products.find(x => x.sku === sku); const o = { bn: r[iB], en: iE >= 0 ? r[iE] : r[iB] }; if (iC >= 0 && +r[iC]) o.cost = +r[iC]; if (iP >= 0 && +r[iP]) o.price = +r[iP]; if (iR >= 0 && r[iR] !== "") o.reorder = +r[iR];
    if (p) { Object.assign(p, o); upd++; } else { p = Object.assign({ id: "P" + String(DB.products.length + 1).padStart(3, "0"), sku, cat: DB.cats[0].id, unit: "pcs", cost: 0, price: 0, reorder: 10, sup: DB.suppliers[0].id, shelf: 0, kw: "", emo: "📦", img: "", pop: 3, barcode: ean("200" + String(1000 + DB.products.length).padStart(9, "0")), active: true }, o); DB.products.push(p); add++; const q = iQ >= 0 ? +r[iQ] : 0; if (q > 0) { addBatch(p.id, "W1", q, p.cost, 0, "IMPORT"); mv({ type: "open", pid: p.id, wh: "W1", qty: q, cost: p.cost, ref: "IMPORT" }); } } });
  act(t(`CSV import: নতুন ${bnd(add)}, বদল ${bnd(upd)}`, `CSV import: ${add} new, ${upd} updated`)); save(); rerender(); toast(t(`নতুন ${bnd(add)}টা, বদলানো ${bnd(upd)}টা পণ্য`, `${add} added, ${upd} updated`)); }); }

// ---------- global events & start ----------
document.addEventListener("click", e => {
  const c = s => e.target.closest(s);
  let x;
  if ((x = c("[data-form]"))) { e.preventDefault(); const f = x.dataset.form; if (f === "ret") return FORMS.ret(x.dataset.id); if (f === "party") return FORMS.party(x.dataset.id); if (f === "count" && x.dataset.id) return FORMS.count(x.dataset.id); return FORMS[f](x.dataset.id); }
  if ((x = c("[data-open]"))) return productCard(x.dataset.open);
  if ((x = c("[data-doc]"))) return viewDoc(x.dataset.doc);
  if ((x = c("[data-pv]"))) { S.pv = x.dataset.pv; localStorage.setItem("udyog-pv", S.pv); return route(); }
  if ((x = c("[data-range]"))) { S.range = +x.dataset.range; return route(); }
  if ((x = c("[data-rt]"))) { S.q.rt = x.dataset.rt; return route(); }
  if ((x = c("[data-csv]"))) return exportCsv(x.dataset.csv);
  if ((x = c("[data-pay]"))) return payForm(x.dataset.pay);
  if ((x = c("[data-reorder]"))) { closeDlg(); return reorderAll(); }
  if ((x = c("[data-poact]"))) return poAct(x.dataset.poact);
  if ((x = c("[data-addset]"))) return addSet(x.dataset.addset);
  if ((x = c("[data-expout]"))) return expOut(x.dataset.expout);
  if ((x = c("[data-label]"))) { S.q.lab = { [x.dataset.label]: 10 }; closeDlg(); location.hash = "barcode"; return; }
  if ((x = c("[data-su]"))) { S.user = DB.users.find(u => u.id === x.dataset.su); localStorage.setItem(SKEY, S.user.id); act(t("User বদলেছেন", "Switched user")); save(); rerender(); return toast(t(`এখন ${uname(S.user)} (${ROLES[S.user.role][0]})`, `Now ${uname(S.user)} (${ROLES[S.user.role][1]})`)); }
  if (c("#logout")) { localStorage.removeItem(SKEY); S.user = null; location.hash = ""; return login(); }
  if (c("#theme")) { localStorage.setItem("udyog-theme", THEME() === "dark" ? "light" : "dark"); applyTheme(); return rerender(); }
  if (c("#lang")) { S.lang = S.lang === "en" ? "bn" : "en"; localStorage.setItem(LKEY, S.lang); return rerender(); }
  if (c("#sopen")) return palette();
  if (c("#burger")) { const o = !document.body.classList.contains("drawer"); document.body.classList.toggle("drawer", o); $("#scrim").hidden = !o; $("#burger").setAttribute("aria-expanded", o); return; }
  if (c("#scrim")) { document.body.classList.remove("drawer"); $("#scrim").hidden = true; return; }
  const pop = (b, p) => { const o = $(p).hidden; $$(".npan").forEach(n => n.hidden = true); $$("#bell,#ubtn").forEach(n => n.setAttribute("aria-expanded", "false")); $(p).hidden = !o; $(b).setAttribute("aria-expanded", o); };
  if (c("#bell")) return pop("#bell", "#npan"); if (c("#ubtn")) return pop("#ubtn", "#upan");
  if (!c(".npan")) $$(".npan").forEach(n => n.hidden = true);
  if (c(".npan a")) $$(".npan").forEach(n => n.hidden = true);
});
document.addEventListener("keydown", e => {
  if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === "k" && S.user) { e.preventDefault(); palette(); }
  if (e.key === "Enter" && e.target.matches("tr[data-open],tr[data-doc],tr[data-cus],li[data-doc]")) e.target.click();
  if (e.key === "Escape") $$(".npan").forEach(n => n.hidden = true);
});
window.addEventListener("hashchange", () => { if (S.user) route(); });
function load() { try { DB = JSON.parse(localStorage.getItem(KEY)); } catch (e) { DB = null; } if (!DB || DB.v !== 1) { seed(); save(); } }
function start() { shell(); route(); }
