// ThemeKit config — Sarathi Advisory। brand = গাঢ় corporate রঙ (hero, dark section, button), accent = gold highlight।
window.THEMEKIT = {
  site: "sarathi-advisory",
  demo: "Sarathi Advisory (Business Consulting)",
  brand: { names: ["Sarathi Advisory"] },
  presets: [
    { name: "আসল", base: true, sw: ["#4A1426", "#D4AF6A"] },
    { name: "নেভি", brand: "#0F2747", accent: "#E0A93B" },
    { name: "এমারেল্ড", brand: "#0E3B2E", accent: "#D9B45A" },
    { name: "চারকোল", brand: "#1F2328", accent: "#3BA7D9" },
    { name: "রয়্যাল", brand: "#2A1B5C", accent: "#F2C14E" },
    { name: "টিল", brand: "#0B3C49", accent: "#F28C38" }
  ],
  custom: true,
  map: (brand, accent, U) => {
    const wine = U.shade(brand, 18, 60), ivory = U.shade(accent, 97, 50);
    return {
      "--wine": wine, "--wine2": U.shade(brand, 28, 55),
      "--gold": accent, "--gold2": U.light(accent, 75), "--on-gold": U.textOn(accent),
      "--gold-text": U.readable(accent, wine, 5),
      "--accent-text": U.readable(U.shade(brand, 32, 60), ivory, 5),
      "--ivory": ivory, "--ivory2": U.shade(accent, 92, 45), "--line": U.shade(accent, 88, 35)
    };
  }
};
