// ThemeKit config — FixFlow Plumbing
window.THEMEKIT = {
  demo: "FixFlow Plumbing",
  brand: { names: ["FixFlow"] },
  presets: [
    { name: "আসল", base: true, sw: ["#06302F", "#FFC233"] },
    { name: "নীল", brand: "#0B2447", accent: "#FFB020" },
    { name: "বেগুনি", brand: "#24124A", accent: "#FFC93C" },
    { name: "লাল", brand: "#3B0D0D", accent: "#FFB703" },
    { name: "সবুজ", brand: "#0E3B1F", accent: "#FFD23F" },
    { name: "কালো", brand: "#121417", accent: "#F4C430" }
  ],
  custom: true,
  map: (b, a, U) => {
    const bg = U.shade(b, 97, 40);
    return {
      "--navy": U.shade(b, 11, 75), "--navy2": U.shade(b, 16, 70),
      "--blue": U.readable(U.shade(b, 32, 70), bg, 4.8), "--blue2": U.shade(b, 60, 65),
      "--sky": U.shade(b, 94, 50), "--bg": bg, "--line": U.shade(b, 90, 30), "--orange": a, "--on-orange": U.textOn(a)
    };
  }
};
