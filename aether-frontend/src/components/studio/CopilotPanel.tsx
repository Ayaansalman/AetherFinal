import { useState } from "react";
import {
  ArrowRight, ArrowUp, Check, CircleCheck, CircleX, Clock, FlaskConical, Gem, History, Leaf, Loader2, Moon,
  MoveVertical, Send, Skull, Snowflake, Sparkles, TrendingDown, TrendingUp, Layers, WandSparkles, X,
} from "lucide-react";
import type { generationView } from "../../game/generation";
import { refineText, valueLabel, type GameDna, type GameVersion, type RefineResult } from "../../lib/remix";

const REFINE_ICONS: Record<string, typeof Sparkles> = {
  harder: TrendingUp, easier: TrendingDown, vertical: MoveVertical, enemies: Skull, collectibles: Gem,
  night: Moon, ice: Snowflake, moving: Layers, cozy: Leaf, hazards: Sparkles,
};

type Tab = "copilot" | "playtest" | "versions";

interface Props {
  dna: GameDna | null;
  versions: GameVersion[];
  activeId: string;
  view: ReturnType<typeof generationView>;
  busy: boolean;
  applying: boolean;
  onRemix: (changes: Record<string, unknown>, note: string) => void;
  onStage: (changes: Record<string, unknown>) => void;
  onOpenVersion: (gid: string) => void;
  onRecheck: () => void;
  canRecheck: boolean;
}

export function CopilotPanel({ dna, versions, activeId, view, busy, applying, onRemix, onStage, onOpenVersion, onRecheck, canRecheck }: Props) {
  const [tab, setTab] = useState<Tab>("copilot");
  const [text, setText] = useState("");
  const [thinking, setThinking] = useState(false);
  const [proposal, setProposal] = useState<(RefineResult & { text: string }) | null>(null);
  const [refineError, setRefineError] = useState("");
  const byId = Object.fromEntries((dna?.controls ?? []).map((c) => [c.id, c]));
  const locked = !dna?.editable || busy || applying;

  async function ask() {
    if (!dna || text.trim().length < 3) return;
    setThinking(true);
    setRefineError("");
    try {
      const result = await refineText(dna.game_id, text.trim());
      setProposal({ ...result, text: text.trim() });
    } catch (e) {
      setRefineError(e instanceof Error ? e.message : String(e));
    } finally {
      setThinking(false);
    }
  }

  return (
    <aside className="copilot-panel" aria-label="Co-pilot">
      <div className="copilot-tabs" role="tablist">
        <button role="tab" aria-selected={tab === "copilot"} className={tab === "copilot" ? "active" : ""} onClick={() => setTab("copilot")}>
          <WandSparkles size={14} /> Co-pilot
        </button>
        <button role="tab" aria-selected={tab === "playtest"} className={tab === "playtest" ? "active" : ""} onClick={() => setTab("playtest")}>
          <FlaskConical size={14} /> Playtest
        </button>
        <button role="tab" aria-selected={tab === "versions"} className={tab === "versions" ? "active" : ""} onClick={() => setTab("versions")}>
          <History size={14} /> Versions{versions.length > 1 ? ` · ${versions.length}` : ""}
        </button>
      </div>
      <div className="copilot-body">
        {tab === "copilot" && (
          <>
            {(busy || view.phase === "failed") && view.progress.length > 0 && (
              <section className="copilot-card">
                <h4>
                  <Sparkles size={14} /> From idea to playable world
                </h4>
                <ol className="build-steps">
                  {view.progress.slice(-7).map((step) => (
                    <li key={step.id} className={step.state}>
                      <span>
                        {step.state === "active" ? <Loader2 size={13} className="spin" /> : step.state === "failed" ? <X size={13} /> : <Check size={13} />}
                      </span>
                      <div>
                        <strong>{step.label}</strong>
                        <small>{step.detail}</small>
                      </div>
                    </li>
                  ))}
                </ol>
              </section>
            )}
            {!dna && !busy && (
              <section className="copilot-card intro">
                <h4>
                  <WandSparkles size={14} /> Your co-pilot
                </h4>
                <p>Once your world is built, this is where you remix it: one-click refinements, plain-language changes, playtest results and every version you make.</p>
              </section>
            )}
            {dna && dna.genre === "adventure" && dna.message && !busy && <p className="recipe-note">{dna.message}</p>}
            {dna && dna.refinements.length > 0 && (
              <section className="copilot-card">
                <h4>One-click refinements</h4>
                <div className="refine-grid">
                  {dna.refinements.map((r) => {
                    const Icon = REFINE_ICONS[r.icon] ?? Sparkles;
                    return (
                      <button
                        key={r.id}
                        disabled={locked}
                        onClick={() => onRemix(r.changes, r.label)}
                        title={Object.entries(r.changes).map(([k, v]) => (byId[k] ? `${byId[k].label}: ${valueLabel(byId[k], v)}` : k)).join("\n")}
                      >
                        <Icon size={16} />
                        <span>{r.label}</span>
                      </button>
                    );
                  })}
                </div>
              </section>
            )}
            {dna?.editable && (
              <section className="copilot-card">
                <h4>Refine with a prompt</h4>
                <div className="refine-input">
                  <input
                    value={text}
                    onChange={(e) => setText(e.target.value)}
                    onKeyDown={(e) => e.key === "Enter" && ask()}
                    placeholder="“Make it a frozen night with more moving platforms”"
                    maxLength={500}
                    disabled={locked || thinking}
                    aria-label="Describe a change"
                  />
                  <button className="icon-button" onClick={ask} disabled={locked || thinking || text.trim().length < 3} aria-label="Suggest changes">
                    {thinking ? <Loader2 size={15} className="spin" /> : <Send size={15} />}
                  </button>
                </div>
                {refineError && <p className="error-message">{refineError}</p>}
                {proposal && (
                  <div className="proposal">
                    <p>{proposal.explanation}</p>
                    {Object.keys(proposal.changes).length > 0 && (
                      <ul>
                        {Object.entries(proposal.changes).map(([k, v]) => (
                          <li key={k}>
                            <span>{byId[k]?.label ?? k}</span>
                            <ArrowRight size={11} />
                            <strong>{byId[k] ? valueLabel(byId[k], v) : String(v)}</strong>
                          </li>
                        ))}
                      </ul>
                    )}
                    {proposal.unsupported.length > 0 && <p className="muted small">Not supported yet: {proposal.unsupported.join("; ")}</p>}
                    <div className="proposal-actions">
                      <button className="text-link" onClick={() => setProposal(null)}>
                        Dismiss
                      </button>
                      {Object.keys(proposal.changes).length > 0 && (
                        <>
                          <button className="text-link" onClick={() => { onStage(proposal.changes); setProposal(null); }}>
                            Add to recipe
                          </button>
                          <button
                            className="button primary small"
                            disabled={locked}
                            onClick={() => { onRemix(proposal.changes, proposal.text.slice(0, 100)); setProposal(null); setText(""); }}
                          >
                            Rebuild <ArrowUp size={13} />
                          </button>
                        </>
                      )}
                    </div>
                  </div>
                )}
              </section>
            )}
            {dna && dna.playtest.insights.length > 0 && <Insights dna={dna} compact />}
          </>
        )}
        {tab === "playtest" && (
          <>
            {dna && dna.playtest.insights.length > 0 ? <Insights dna={dna} /> : <p className="recipe-note">Playtest results appear after the automated browser checks run.</p>}
            {dna && dna.playtest.mechanics.length > 0 && (
              <section className="copilot-card">
                <h4>
                  Tested mechanics <span className="live-tag">Live from preview</span>
                </h4>
                <ul className="mechanic-list">
                  {dna.playtest.mechanics.map((m) => (
                    <li key={m.id}>
                      <span>{m.label}</span>
                      <span className={`badge ${m.passed ? "ok" : "bad"}`}>
                        {m.passed ? <CircleCheck size={12} /> : <CircleX size={12} />} {m.passed ? "Working" : "Failed"}
                      </span>
                    </li>
                  ))}
                </ul>
                <p className="muted small">{dna.playtest.scope}</p>
              </section>
            )}
            <button className="button secondary" onClick={onRecheck} disabled={!canRecheck}>
              <Check size={14} /> Run the playtest again
            </button>
          </>
        )}
        {tab === "versions" && (
          <section className="copilot-card">
            <h4>Versions</h4>
            {versions.length === 0 && <p className="muted small">Every rebuild is saved here as a new version you can go back to.</p>}
            <ol className="version-list">
              {[...versions].reverse().map((v) => (
                <li key={v.game_id} className={v.game_id === activeId ? "current" : ""}>
                  <span className={`version-thumb sw-${v.theme ?? "forest"}`}>v{v.version}</span>
                  <div>
                    <strong>{v.note}</strong>
                    <small>
                      <Clock size={10} /> {timeAgo(v.created_at)} · {statusLabel(v)}
                    </small>
                  </div>
                  {v.game_id === activeId ? (
                    <span className="pill subtle">Open</span>
                  ) : (
                    <button className="text-link" onClick={() => onOpenVersion(v.game_id)}>
                      Open
                    </button>
                  )}
                </li>
              ))}
            </ol>
          </section>
        )}
      </div>
    </aside>
  );
}

function Insights({ dna, compact = false }: { dna: GameDna; compact?: boolean }) {
  return (
    <section className="copilot-card">
      <h4>Playtest insights</h4>
      <ul className="insight-list">
        {dna.playtest.insights.map((i) => (
          <li key={i.id} className={i.passed ? "ok" : "bad"}>
            {i.passed ? <CircleCheck size={15} /> : <CircleX size={15} />}
            <div>
              <strong>{i.label}</strong>
              {!compact && <small>{i.detail}</small>}
            </div>
          </li>
        ))}
      </ul>
    </section>
  );
}

function statusLabel(v: GameVersion) {
  if (v.status === "FAILED") return "Failed";
  if (["READY", "READY_WITH_WARNINGS"].includes(v.status)) return v.qa_passed ? "Playtested" : "Unverified";
  return "Building…";
}

function timeAgo(iso: string) {
  const minutes = Math.round((Date.now() - new Date(iso).getTime()) / 60000);
  if (minutes < 1) return "just now";
  if (minutes < 60) return `${minutes} min ago`;
  const hours = Math.round(minutes / 60);
  return hours < 24 ? `${hours} h ago` : new Date(iso).toLocaleDateString();
}
