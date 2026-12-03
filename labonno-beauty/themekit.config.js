// ThemeKit config — লাবণ্য বিউটি লাউঞ্জ (ছবিতে plum/গোলাপি আভা — preset-এ উষ্ণ হাইলাইট)
window.THEMEKIT = {
  demo: "লাবণ্য বিউটি লাউঞ্জ",
  brand: { names: ["লাবণ্য বিউটি লাউঞ্জ", "লাবণ্য"] },
  presets: [
    { name: "আসল", base: true, sw: ["#2E0F27", "#D4567F"] },
    { name: "পান্না", brand: "#0D2E26", accent: "#D98E73" },
    { name: "নেভি", brand: "#151A3A", accent: "#E26D8F" },
    { name: "বারগান্ডি", brand: "#3A0A14", accent: "#E38B6D" },
    { name: "চকলেট", brand: "#2B1A14", accent: "#D9867A" },
    { name: "লাইলাক", brand: "#2A1B3D", accent: "#B784E0" }
  ],
  custom: true,
  map: (b, a, U) => ({
    "--plum": U.shade(b, 12, 55), "--plum2": U.shade(b, 20, 45),
    "--rose": U.readable(a, "#FFFFFF", 4.8), "--rose2": U.light(a, 78),
    "--blush": U.shade(a, 97, 90), "--blush2": U.shade(a, 92, 80), "--line": U.shade(a, 90, 45)
  })
};
