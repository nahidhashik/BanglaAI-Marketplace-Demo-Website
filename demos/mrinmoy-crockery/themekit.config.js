// ThemeKit config — Mrinmoy। brand = গাঢ় সবুজ (header bar, button, footer), accent = মাটির রঙ (offer, badge, highlight)।
window.THEMEKIT = {
  site: "mrinmoy-crockery",
  demo: "Mrinmoy (Crockery E-commerce)",
  brand: { names: ["Mrinmoy"] },
  presets: [
    { name: "আসল", base: true, sw: ["#1F3B2D", "#A85A22"] },
    { name: "নেভি", brand: "#14213D", accent: "#C8873A" },
    { name: "চারকোল", brand: "#26231F", accent: "#C25B3A" },
    { name: "বেগুনি", brand: "#3B2346", accent: "#C07A4A" },
    { name: "টিল", brand: "#0F3D3E", accent: "#D08C43" },
    { name: "ওয়াইন", brand: "#4A1C24", accent: "#B98A3E" }
  ],
  custom: true,
  map: (brand, accent, U) => {
    const g = U.shade(brand, 18, 50), c = U.readable(U.shade(accent, 42, 62), "#FFFFFF", 4.6);
    return {
      "--green": g, "--green2": U.shade(brand, 28, 45), "--on-green": U.textOn(g),
      "--clay": c, "--clay-text": U.readable(U.shade(accent, 36, 65), "#F6F1E9", 4.8), "--clay-soft": U.shade(accent, 92, 50)
    };
  }
};
