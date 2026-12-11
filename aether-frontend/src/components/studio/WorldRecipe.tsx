import { useState } from "react";
import {
  Footprints, Gem, Loader2, Mountain, Palette, Pencil, RefreshCw, Shuffle, Skull, Sparkles, TrendingUp, TriangleAlert, Undo2, X,
} from "lucide-react";
import { sameValue, valueLabel, type DnaControl, type GameDna, type RecipeCard } from "../../lib/remix";

const ICONS = {
  setting: Mountain, traversal: Footprints, hazards: TriangleAlert, rewards: Gem, mood: Palette,
  enemies: Skull, progression: TrendingUp, style: Sparkles,
} as const;

interface Props {
  dna: GameDna;
  pending: Record<string, unknown>;
  setPending: (next: Record<string, unknown>) => void;
  onRebuild: () => void;
  onReroll: () => void;
  applying: boolean;
  error: string;
}

/** Canvas section: LLM-grouped World Recipe cards that open into Game DNA controls. */
export function WorldRecipe({ dna, pending, setPending, onRebuild, onReroll, applying, error }: Props) {
  const [open, setOpen] = useState<string | null>(null);
  const byId = Object.fromEntries(dna.controls.map((c) => [c.id, c]));
  const changed = Object.keys(pending);
  const openCard = dna.cards.find((c) => c.id === open) ?? null;

  function set(control: DnaControl, value: unknown) {
    const next = { ...pending };
    if (sameValue(value, control.value)) delete next[control.id];
    else next[control.id] = value;
    setPending(next);
  }

  return (
    <section className="world-recipe" aria-labelledby="recipe-title">
      <div className="recipe-head">
        <div className="recipe-head-icon">
          <Sparkles size={18} />
        </div>
        <div>
          <h3 id="recipe-title">World Recipe</h3>
          <p>
            The building blocks that make this world tick. Tweak anything, then rebuild.
            {dna.recipe_source === "model" && <span className="pill subtle">Sorted by AI</span>}
          </p>
        </div>
        <div className="recipe-actions">
          <button className="button ghost small" onClick={onReroll} disabled={!dna.editable || applying} title="Same settings, new layout seed">
            <Shuffle size={14} /> Reroll layout
          </button>
          <button className="button primary small" onClick={onRebuild} disabled={!dna.editable || applying || !changed.length}>
            {applying ? <Loader2 size={14} className="spin" /> : <RefreshCw size={14} />} Rebuild{changed.length ? ` (${changed.length})` : ""}
          </button>
          <span className="version-chip">v{dna.version}</span>
        </div>
      </div>
      {!dna.editable && dna.message && <p className="recipe-note">{dna.message}</p>}
      <div className="recipe-cards">
        {dna.cards.map((card) => (
          <RecipeCardView
            key={card.id}
            card={card}
            active={open === card.id}
            dirty={card.controls.some((id) => id in pending)}
            canEdit={dna.editable && card.controls.length > 0}
            onEdit={() => setOpen(open === card.id ? null : card.id)}
          />
        ))}
      </div>
      {openCard && (
        <div className="dna-editor" role="region" aria-label={`${openCard.title} settings`}>
          <div className="dna-editor-head">
            <strong>{openCard.title}</strong>
            <span>Game DNA</span>
            <button className="icon-button" onClick={() => setOpen(null)} aria-label="Close settings">
              <X size={15} />
            </button>
          </div>
          <div className="dna-grid">
            {openCard.controls.map((id) =>
              byId[id] ? (
                <DnaRow key={id} control={byId[id]} value={id in pending ? pending[id] : byId[id].value} dirty={id in pending} onChange={(v) => set(byId[id], v)} />
              ) : null,
            )}
          </div>
        </div>
      )}
      {changed.length > 0 && (
        <div className="pending-bar" role="status">
          <span>
            <strong>{changed.length} change{changed.length > 1 ? "s" : ""}</strong>{" "}
            {changed.map((id) => (byId[id] ? `${byId[id].label}: ${valueLabel(byId[id], pending[id])}` : id)).join(" · ")}
          </span>
          <button className="text-link" onClick={() => setPending({})} disabled={applying}>
            <Undo2 size={13} /> Discard
          </button>
          <button className="button primary small" onClick={onRebuild} disabled={applying}>
            {applying ? <Loader2 size={14} className="spin" /> : <RefreshCw size={14} />} Rebuild & playtest
          </button>
        </div>
      )}
      {error && (
        <div className="error-message" role="alert">
          {error}
        </div>
      )}
    </section>
  );
}

function RecipeCardView({ card, active, dirty, canEdit, onEdit }: { card: RecipeCard; active: boolean; dirty: boolean; canEdit: boolean; onEdit: () => void }) {
  const Icon = ICONS[card.icon] ?? Sparkles;
  return (
    <article className={`recipe-card icon-${card.icon} ${active ? "active" : ""} ${dirty ? "dirty" : ""}`}>
      <header>
        <span className="recipe-icon">
          <Icon size={15} />
        </span>
        <strong>{card.title}</strong>
        {canEdit && (
          <button className="icon-button" onClick={onEdit} aria-label={`Edit ${card.title}`} aria-expanded={active}>
            <Pencil size={13} />
          </button>
        )}
      </header>
      <p>{card.summary}</p>
      {!!card.tags.length && (
        <div className="tag-row">
          {card.tags.map((t) => (
            <span key={t}>{t}</span>
          ))}
        </div>
      )}
      {dirty && <span className="dirty-dot" title="Unsaved changes" />}
    </article>
  );
}

function DnaRow({ control, value, dirty, onChange }: { control: DnaControl; value: unknown; dirty: boolean; onChange: (v: unknown) => void }) {
  const values = control.options.map((o) => o.value);
  return (
    <div className={`dna-row type-${control.type} ${dirty ? "dirty" : ""}`}>
      <div className="dna-label">
        <strong>{control.label}</strong>
        {control.help && <small>{control.help}</small>}
      </div>
      <div className="dna-control">
        {control.type === "toggle" && (
          <button className={`switch ${value ? "on" : ""}`} role="switch" aria-checked={!!value} aria-label={control.label} onClick={() => onChange(!value)}>
            <span />
          </button>
        )}
        {control.type === "slider" && (
          <div className="stepper">
            <input
              type="range"
              min={0}
              max={values.length - 1}
              step={1}
              value={Math.max(0, values.findIndex((v) => v === value))}
              onChange={(e) => onChange(values[Number(e.target.value)])}
              aria-label={control.label}
              aria-valuetext={valueLabel(control, value)}
            />
            <div className="stepper-labels">
              {control.options.map((o) => (
                <button key={String(o.value)} className={o.value === value ? "on" : ""} onClick={() => onChange(o.value)}>
                  {o.label}
                </button>
              ))}
            </div>
          </div>
        )}
        {control.type === "choice" && (
          <div className="segmented" role="radiogroup" aria-label={control.label}>
            {control.options.map((o) => (
              <button key={String(o.value)} role="radio" aria-checked={o.value === value} className={o.value === value ? "on" : ""} onClick={() => onChange(o.value)}>
                {o.label}
              </button>
            ))}
          </div>
        )}
        {(control.type === "asset" || control.type === "multi") && (
          <div className="asset-picker" role={control.type === "asset" ? "radiogroup" : "group"} aria-label={control.label}>
            {control.options.map((o) => {
              const list = Array.isArray(value) ? value : [];
              const on = control.type === "multi" ? list.includes(o.value) : o.value === value;
              return (
                <button
                  key={String(o.value)}
                  className={`asset ${on ? "on" : ""}`}
                  aria-pressed={on}
                  title={o.label}
                  onClick={() =>
                    onChange(control.type === "multi" ? (on ? list.filter((x) => x !== o.value) : [...list, o.value]) : o.value)
                  }
                >
                  <span className={`asset-swatch sw-${String(o.value)}`} aria-hidden />
                  <small>{o.label}</small>
                </button>
              );
            })}
          </div>
        )}
      </div>
    </div>
  );
}
