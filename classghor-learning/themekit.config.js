// ThemeKit config — ক্লাসঘর। brand = ink navy (sidebar Pro box, player, footer), accent = tangerine (বোতাম, active)।
window.THEMEKIT = {
  site: "classghor-learning",
  demo: "ক্লাসঘর (Video Learning)",
  brand: { names: ["ক্লাসঘর"] },
  presets: [
    { name: "আসল", base: true, sw: ["#17182F", "#CF4410"] },
    { name: "সবুজ", brand: "#12372A", accent: "#E0A21B" },
    { name: "বেগুনি", brand: "#2A1B4E", accent: "#E0457B" },
    { name: "নীল", brand: "#0F2A4A", accent: "#14B8A6" },
    { name: "মেরুন", brand: "#3A1020", accent: "#E8632A" },
    { name: "কালো", brand: "#111111", accent: "#F59E0B" }
  ],
  custom: true,
  map: (brand, accent, U) => {
    const a = U.readable(accent, "#FFFFFF", 4.6);
    return {
      "--night": U.shade(brand, 13, 45), "--night2": U.shade(brand, 22, 45), "--ink": U.shade(brand, 12, 35),
      "--acc": a, "--acc-t": U.readable(U.shade(accent, 38, 60), "#F5F3EE", 4.9), "--acc-soft": U.shade(accent, 94, 50)
    };
  }
};
