// ThemeKit config — নকশিঘর। brand = teal (বোতাম, heading), accent = কমলা (search, CTA)।
window.THEMEKIT = {
  site: "nokshighor-fcommerce",
  demo: "নকশিঘর (F-commerce Shop)",
  brand: { names: ["নকশিঘর"] },
  presets: [
    { name: "আসল", base: true, sw: ["#1F6E6E", "#E2622B"] },
    { name: "বেগুনি", brand: "#5B2A86", accent: "#E0457B" },
    { name: "সবুজ", brand: "#1F6B3A", accent: "#E0A21B" },
    { name: "নেভি", brand: "#1E3A6E", accent: "#E8632A" },
    { name: "মেরুন", brand: "#7A1F2B", accent: "#D4A017" },
    { name: "কালো", brand: "#1F2326", accent: "#E8632A" }
  ],
  custom: true,
  map: (brand, accent, U) => {
    const g = U.shade(brand, 22, 40), c = U.readable(U.shade(accent, 50, 70), "#FFFFFF", 3.2);
    return {
      "--green": g, "--green2": U.shade(brand, 28, 45), "--on-green": U.textOn(g),
      "--clay": c, "--clay-text": U.readable(U.shade(accent, 38, 60), "#FAF5EC", 4.9), "--clay-soft": U.shade(accent, 94, 50)
    };
  }
};
