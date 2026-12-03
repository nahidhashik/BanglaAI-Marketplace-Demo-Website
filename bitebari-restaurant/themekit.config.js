// ThemeKit config — BiteBari। আসল রঙ reference-এর মতো লাল + হলুদ (user-এর পছন্দ); খাবারের ছবি উষ্ণ, তাই preset-এ highlight রঙও উষ্ণ বা উজ্জ্বল রাখা হয়েছে।
window.THEMEKIT = {
  demo: "BiteBari Restaurant",
  brand: { names: ["BiteBari"] },
  presets: [
    { name: "আসল", base: true, sw: ["#7A0F0B", "#FFB81C"] },
    { name: "কোকো", brand: "#24130D", accent: "#FF6B1A" },
    { name: "চারকোল", brand: "#1C1C1E", accent: "#FF8A00" },
    { name: "অলিভ", brand: "#1F2A14", accent: "#F2A93B" },
    { name: "নেভি", brand: "#101C3A", accent: "#FF7A45" },
    { name: "টিল", brand: "#0B2E2E", accent: "#FFB703" }
  ],
  custom: true,
  map: (brand, accent, U) => {
    const soft = U.shade(accent, 96, 85);
    return {
      "--dark": U.shade(brand, 11, 55), "--dark2": U.shade(brand, 19, 50),
      "--accent": accent, "--accent2": U.light(accent, 78),
      "--accent-text": U.readable(brand, soft, 4.8), "--mustard": U.light(accent, 70),
      "--soft": soft, "--soft2": U.shade(accent, 88, 80), "--line": U.shade(accent, 87, 45),
      "--on-accent": U.textOn(accent)
    };
  }
};
