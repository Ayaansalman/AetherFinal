import { useState } from "react";
import { ArrowRight, ArrowUpRight, Dices, Loader2, Plus, Sparkles, X } from "lucide-react";
import { PRESETS, SURPRISES, composePrompt, type Preset } from "../../lib/remix";

export interface PromptState {
  idea: string;
  preset: string | null;
  theme: string | null;
  keywords: string[];
}

interface Props {
  state: PromptState;
  setState: (next: PromptState) => void;
  busy: boolean;
  mode: string;
  setMode: (mode: string) => void;
  onGenerate: (prompt: string) => void;
  onNew: () => void;
  examples: string[][];
  onExample: (example: string[]) => void;
  error: string;
  recent: string[];
  activeId: string;
}

/** Before generation: just the prompt, a genre preset, a theme and keyword chips. */
export function PromptPanel({ state, setState, busy, mode, setMode, onGenerate, onNew, examples, onExample, error, recent, activeId }: Props) {
  const [custom, setCustom] = useState("");
  const preset: Preset | null = PRESETS.find((p) => p.id === state.preset) ?? null;
  const finalPrompt = composePrompt(state.idea, preset, state.theme, state.keywords);
  const canGenerate = !busy && finalPrompt.trim().length >= 10;
  const update = (patch: Partial<PromptState>) => setState({ ...state, ...patch });

  function choosePreset(p: Preset) {
    if (state.preset === p.id) update({ preset: null, theme: null });
    else update({ preset: p.id, theme: p.themes[0]?.id ?? null, keywords: state.keywords.filter((k) => !preset?.keywords.includes(k)) });
  }
  function toggleKeyword(k: string) {
    update({ keywords: state.keywords.includes(k) ? state.keywords.filter((x) => x !== k) : [...state.keywords, k] });
  }
  function addCustom() {
    const k = custom.trim().slice(0, 40);
    if (k && !state.keywords.includes(k)) update({ keywords: [...state.keywords, k] });
    setCustom("");
  }
  const suggestions = [...new Set([...(preset?.keywords ?? ["Collectibles", "Double jump", "Moving platforms", "Checkpoints", "Enemies"]), ...state.keywords])];

  return (
    <aside className="creator-panel forge-panel">
      <div className="panel-heading">
        <span>
          <Sparkles size={15} /> World prompt
        </span>
        <button title="Start a new game" aria-label="Start a new game" className="icon-button" onClick={onNew} disabled={busy}>
          <Plus size={17} />
        </button>
      </div>
      <div className="creator-content">
        <h1 className="forge-title">Describe the game you want to create.</h1>
        <label htmlFor="game-prompt" className="sr-only">
          Your game idea
        </label>
        <textarea
          id="game-prompt"
          value={state.idea}
          onChange={(e) => update({ idea: e.target.value })}
          placeholder="A setting, a challenge, a feeling. For example: a sunset climb to a shrine at the top of a giant tree…"
          maxLength={2400}
          disabled={busy}
        />
        <div className="prompt-meta">
          <button
            className="surprise"
            disabled={busy}
            onClick={() => update({ idea: SURPRISES[Math.floor(Math.random() * SURPRISES.length)] })}
          >
            <Dices size={13} /> Surprise me
          </button>
          <span>{state.idea.length}/2400</span>
        </div>

        <div className="forge-section">
          <div className="forge-section-title">World presets</div>
          <p className="forge-hint">Pick a starting point. You can change almost everything after it's built.</p>
          <div className="preset-grid">
            {PRESETS.map((p) => (
              <button
                key={p.id}
                className={`preset-tile ${state.preset === p.id ? "selected" : ""}`}
                onClick={() => choosePreset(p)}
                disabled={busy}
                aria-pressed={state.preset === p.id}
              >
                <span className={`preset-art art-${p.art}`} aria-hidden />
                <span>
                  <strong>{p.label}</strong>
                  <small>{p.blurb}</small>
                </span>
              </button>
            ))}
          </div>
        </div>

        {preset && (
          <div className="forge-section">
            <div className="forge-section-title">Theme</div>
            <div className="chip-row">
              {preset.themes.map((t) => (
                <button
                  key={t.id}
                  className={`chip ${state.theme === t.id ? "on" : ""}`}
                  onClick={() => update({ theme: state.theme === t.id ? null : t.id })}
                  disabled={busy}
                  aria-pressed={state.theme === t.id}
                >
                  <span className={`swatch sw-${t.id}`} aria-hidden />
                  {t.label}
                </button>
              ))}
            </div>
          </div>
        )}

        <div className="forge-section">
          <div className="forge-section-title">Keywords</div>
          <div className="chip-row">
            {suggestions.map((k) => (
              <button
                key={k}
                className={`chip ${state.keywords.includes(k) ? "on" : ""}`}
                onClick={() => toggleKeyword(k)}
                disabled={busy}
                aria-pressed={state.keywords.includes(k)}
              >
                {k}
                {state.keywords.includes(k) && <X size={11} />}
              </button>
            ))}
          </div>
          <div className="keyword-add">
            <input
              value={custom}
              onChange={(e) => setCustom(e.target.value)}
              onKeyDown={(e) => e.key === "Enter" && addCustom()}
              placeholder="Add keyword"
              maxLength={40}
              disabled={busy}
              aria-label="Add a keyword"
            />
            <button className="icon-button" onClick={addCustom} disabled={busy || !custom.trim()} aria-label="Add keyword">
              <Plus size={14} />
            </button>
          </div>
        </div>

        {finalPrompt !== state.idea.trim() && finalPrompt && (
          <details className="capabilities final-prompt">
            <summary>What Aether will read</summary>
            <p>{finalPrompt}</p>
          </details>
        )}

        <button className="button primary generate-button" onClick={() => onGenerate(finalPrompt)} disabled={!canGenerate}>
          {busy ? <Loader2 size={16} className="spin" /> : <Sparkles size={16} />} {busy ? "Building your world…" : "Generate game"}{" "}
          {!busy && <ArrowRight size={16} />}
        </button>
        <details className="capabilities source-picker">
          <summary>Generation source · {mode === "live" ? "Gemini live" : "Offline fixture"}</summary>
          <select id="provider-mode" value={mode} onChange={(e) => setMode(e.target.value)} disabled={busy} aria-label="Generation source">
            <option value="live">Gemini · live generation</option>
            <option value="fixture">Offline fixture · deterministic</option>
          </select>
          <p>
            {mode === "live"
              ? "A real model designs the game. Levels are constructed and checked by deterministic services."
              : "Offline fixtures use keyword rules and a seed. No language model is called."}
          </p>
        </details>
        {error && (
          <div className="error-message" role="alert">
            {error}
          </div>
        )}

        <div className="starter-heading">
          OR START FROM AN INSPIRING WORLD <span>↙</span>
        </div>
        <div className="example-grid">
          {examples.map((p) => (
            <button key={p[0]} onClick={() => onExample(p)} disabled={busy} className="example-tile">
              <span className={`preset-art art-${p[3]}`} aria-hidden />
              <span>{p[1]}</span>
            </button>
          ))}
        </div>
        {recent.length > 0 && (
          <details className="capabilities">
            <summary>Recent generations ({recent.length})</summary>
            {recent.map((gid) => (
              <a className={`recent-link ${gid === activeId ? "current" : ""}`} href={`/studio/play/${gid}`} key={gid}>
                {gid.slice(0, 8)} <ArrowUpRight size={12} />
              </a>
            ))}
          </details>
        )}
      </div>
      <div className="panel-bottom">
        <span className="status-dot" /> MULTI-GENRE ENGINE v2 <span>EARLY ACCESS</span>
      </div>
    </aside>
  );
}
