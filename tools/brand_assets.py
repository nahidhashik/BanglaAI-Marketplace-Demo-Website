#!/usr/bin/env python3
"""
প্রতিটা demo-র brand asset বানায়/বসায় (বারবার চালালেও ঠিক থাকে):
  - demos/<নাম>/logo.svg       : mark + নাম (client-কে দেওয়ার মতো)
  - demos/<নাম>/logo-mark.svg  : শুধু mark
  - <link rel="icon">           : mark দিয়ে বানানো SVG favicon (inline data URI)
  - header/footer-এর .mk        : নতুন mark (যেসব demo-তে .mk আছে)
  - data-brand-name / data-brand-logo : ThemeKit-এর "আপনার brand" ফিচারের target

নতুন demo যোগ করলে নিচের BRANDS-এ একটা entry দিন, তারপর:  python3 tools/brand_assets.py
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# mark: 24x24 viewBox, stroke = currentColor (header-এ রঙ CSS থেকে আসে)
BRANDS = {
  "classghor-learning": dict(name="ক্লাসঘর", tag="Recorded Classes", bg="#CF4410", fg="#FFFFFF",
    mark='<rect x="3" y="4" width="18" height="13" rx="2"/><path d="M10 8.5v5l4-2.5z"/><path d="M8 21h8"/>'),
  "nokshighor-fcommerce": dict(name="নকশিঘর", tag="F-Commerce", bg="#1F6E6E", fg="#FFFFFF",
    mark='<path d="M12 4c2 3 2 7 0 10-2-3-2-7 0-10z"/><path d="M4 10c3.6.2 6.6 1.8 8 5-1.6 2.6-5 2.8-8 1.6"/><path d="M20 10c-3.6.2-6.6 1.8-8 5 1.6 2.6 5 2.8 8 1.6"/><path d="M7 20h10"/>'),
  "rongila-fcommerce": dict(name="রঙিলা", tag="F-Commerce", bg="#0C6F73", fg="#FFFFFF",
    mark='<path d="M7 20V5h6a4 4 0 0 1 0 8H7"/><path d="M12 13l5 7"/>'),
  "auren-leather": dict(name="AUREN", tag="Premium Leather", bg="#2B2A28", fg="#E6C3A2",
    mark='<path d="M6 19 12 5l6 14"/><path d="M8.6 13.5h6.8"/>'),
  "kaaru-leather": dict(name="Kaaru", tag="Leather Atelier", bg="#1B1917", fg="#E6C3A2",
    mark='<path d="M5 9h14l-1.2 10.2a1.5 1.5 0 0 1-1.5 1.3H7.7a1.5 1.5 0 0 1-1.5-1.3z"/><path d="M8.5 9V7.5a3.5 3.5 0 0 1 7 0V9"/><path d="M9.5 13.5c1.6 1 3.4 1 5 0"/>'),
  "mrinmoy-crockery": dict(name="Mrinmoy", tag="Handmade Crockery", bg="#1F3B2D", fg="#F3D9BF",
    mark='<path d="M9 3.8h6"/><path d="M10 3.8v2.6C6.6 7.7 5 10.3 5 13.4a7 7 0 0 0 14 0c0-3.1-1.6-5.7-5-7V3.8"/><path d="M5.6 11.6h12.8"/><path d="M6.2 15.6h11.6"/>'),
  "prosar-consulting": dict(name="Prosar Consulting", tag="Smart Business Growth", bg="#1F4FE0", fg="#FFFFFF",
    mark='<path d="M4 18l5-5 4 3 7-8"/><path d="M15 8h5v5"/>'),
  "sarathi-consulting": dict(name="Sarathi Advisory", tag="Business Consulting", bg="#4A1426", fg="#D4AF6A",
    mark='<path d="M5 18l7-12 7 12"/><path d="M8.5 13h7"/>'),
  "toastiwala-sandwich": dict(name="Toastiwala", tag="Sandwich · Toast · Café", bg="#FFC21A", fg="#2A2108",
    mark='<path d="M4 19L12 5l8 14z"/><path d="M6.5 15h11"/><path d="M8.5 11.5h7"/>'),
  "bitebari-restaurant": dict(name="BiteBari", tag="Burger · Pizza · Chicken", bg="#7A0F0B", fg="#FFB81C",
    mark='<path d="M4.5 11a7.5 5.5 0 0 1 15 0z"/><path d="M3.5 13.5h17"/><path d="M4.5 16h15a2.5 2.5 0 0 1-2.5 3h-10a2.5 2.5 0 0 1-2.5-3z"/><path d="M9 8.2h.01M12 7.2h.01M15 8.2h.01"/>'),
  "modhubon-fcommerce": dict(name="মধুবন", tag="খাঁটি চাকের মধু", bg="#163A24", fg="#F8C95A",
    mark='<path d="M12 2.5l8.2 4.75v9.5L12 21.5l-8.2-4.75v-9.5z"/><path d="M12 7.2c1.9 2.6 3 4.3 3 5.8a3 3 0 0 1-6 0c0-1.5 1.1-3.2 3-5.8z"/>'),
  "arogya-clinic": dict(name="আরোগ্য", tag="স্পেশালাইজড ক্লিনিক", bg="#0F1F5C", fg="#FFFFFF",
    mark='<path d="M12 20.5s-7.5-4.6-7.5-10.2A4.3 4.3 0 0 1 12 7.6a4.3 4.3 0 0 1 7.5 2.7c0 5.6-7.5 10.2-7.5 10.2z"/><path d="M12 10.3v5.2M9.4 12.9h5.2"/>'),
  "labonno-beauty": dict(name="লাবণ্য", tag="BEAUTY LOUNGE", bg="#2E0F27", fg="#E8C3A8",
    mark='<path d="M12 20.5c-4.2-2.4-6.5-5.6-6.5-9.2 2.2 0 4.8 1.1 6.5 3.2 1.7-2.1 4.3-3.2 6.5-3.2 0 3.6-2.3 6.8-6.5 9.2z"/><path d="M12 14.5c-1.7-2.2-2.2-4.8-1.1-8.5 1.1 1 1.7 2.1 2.1 3.2.4-1.1 1-2.2 2.1-3.2"/><path d="M12 14.5c1.1-1.6 1.6-3.4 1.4-5.3"/>'),
  "fixflow-plumbing": dict(name="FixFlow", tag="Plumbing Experts", bg="#06302F", fg="#FFC233",
    mark='<path d="M12 3c3.4 4.4 5.5 7.6 5.5 10.4a5.5 5.5 0 0 1-11 0C6.5 10.6 8.6 7.4 12 3z"/><path d="M9 14.2c.8 1.3 1.9 2 3.4 2.1"/>'),
  "tripnest-travel": dict(name="TripNest", tag="Travel & Tours", bg="#2A1446", fg="#FF8E5E",
    mark='<path d="M3.5 15.5c2.4 3 5.3 4.5 8.5 4.5s6.1-1.5 8.5-4.5"/><path d="M6 15.5c1.8 1.8 3.8 2.6 6 2.6s4.2-.8 6-2.6"/><path d="M5 9.5l13-5-3.6 9-2.9-3.3z"/><path d="M11.5 10.2l6.5-5.7"/>'),
  "brightnest-cleaning": dict(name="BrightNest", tag="Cleaning Services", bg="#4F46E5", fg="#FFDD3C",
    mark='<path d="M3.5 11.5L12 4.5l8.5 7"/><path d="M5.5 10v9.5h13V10"/><path d="M12 11.2l.9 2.3 2.3.9-2.3.9-.9 2.3-.9-2.3-2.3-.9 2.3-.9z"/>'),
  "nexora-agency": dict(name="Nexora", tag="Digital Agency", bg="#0E0F0C", fg="#C6F432",
    mark='<path d="M7 17V7l10 10V7"/><ellipse cx="12" cy="12" rx="10" ry="4.2" transform="rotate(-25 12 12)"/>'),
  "rydora-car-rental": dict(name="Rydora", tag="Car Rental", bg="#111318", fg="#FB3B64",
    mark='<circle cx="12" cy="12" r="8.5"/><circle cx="12" cy="12" r="2.2"/><path d="M12 3.5v6.3M4.6 16.2l5.5-3.2M19.4 16.2l-5.5-3.2"/>'),
  "reelora-streaming": dict(name="Reelora", tag="Movies & Series", bg="#08070D", fg="#FF2E88",
    mark='<circle cx="12" cy="12" r="9"/><path d="M10 8.6v6.8l5.6-3.4z"/><circle cx="12" cy="4.9" r=".9"/><circle cx="12" cy="19.1" r=".9"/><circle cx="4.9" cy="12" r=".9"/><circle cx="19.1" cy="12" r=".9"/>'),
  "haventa-real-estate": dict(name="Haventa", tag="Builders & Real Estate", bg="#1F4D3A", fg="#F2C9A8",
    mark='<path d="M3.5 11L12 4l8.5 7"/><path d="M6 9.5v10h12v-10"/><path d="M12 19.5v-4.5c0-2.2 1.4-3.6 3.4-3.9-.2 2.2-1.4 3.6-3.4 3.9"/>'),
  "claude-masterclass": dict(name="BanglaAI", tag="Claude মাস্টারক্লাস", bg="#0B1533", fg="#FF8A1F",
    mark='<rect x="3" y="5" width="18" height="14" rx="4"/><path d="M10.2 9.2v5.6l4.6-2.8z"/>'),
}

def mark_svg(b, size=24, color="currentColor", sw=1.8):
    return (f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="{color}" '
            f'stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{b["mark"]}</svg>')

def favicon_uri(b):
    svg = (f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'><rect width='32' height='32' rx='8' fill='{b['bg']}'/>"
           f"<g transform='translate(4 4)' fill='none' stroke='{b['fg']}' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'>{b['mark'].replace(chr(34), chr(39))}</g></svg>")
    return "data:image/svg+xml," + svg.replace("<", "%3C").replace(">", "%3E").replace("#", "%23")

def logo_files(d, b):
    esc = lambda t: t.replace('&', '&amp;').replace('<', '&lt;')
    folder = ROOT / "demos" / d
    m = b["mark"]
    (folder / "logo-mark.svg").write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 96 96"><rect width="96" height="96" rx="24" fill="{b["bg"]}"/>'
        f'<g transform="translate(18 18) scale(2.5)" fill="none" stroke="{b["fg"]}" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">{m}</g></svg>\n', encoding="utf-8")
    (folder / "logo.svg").write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 420 110">'
        f'<rect x="7" y="7" width="96" height="96" rx="24" fill="{b["bg"]}"/>'
        f'<g transform="translate(25 25) scale(2.5)" fill="none" stroke="{b["fg"]}" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">{m}</g>'
        f'<text x="124" y="62" font-family="Hind Siliguri, Noto Sans Bengali, Segoe UI, sans-serif" font-size="44" font-weight="700" fill="{b["bg"]}">{esc(b["name"])}</text>'
        f'<text x="126" y="90" font-family="Hind Siliguri, Noto Sans Bengali, Segoe UI, sans-serif" font-size="18" font-weight="600" fill="#6B6B78" letter-spacing="1">{esc(b["tag"])}</text></svg>\n', encoding="utf-8")

# নামের অংশে data-brand-name বসানোর নিয়ম (একবারই প্রযোজ্য)
NAME_RULES = {
  "arogya-clinic": [('<span>আরোগ্য<small>', '<span><span data-brand-name>আরোগ্য</span><small>')],
  "brightnest-cleaning": [('<b>BrightNest</b>', '<b data-brand-name>BrightNest</b>')],
  "claude-masterclass": [('>Bangla<span>AI</span></a>', '><span data-brand-name>Bangla<span>AI</span></span></a>')],
  "fixflow-plumbing": [('<span>Fix<b>Flow</b></span>', '<span data-brand-name>Fix<b>Flow</b></span>'),
                       ('<span>Fix<b style="color:#7FE7D7">Flow</b></span>', '<span data-brand-name>Fix<b style="color:#7FE7D7">Flow</b></span>')],
  "haventa-real-estate": [('</span>HAVENTA</a>', '</span><span data-brand-name>HAVENTA</span></a>')],
  "labonno-beauty": [('<b>লাবণ্য</b>', '<b data-brand-name>লাবণ্য</b>')],
  "modhubon-fcommerce": [('</span>মধুবন</a>', '</span><span data-brand-name>মধুবন</span></a>')],
  "nexora-agency": [('</span>Nexora</a>', '</span><span data-brand-name>Nexora</span></a>')],
  "rydora-car-rental": [('</span>Rydora</a>', '</span><span data-brand-name>Rydora</span></a>')],
  "reelora-streaming": [('><b>REEL</b>ORA</a>', '><span data-brand-name><b>REEL</b>ORA</span></a>')],
  "tripnest-travel": [('>Trip<i>Nest</i></a>', '><span data-brand-name>Trip<i>Nest</i></span></a>')],
}

def main():
    for d, b in BRANDS.items():
        # multi-page site হলে folder-এর সব .html-এ logo + favicon (NAME_RULES শুধু index-এ)
        for p in sorted((ROOT / "demos" / d).glob("*.html")):
            s = p.read_text(encoding="utf-8")
            for old, new in (NAME_RULES.get(d, []) if p.name == "index.html" else []):
                if new not in s:
                    assert old in s, (d, old)
                    s = s.replace(old, new)
            # .mk-এর ভেতরের svg নতুন mark দিয়ে বদলানো (size আগেরটা রেখে)
            def repl_mk(m):
                size = re.search(r'width="(\d+)"', m.group(2))
                return m.group(1) + mark_svg(b, int(size.group(1)) if size else 24) + "</span>"
            s = re.sub(r'(<span class="mk"(?: data-brand-logo)?>)(<svg.*?</svg>)</span>', repl_mk, s, flags=re.S)
            s = s.replace('<span class="mk">', '<span class="mk" data-brand-logo>')
            link = f'<link rel="icon" href="{favicon_uri(b)}">'
            if 'rel="icon"' in s:
                s = re.sub(r'<link rel="icon"[^>]*>', lambda m: link, s, count=1)
            else:
                s = s.replace('<meta name="viewport"', link + '\n<meta name="viewport"', 1)
            p.write_text(s, encoding="utf-8")
        logo_files(d, b)
        print("brand ok:", d)

if __name__ == "__main__":
    main()
