// ThemeKit config — starter template। নতুন demo-তে presets আর map বদলান।
window.THEMEKIT = {
  presets: [
    { name: "আসল", base: true, sw: ["#14213D", "#F0A500"] },
    { name: "সবুজ", brand: "#0F3D2E", accent: "#F2B63D" },
    { name: "মেরুন", brand: "#4A0F1C", accent: "#E8A33D" },
    { name: "রয়্যাল", brand: "#1B2A6B", accent: "#FF7A59" },
    { name: "টিল", brand: "#0B3B3F", accent: "#FFB347" },
    { name: "প্লাম", brand: "#3A1236", accent: "#E9809F" }
  ],
  custom: true,
  // brand = মূল (গাঢ়) রঙ, accent = হাইলাইট রঙ → page-এর সব CSS variable
  map: (brand, accent, U) => {
    const soft = U.shade(brand, 97, 40);
    return {
      "--dark": U.shade(brand, 15, 70), "--dark2": U.shade(brand, 24, 65),
      "--accent": accent, "--accent2": U.light(accent, 75),
      "--accent-text": U.readable(accent, soft, 4.8),
      "--soft": soft, "--soft2": U.shade(brand, 92, 40), "--line": U.shade(brand, 90, 25),
      "--on-accent": U.textOn(accent)
    };
  }
};
