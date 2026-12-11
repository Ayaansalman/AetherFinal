import { useEffect, useState } from "react";
import type { FormEvent } from "react";
import { Link } from "react-router-dom";
import { Check, Eye, EyeOff, Heart, Loader2, MessageCircle, Pencil, Play, Plus, Trash2, X } from "lucide-react";
import { api } from "../lib/session";
import { SiteHeader, Thumbnail } from "../components/SiteHeader";
import { timeAgo } from "../lib/games";
import type { GameCard } from "../lib/games";

function Stats({ game }: { game: GameCard }) {
  return (
    <span className="card-stats">
      <span title="Likes">
        <Heart size={12} /> {game.likes}
      </span>
      <span title="Comments">
        <MessageCircle size={12} /> {game.comments}
      </span>
      <span title="Plays">
        <Play size={12} /> {game.plays}
      </span>
    </span>
  );
}

export function FeedCard({ game }: { game: GameCard }) {
  return (
    <Link to={game.play_url} className="feed-card">
      <Thumbnail game={game} />
      <div className="feed-card-body">
        <h3>{game.title}</h3>
        <div className="feed-card-meta">
          {game.author ? <span>by @{game.author.username}</span> : <span />}
          <Stats game={game} />
        </div>
      </div>
    </Link>
  );
}

export function FeedPage() {
  const [sort, setSort] = useState<"recent" | "popular">("recent");
  const [games, setGames] = useState<GameCard[]>([]);
  const [hasMore, setHasMore] = useState(false);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  type Page = { games: GameCard[]; has_more: boolean };
  useEffect(() => {
    let current = true;
    api<Page>(`/api/feed?sort=${sort}`)
      .then((page) => {
        if (!current) return;
        setGames(page.games);
        setHasMore(page.has_more);
      })
      .catch((e) => current && setError(e instanceof Error ? e.message : String(e)))
      .finally(() => current && setLoading(false));
    return () => {
      current = false;
    };
  }, [sort]);
  function changeSort(key: "recent" | "popular") {
    if (key === sort) return;
    setLoading(true);
    setError("");
    setGames([]);
    setSort(key);
  }
  async function loadMore() {
    setLoading(true);
    try {
      const page = await api<Page>(`/api/feed?sort=${sort}&offset=${games.length}`);
      setGames((old) => [...old, ...page.games]);
      setHasMore(page.has_more);
    } catch (e) {
      setError(e instanceof Error ? e.message : String(e));
    } finally {
      setLoading(false);
    }
  }

  return (
    <div className="studio-theme community-page">
      <SiteHeader />
      <main className="community-main">
        <div className="community-heading">
          <div>
            <div className="eyebrow">MADE WITH AETHER</div>
            <h1>Explore games</h1>
            <p className="muted">Worlds people generated, tested and published. Click one to play.</p>
          </div>
          <div className="segmented" role="tablist" aria-label="Sort games">
            {(["recent", "popular"] as const).map((key) => (
              <button key={key} role="tab" aria-selected={sort === key} className={sort === key ? "active" : ""} onClick={() => changeSort(key)}>
                {key === "recent" ? "Newest" : "Popular"}
              </button>
            ))}
          </div>
        </div>
        {error && (
          <div className="error-message" role="alert">
            {error}
          </div>
        )}
        {!loading && !error && games.length === 0 && (
          <div className="empty-state">
            <h3>No published games yet.</h3>
            <p className="muted">Generate a game, let it pass QA, then publish it from My Games.</p>
            <Link className="button primary" to="/studio">
              <Plus size={15} /> Create a game
            </Link>
          </div>
        )}
        <div className="feed-grid">
          {games.map((game) => (
            <FeedCard key={game.id} game={game} />
          ))}
        </div>
        {loading && (
          <p className="page-center loading-row">
            <Loader2 className="spin" size={16} /> Loading games…
          </p>
        )}
        {hasMore && !loading && (
          <button className="button ghost load-more" onClick={loadMore}>
            Load more
          </button>
        )}
      </main>
    </div>
  );
}

const STATUS_LABEL: Record<string, string> = {
  READY: "Ready",
  READY_WITH_WARNINGS: "Ready with warnings",
  FAILED: "Failed",
};

function MyGameRow({ game, onChange, onDelete }: { game: GameCard; onChange: (g: GameCard) => void; onDelete: (id: string) => void }) {
  const [renaming, setRenaming] = useState(false);
  const [title, setTitle] = useState(game.title);
  const [confirmDelete, setConfirmDelete] = useState(false);
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState("");
  const running = !(game.status in STATUS_LABEL);

  async function patch(body: object) {
    setBusy(true);
    setError("");
    try {
      const res = await api<{ game: GameCard }>(`/api/me/games/${game.id}`, { method: "PATCH", body: JSON.stringify(body) });
      onChange(res.game);
      return true;
    } catch (e) {
      setError(e instanceof Error ? e.message : String(e));
      return false;
    } finally {
      setBusy(false);
    }
  }
  async function rename(event: FormEvent) {
    event.preventDefault();
    if (await patch({ title })) setRenaming(false);
  }
  async function remove() {
    setBusy(true);
    setError("");
    try {
      await api(`/api/me/games/${game.id}`, { method: "DELETE" });
      onDelete(game.id);
    } catch (e) {
      setError(e instanceof Error ? e.message : String(e));
      setBusy(false);
    }
  }

  return (
    <li className="my-game">
      <Link to={`/studio/play/${game.id}`} className="my-game-thumb" aria-label={`Open ${game.title}`}>
        <Thumbnail game={game} />
      </Link>
      <div className="my-game-info">
        {renaming ? (
          <form className="rename-form" onSubmit={rename}>
            <input value={title} onChange={(e) => setTitle(e.target.value)} maxLength={80} autoFocus aria-label="Game title" />
            <button className="icon-button" title="Save title" aria-label="Save title" disabled={busy}>
              <Check size={15} />
            </button>
            <button type="button" className="icon-button" title="Cancel" aria-label="Cancel rename" onClick={() => { setRenaming(false); setTitle(game.title); }}>
              <X size={15} />
            </button>
          </form>
        ) : (
          <h3>
            {game.title}
            <button className="icon-button" title="Rename" aria-label={`Rename ${game.title}`} onClick={() => setRenaming(true)}>
              <Pencil size={13} />
            </button>
          </h3>
        )}
        <p className="muted prompt-line">{game.prompt}</p>
        <div className="badges">
          <span className={`pill ${game.status === "FAILED" ? "bad" : running ? "" : "good"}`}>{STATUS_LABEL[game.status] || "Generating…"}</span>
          <span className={`pill ${game.qa_passed ? "good" : "bad"}`}>{game.qa_passed ? "QA passed" : "QA not passed"}</span>
          {game.is_published && (
            <Link className="pill live" to={game.play_url} title="Open the public game page">
              Published ↗
            </Link>
          )}
          <span className="muted small">{timeAgo(game.created_at)}</span>
          {game.is_published && <Stats game={game} />}
        </div>
        {error && (
          <div className="error-message" role="alert">
            {error}
          </div>
        )}
      </div>
      <div className="my-game-actions">
        {game.is_published ? (
          <button className="button ghost" disabled={busy} onClick={() => patch({ is_published: false })}>
            <EyeOff size={14} /> Unpublish
          </button>
        ) : (
          <button
            className="button primary"
            disabled={busy || !game.qa_passed}
            title={game.qa_passed ? "Show this game in the public feed" : "Only games that passed QA can be published"}
            onClick={() => patch({ is_published: true })}
          >
            <Eye size={14} /> Publish
          </button>
        )}
        {confirmDelete ? (
          <span className="confirm-delete">
            <button className="button danger" disabled={busy} onClick={remove}>
              {busy ? <Loader2 size={14} className="spin" /> : <Trash2 size={14} />} Delete for good
            </button>
            <button className="button ghost" onClick={() => setConfirmDelete(false)}>
              Keep
            </button>
          </span>
        ) : (
          <button className="button ghost" disabled={busy || running} title={running ? "Wait for generation to finish" : "Delete this game"} onClick={() => setConfirmDelete(true)}>
            <Trash2 size={14} /> Delete
          </button>
        )}
      </div>
    </li>
  );
}

export function MyGamesPage() {
  const [games, setGames] = useState<GameCard[] | null>(null);
  const [error, setError] = useState("");
  useEffect(() => {
    api<{ games: GameCard[] }>("/api/me/games")
      .then((res) => setGames(res.games))
      .catch((e) => setError(e instanceof Error ? e.message : String(e)));
  }, []);

  return (
    <div className="studio-theme community-page">
      <SiteHeader />
      <main className="community-main">
        <div className="community-heading">
          <div>
            <div className="eyebrow">YOUR LIBRARY</div>
            <h1>My games</h1>
            <p className="muted">Everything you generated. Games that passed QA can be published to the feed.</p>
          </div>
          <Link className="button primary" to="/studio">
            <Plus size={15} /> New game
          </Link>
        </div>
        {error && (
          <div className="error-message" role="alert">
            {error}
          </div>
        )}
        {!games && !error && (
          <p className="page-center loading-row">
            <Loader2 className="spin" size={16} /> Loading your games…
          </p>
        )}
        {games?.length === 0 && (
          <div className="empty-state">
            <h3>You haven't generated a game yet.</h3>
            <p className="muted">Describe an idea in the studio and it will appear here.</p>
          </div>
        )}
        <ul className="my-games">
          {games?.map((game) => (
            <MyGameRow
              key={game.id}
              game={game}
              onChange={(updated) => setGames((list) => list?.map((g) => (g.id === updated.id ? updated : g)) ?? null)}
              onDelete={(id) => setGames((list) => list?.filter((g) => g.id !== id) ?? null)}
            />
          ))}
        </ul>
      </main>
    </div>
  );
}
