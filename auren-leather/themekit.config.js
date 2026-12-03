// ThemeKit config — AUREN। brand = প্রায় কালো (বোতাম, topbar, footer), accent = caramel চামড়ার রং (offer, highlight)।
window.THEMEKIT = {
  site: "auren-leather",
  demo: "AUREN (Premium Leather E-commerce)",
  brand: { names: ["AUREN"] },
  presets: [
    { name: "আসল", base: true, sw: ["#2B2A28", "#8A5530"] },
    { name: "নেভি", brand: "#15213A", accent: "#B07A45" },
    { name: "অলিভ", brand: "#2F3324", accent: "#A9743F" },
    { name: "বারগান্ডি", brand: "#3E1820", accent: "#B58A57" },
    { name: "চকলেট", brand: "#3A2418", accent: "#C08A55" },
    { name: "স্লেট", brand: "#1F2A33", accent: "#9C6A43" }
  ],
  custom: true,
  map: (brand, accent, U) => {
    const g = U.shade(brand, 12, 40), c = U.readable(U.shade(accent, 36, 55), "#FFFFFF", 4.6);
    return {
      "--green": g, "--ink": g, "--green2": U.shade(brand, 24, 40), "--on-green": U.textOn(g), "--char": U.shade(brand, 16, 30),
      "--clay": c, "--clay-text": U.readable(U.shade(accent, 32, 60), "#EAE4DC", 4.8), "--clay-soft": U.shade(accent, 93, 40)
    };
  }
};
