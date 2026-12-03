// ThemeKit config — Prosar Consulting। brand = গাঢ় navy (header bar, dark section, footer), accent = royal blue (button, highlight)।
window.THEMEKIT = {
  site: "prosar-consulting",
  demo: "Prosar Consulting (Business Website)",
  brand: { names: ["Prosar Consulting"] },
  presets: [
    { name: "আসল", base: true, sw: ["#0A1A3F", "#1F4FE0"] },
    { name: "টিল", brand: "#062E36", accent: "#0E8C8C" },
    { name: "এমারেল্ড", brand: "#0B2B22", accent: "#12805C" },
    { name: "বেগুনি", brand: "#1E1240", accent: "#6D3BEA" },
    { name: "চারকোল", brand: "#17191F", accent: "#E25822" },
    { name: "ওয়াইন", brand: "#3A0D1E", accent: "#B0204F" }
  ],
  custom: true,
  map: (brand, accent, U) => {
    const navy = U.shade(brand, 14, 65), blue = U.shade(accent, 46, 78);
    return {
      "--navy": navy, "--navy2": U.shade(brand, 22, 55),
      "--blue": blue, "--blue2": U.shade(accent, 58, 80), "--on-blue": U.textOn(blue),
      "--blue-text": U.readable(blue, "#ffffff", 4.8),
      "--blue-dark": U.readable(U.shade(accent, 78, 90), navy, 5),
      "--sky": U.shade(accent, 96, 60), "--sky2": U.shade(accent, 91, 70), "--line": U.shade(accent, 92, 25)
    };
  }
};
