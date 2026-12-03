// ThemeKit config — Toastiwala। brand = মূল রোদেলা রঙ (hero/header/হলুদ জায়গা), accent = দ্বিতীয় রঙ (সবুজ button/badge)।
window.THEMEKIT = {
  demo: "Toastiwala Sandwich",
  brand: { names: ["Toastiwala"] },
  presets: [
    { name: "আসল", base: true, sw: ["#FFC21A", "#2F7D32"] },
    { name: "কমলা", brand: "#FF8A1F", accent: "#1F5FAD" },
    { name: "লাল", brand: "#C62828", accent: "#2A2108" },
    { name: "পুদিনা", brand: "#7FD6B0", accent: "#7A2E8C" },
    { name: "আকাশি", brand: "#6EC6FF", accent: "#C2410C" },
    { name: "গোলাপি", brand: "#FF8FB1", accent: "#2E5E4E" }
  ],
  custom: true,
  map: (brand, accent, U) => {
    const soft = U.shade(brand, 96, 90), dark = U.shade(brand, 12, 45);
    return {
      "--sun-text": U.readable(brand, dark, 5), "--sun-text2": U.readable(U.light(brand, 72), dark, 5),
      "--sun": brand, "--sun2": U.light(brand, 72), "--sun-soft": soft, "--sun-line": U.shade(brand, 84, 70),
      "--on-sun": U.textOn(brand),
      "--dark": dark, "--dark2": U.shade(brand, 20, 40),
      "--leaf": accent, "--on-leaf": U.textOn(accent), "--leaf-soft": U.shade(accent, 93, 50),
      "--leaf-text": U.readable(accent, "#FFFFFF", 4.8),
      "--accent-text": U.readable(U.shade(brand, 30, 90), soft, 4.8),
      "--line": U.shade(brand, 88, 50)
    };
  }
};
