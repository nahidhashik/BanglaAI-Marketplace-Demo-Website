// ThemeKit config — BrightNest Cleaning (মূল রঙ = মাঝারি উজ্জ্বল রঙ, যেমন indigo)
window.THEMEKIT = {
  demo: "BrightNest Cleaning",
  brand: { names: ["BrightNest"] },
  presets: [
    { name: "আসল", base: true, sw: ["#4F46E5", "#FFDD3C"] },
    { name: "সবুজ", brand: "#0F8A5F", accent: "#FFD23F" },
    { name: "নীল", brand: "#1D6FD8", accent: "#FFC83D" },
    { name: "গোলাপি", brand: "#C2337A", accent: "#FFE066" },
    { name: "কমলা", brand: "#D9480F", accent: "#FFE066" },
    { name: "টিল", brand: "#0E7C86", accent: "#FFD43B" }
  ],
  custom: true,
  map: (b, a, U) => {
    const ind = U.readable(U.L(b) > 60 ? U.shade(b, 45) : b, "#FFFFFF", 5.6);
    const ink = U.shade(b, 15, 60), lemon = U.readable(a, ink, 4.8);
    return {
      "--ink": ink, "--indigo": ind, "--indigo2": U.light(ind, 85),
      "--lilac": U.shade(b, 96, 90), "--bg": U.shade(b, 98, 40), "--line": U.shade(b, 92, 30),
      "--lemon": lemon, "--lemon2": U.light(lemon, 30), "--on-lemon": U.textOn(lemon)
    };
  }
};
