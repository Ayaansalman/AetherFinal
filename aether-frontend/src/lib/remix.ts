import { api } from "./session";

/** One engine-backed knob from the backend Game DNA catalog (services/dna.py). */
export interface DnaControl {
  id: string;
  label: string;
  type: "slider" | "toggle" | "choice" | "asset" | "multi";
  options: { value: string | number | boolean; label: string; hint?: string }[];
  help: string;
  value: unknown;
}

export interface RecipeCard {
  id: string;
  title: string;
  icon: "setting" | "traversal" | "hazards" | "rewards" | "mood" | "enemies" | "progression" | "style";
  summary: string;
  tags: string[];
  controls: string[];
}

export interface Refinement {
  id: string;
  label: string;
  icon: string;
  changes: Record<string, unknown>;
}

export interface Playtest {
  overall?: string;
  insights: { id: string; label: string; passed: boolean; detail: string }[];
  mechanics: { id: string; label: string; passed: boolean }[];
  scope: string;
}

export interface GameDna {
  game_id: string;
  genre: string;
  editable: boolean;
  controls: DnaControl[];
  cards: RecipeCard[];
  refinements: Refinement[];
  recipe_source: "model" | "rules" | null;
  playtest: Playtest;
  version: number;
  root_id: string;
  parent_id: string | null;
  remix_note: string | null;
  message?: string;
}

export interface GameVersion {
  game_id: string;
  version: number;
  note: string;
  status: string;
  created_at: string;
  title?: string;
  theme?: string;
  qa_passed: boolean;
}

export interface RefineResult {
  changes: Record<string, unknown>;
  explanation: string;
  unsupported: string[];
  source: "model" | "rules";
}

export const getDna = (gid: string) => api<GameDna>(`/api/v2/games/${gid}/dna`);
export const getVersions = (gid: string) =>
  api<{ root_id: string; current: string; versions: GameVersion[] }>(`/api/v2/games/${gid}/versions`);
export const remixGame = (gid: string, body: { changes?: Record<string, unknown>; note?: string; reroll?: boolean }) =>
  api<{ game_id: string; version: number; status: string; note: string }>(`/api/v2/games/${gid}/remix`, {
    method: "POST",
    body: JSON.stringify(body),
  });
export const refineText = (gid: string, text: string) =>
  api<RefineResult>(`/api/v2/games/${gid}/refine`, { method: "POST", body: JSON.stringify({ text }) });

/** Human label for a control value, matching the backend's wording. */
export function valueLabel(control: DnaControl, value: unknown = control.value): string {
  if (control.type === "toggle") return value ? "On" : "Off";
  if (control.type === "multi") {
    const list = Array.isArray(value) ? value : [];
    return list.map((v) => control.options.find((o) => o.value === v)?.label ?? String(v)).join(", ") || "None";
  }
  return control.options.find((o) => o.value === value)?.label ?? String(value);
}

export function sameValue(a: unknown, b: unknown) {
  return JSON.stringify(a) === JSON.stringify(b);
}

/* ------------------------------------------------------------------ */
/* Pre-generation presets (prompt-first). These only shape the prompt  */
/* text, which the existing interpreter already understands.           */
/* ------------------------------------------------------------------ */
export interface Preset {
  id: string;
  label: string;
  blurb: string;
  phrase: string;
  themes: { id: string; label: string; phrase: string }[];
  keywords: string[];
  art: string;
}

const PLATFORM_THEMES = [
  { id: "forest", label: "Forest", phrase: "in a lush forest" },
  { id: "industrial", label: "Industrial", phrase: "in a rusty industrial factory" },
  { id: "twilight", label: "Twilight", phrase: "under a twilight sky" },
  { id: "ice", label: "Ice cavern", phrase: "in a frozen ice cavern" },
];

export const PRESETS: Preset[] = [
  { id: "platformer", label: "2D Platformer", blurb: "Run, jump, reach the exit", art: "forest",
    phrase: "A 2D side-scrolling platformer", themes: PLATFORM_THEMES,
    keywords: ["Collectible crystals", "Double jump", "Moving platforms", "Checkpoints", "Patrolling enemies", "Spikes", "Dash", "Three levels"] },
  { id: "tower", label: "Tower Climb", blurb: "A precise vertical ascent", art: "tower",
    phrase: "A challenging precision platformer that climbs to the top of a tower", themes: PLATFORM_THEMES,
    keywords: ["Double jump", "Moving platforms", "Checkpoints", "Falling icicles", "Collectible relics", "Dash"] },
  { id: "boss", label: "Boss Duel", blurb: "One arena, one big foe", art: "industrial",
    phrase: "A one-on-one boss duel platformer arena", themes: PLATFORM_THEMES,
    keywords: ["Charge attack", "Projectile volleys", "Slam attack", "Projectile combat"] },
  { id: "adventure", label: "Top-down Quest", blurb: "Explore, talk, collect", art: "village",
    phrase: "A cozy top-down adventure",
    themes: [
      { id: "village", label: "Village", phrase: "in a woodland village" },
      { id: "forest", label: "Forest", phrase: "in a mysterious forest grove" },
      { id: "snow", label: "Snowfield", phrase: "across snowy fields and a frozen lake" },
    ],
    keywords: ["Friendly villagers", "Collect three items", "Return to the quest giver", "Hidden key", "No combat"] },
  { id: "dungeon", label: "Dungeon Crawl", blurb: "Rooms, keys and monsters", art: "crypt",
    phrase: "A dark top-down dungeon adventure",
    themes: [
      { id: "crypt", label: "Crypt", phrase: "inside an ancient crypt" },
      { id: "ruins", label: "Ruins", phrase: "through crumbling ruins" },
      { id: "cave", label: "Cave", phrase: "deep in a cave" },
    ],
    keywords: ["Skeleton guards", "Hidden key", "Sealed chamber", "Treasure", "Projectile attack"] },
  { id: "runner", label: "Endless Runner", blurb: "Auto-run and jump", art: "neon",
    phrase: "A fast-paced endless 2D runner where the character runs automatically and I jump over obstacles",
    themes: [
      { id: "neon", label: "Neon city", phrase: "in a neon cyberpunk city" },
      { id: "forest", label: "Forest", phrase: "through a forest" },
      { id: "factory", label: "Factory", phrase: "through a factory" },
      { id: "ice", label: "Ice", phrase: "across icy terrain" },
    ],
    keywords: ["Spikes", "Gaps", "Lasers", "Barriers", "Gradually faster", "Finish line"] },
  { id: "flyer", label: "Flappy Flyer", blurb: "Tap to fly through gaps", art: "sky",
    phrase: "A colorful arcade game where I tap or press Space to flap a small flying creature through gaps in obstacles",
    themes: [
      { id: "sky", label: "Sky", phrase: "in a bright sky" },
      { id: "neon", label: "Neon", phrase: "in a neon city" },
      { id: "forest", label: "Forest", phrase: "over a forest" },
    ],
    keywords: ["Score each gap", "Gradually faster", "Easy", "Hard"] },
];

/** Compose the final prompt from the user's idea and the chosen preset, theme and keywords. */
export function composePrompt(idea: string, preset: Preset | null, theme: string | null, keywords: string[]) {
  const text = idea.trim();
  const parts: string[] = [];
  if (preset) {
    const t = preset.themes.find((x) => x.id === theme);
    parts.push(`${preset.phrase}${t ? ` ${t.phrase}` : ""}.`);
  }
  if (keywords.length) parts.push(`Include: ${keywords.join(", ").toLowerCase()}.`);
  if (!parts.length) return text;
  return text ? `${text}\n\n${parts.join(" ")}` : parts.join(" ");
}

export const SURPRISES = [
  "A lantern-lit cave where glowing mushrooms mark the safe path and bats patrol the ceilings.",
  "A clockwork factory where conveyor machinery hisses and a robot foreman guards the exit gate.",
  "A frozen mountain pass with slippery ledges, falling icicles and relics hidden in side paths.",
  "A sunset forest climb to a shrine at the top of an ancient tree, with crystals along the branches.",
  "A sleepy village where the baker lost three golden wheat bundles in the nearby woods.",
];
