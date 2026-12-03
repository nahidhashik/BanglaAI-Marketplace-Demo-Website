"""F-commerce shop-এর search: বাংলা + Banglish + English।
- Header-এর search বোতাম shop.html#q=… তে যায় (sessionStorage-এর ওপর ভরসা নেই — file:// আর কিছু browser-এ page বদলালে হারায়)।
- প্রতিটা card-এ data-s: বাংলা নাম, কোড, English নাম (i18n dict থেকে), Banglish শব্দ (KW), ক্যাটাগরির শব্দ (CATKW)।
- JS-এ fold(): ছোট হাতের, বাংলা সংখ্যা → 0-9, ী→ি ূ→ু, sh→s, ee→i, z→j … যাতে "sari/saree/shari", "punjabi/panjabi" মেলে।
ব্যবহার: patch(path_to_build.py, KW, CATKW)
"""
import json, pathlib

FOLD_JS = r'''
const FOLD = s => { s = String(s || "").toLowerCase().replace(/[০-৯]/g, d => "০১২৩৪৫৬৭৮৯".indexOf(d)).replace(/ী/g, "ি").replace(/ূ/g, "ু").replace(/ৎ/g, "ত").replace(/য়/g, "য");
  [["sh", "s"], ["ph", "f"], ["bh", "b"], ["dh", "d"], ["th", "t"], ["kh", "k"], ["gh", "g"], ["ch", "c"], ["jh", "j"], ["ck", "k"], ["ee", "i"], ["oo", "u"], ["aa", "a"], ["ou", "o"], ["z", "j"], ["w", "o"], ["y", "i"], ["v", "b"], ["q", "k"]].forEach(([a, b]) => { s = s.split(a).join(b); });
  return s.replace(/([a-z])\1+/g, "$1").replace(/[^a-z0-9ঀ-৿]+/g, ""); };
const QTOK = q => String(q || "").split(/[\s,]+/).map(FOLD).filter(Boolean);
'''

def patch(path, KW, CATKW):
    p = pathlib.Path(path); s = p.read_text(encoding="utf-8")
    def R(a, b):
        nonlocal s
        assert a in s, a[:90]
        s = s.replace(a, b, 1)
    # ১) Python: search index + card-এ data-s
    import re as _re
    if "SKW = " in s:
        s = _re.sub(r"^SKW = .*$", lambda m: "SKW = " + json.dumps(KW, ensure_ascii=False), s, count=1, flags=_re.M)
        s = _re.sub(r"^SCAT = .*$", lambda m: "SCAT = " + json.dumps(CATKW, ensure_ascii=False), s, count=1, flags=_re.M)
    else:
      R("def card(p, lazy=True):", '''SKW = ''' + json.dumps(KW, ensure_ascii=False) + '''
SCAT = ''' + json.dumps(CATKW, ensure_ascii=False) + '''
_ENP = SRC / "i18n.en.json"
_EN = json.loads(_ENP.read_text(encoding="utf-8")) if _ENP.exists() else {}
def sidx(p):
    parts = [p["n"], p["code"], _EN.get(p["n"], ""), SKW.get(p["id"], ""), CN.get(p["cat"], ""), _EN.get(CN.get(p["cat"], ""), ""), SCAT.get(p["cat"], "")]
    return html.escape(" ".join(x for x in parts if x).lower())
def card(p, lazy=True):''')
    if 'data-s="{sidx(p)}"' not in s:
      R('''data-name="{html.escape(p["n"].lower() + " " + p["code"].lower())}">''', '''data-name="{html.escape(p["n"].lower() + " " + p["code"].lower())}" data-s="{sidx(p)}">''')
    if "FOLD = s =>" in s:
        p.write_text(s, encoding="utf-8"); return
    # ২) header search → shop.html#q=
    i = s.index('document.querySelectorAll("[data-search]").forEach(')
    j = s.index("\n", i)
    pre = s[s.rfind("\n", 0, i) + 1:i]
    s = s[:i] + '''document.querySelectorAll("[data-search]").forEach(f => f.addEventListener("submit", e => { e.preventDefault(); const v = f.querySelector("input").value.trim(); try { sessionStorage.setItem("PFX-q", v); } catch (x) {} const u = "shop.html" + (v ? "#q=" + encodeURIComponent(v) : ""); if (/shop\\.html$/.test(location.pathname) && v) { location.hash = "q=" + encodeURIComponent(v); } else location.href = u; }));''' + s[j:]
    # ৩) shop JS: fold দিয়ে মেলানো, #q= পড়া
    R('''(function(){ const $ = id => document.getElementById(id), g = $("pgrid"), cards = [...g.querySelectorAll(".pc")];''',
      FOLD_JS + '''(function(){ const $ = id => document.getElementById(id), g = $("pgrid"), cards = [...g.querySelectorAll(".pc")];
  const IX = new Map(cards.map(c => [c, FOLD((c.dataset.s || c.dataset.name || "") + " " + c.textContent)]));''')
    R('''const h = location.hash.slice(1); if (h.startsWith("cat-")) cat = h.slice(4);''',
      '''const h = location.hash.slice(1); if (h.startsWith("q=")) { try { q = decodeURIComponent(h.slice(2)); } catch (e) { q = h.slice(2); } } if (h.startsWith("cat-")) cat = h.slice(4);''')
    R('''function run(){ let n = 0; const ql = q.toLowerCase();''', '''function run(){ let n = 0; const qt = QTOK(q);''')
    R('''(!ql || c.dataset.name.includes(ql) || c.textContent.toLowerCase().includes(ql))''',
      '''(!qt.length || qt.every(t => (IX.get(c) || FOLD((c.dataset.s || c.dataset.name || "") + " " + c.textContent)).includes(t)))''')
    R('''window.addEventListener("hashchange", () => { const h = location.hash.slice(1);''',
      '''window.addEventListener("hashchange", () => { const h = location.hash.slice(1); if (h.startsWith("q=")) { try { q = decodeURIComponent(h.slice(2)); } catch (e) { q = h.slice(2); } $("q").value = q; cat = "all"; run(); window.scrollTo({ top: 0 }); }''')
    pfx = "nokshighor" if "nokshighor-q" in s else ("rongila" if "rongila-q" in s else "shop")
    s = s.replace("PFX-q", pfx + "-q")
    p.write_text(s, encoding="utf-8")

NOKSHI_KW = {
 "boishakhi": "boishakhi baishakhi boishakh pohela boishakh lal sada red white taat tant tater handloom cotton suti",
 "jamdani": "jamdani jamdhani dhakai off white offwhite sada",
 "katan": "katan kaatan maroon meroon benarasi benaroshi zari",
 "silk": "holud halud yellow rajshahi silk",
 "psky": "akashi akasi sky blue suti cotton kurta",
 "pteal": "teal green embroidery embroidered kurta",
 "pwhite": "sada white boishakhi baishakhi lal suta red kurta",
 "choker": "choker oxidised oxidized jhumka jumka earring necklace mala",
 "terracotta": "terracotta terakota pora mati clay mala necklace earring dul",
 "churi": "churi chudi bangle bangles lal sada red white shakha pola",
 "kantha": "nakshi nokshi kantha katha cushion kushon cover",
 "pakha": "hatpakha hat pakha pakha hand fan talpata palm"}
NOKSHI_CAT = {"saree": "sari saree shari sharee", "panjabi": "panjabi punjabi panjabee", "jewel": "gohona gayna gahona jewellery jewelry jewel", "life": "jibondhara jibon dhara lifestyle life home decor"}
RONGILA_KW = {
 "jamdani": "jamdani jamdhani dhakai nil neel blue", "halfsilk": "half silk halfsilk eid magenta", "tangail": "tangail tangail suti cotton green",
 "pcream": "embroidery embroidered cream krim kurta", "pnavy": "suti cotton navy nebi kurta", "psilk": "eid silk maroon meroon kurta",
 "kblock": "block print indigo blue", "kchikan": "chikan chikonkari chikankari white sada", "threepiece": "three piece 3 piece thri pis salwar kameez maroon",
 "necklace": "necklace neklace bridal rupali silver set mala", "jhumka": "jhumka jumka oxidised oxidized earring dul", "churi": "churi chudi kacher glass bangle bangles"}
RONGILA_CAT = {"saree": "sari saree shari sharee", "panjabi": "panjabi punjabi panjabee", "kurti": "kurti kurta three piece", "jewel": "gohona gayna gahona jewellery jewelry jewel"}

if __name__ == "__main__":
    ROOT = pathlib.Path(__file__).resolve().parents[2]
    patch(ROOT / "demos" / "rongila-fcommerce" / "src" / "build.py", RONGILA_KW, RONGILA_CAT)
    print("rongila search ok")
