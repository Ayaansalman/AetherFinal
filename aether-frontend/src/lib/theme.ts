/** Dark is the default Studio look; light stays available for anyone who prefers it. */
export type Theme = "dark" | "light";
const KEY = "aether-theme";

export function getTheme(): Theme {
  try {
    return localStorage.getItem(KEY) === "light" ? "light" : "dark";
  } catch {
    return "dark";
  }
}

export function applyTheme(theme: Theme = getTheme()) {
  document.documentElement.dataset.theme = theme;
  document.documentElement.style.colorScheme = theme;
}

export function setTheme(theme: Theme) {
  try {
    localStorage.setItem(KEY, theme);
  } catch {
    /* private mode: still switch for this visit */
  }
  applyTheme(theme);
  window.dispatchEvent(new Event("aether-theme"));
}
