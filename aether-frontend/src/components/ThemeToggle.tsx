import { useEffect, useState } from "react";
import { Moon, Sun } from "lucide-react";
import { getTheme, setTheme } from "../lib/theme";

export function ThemeToggle() {
  const [theme, setLocal] = useState(getTheme);
  useEffect(() => {
    const sync = () => setLocal(getTheme());
    window.addEventListener("aether-theme", sync);
    return () => window.removeEventListener("aether-theme", sync);
  }, []);
  const next = theme === "dark" ? "light" : "dark";
  return (
    <button
      className="icon-button theme-toggle"
      onClick={() => setTheme(next)}
      title={`Switch to ${next} theme`}
      aria-label={`Switch to ${next} theme`}
    >
      {theme === "dark" ? <Sun size={16} /> : <Moon size={16} />}
    </button>
  );
}
