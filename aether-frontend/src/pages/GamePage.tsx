import { useEffect, useState } from "react";
import type { FormEvent } from "react";
import { Link, useLocation, useNavigate, useParams } from "react-router-dom";
import { Check, Heart, Loader2, MessageCircle, Play, RotateCcw, Share2, Trash2 } from "lucide-react";
import { api, useSession } from "../lib/session";
import { timeAgo } from "../lib/games";
import type { GameCard } from "../lib/games";
import { SiteHeader } from "../components/SiteHeader";
import { PlatformerCanvas } from "../components/PlatformerCanvas";
import { AdventureCanvas } from "../components/AdventureCanvas";
import { RunnerCanvas } from "../components/RunnerCanvas";
import type { PlatformerIR } from "../game/platformer/types";
import type { AdventureIR } from "../game/adventure/types";
import type { RunnerIR } from "../game/runner/world";
import { FeedCard } from "./Community";

type GameDetail = GameCard & { is_owner: boolean };
type Spec = PlatformerIR | AdventureIR | RunnerIR;
interface Comment {
  id: string;
  body: string;
  created_at: string;
  author: { id: string; username: string; display_name: string };
  can_delete: boolean;
}

// One play per game per page load (React StrictMode runs effects twice in development).
const countedPlays = new Set<string>();

function GameCanvas({ spec, restart }: { spec: Spec; restart: number }) {
  if (spec.genre === "runner") return <RunnerCanvas spec={spec} restart={restart} />;
  if (spec.genre === "adventure") return <AdventureCanvas spec={spec} restart={restart} />;
  return <PlatformerCanvas spec={spec} restart={restart} />;
}

function Comments({ game }: { game: GameDetail }) {
  const user = useSession((s) => s.user);
  const location = useLocation();
  const [comments, setComments] = useState<Comment[] | null>(null);
  const [body, setBody] = useState("");
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState("");

  useEffect(() => {
    let current = true;
    api<{ comments: Comment[] }>(`/api/games/${game.id}/comments`)
      .then((res) => current && setComments(res.comments))
      .catch((e) => current && setError(e instanceof Error ? e.message : String(e)));
    return () => {
      current = false;
    };
  }, [game.id, user?.id]);

  async function submit(event: FormEvent) {
    event.preventDefault();
    if (!body.trim()) return;
    setBusy(true);
    setError("");
    try {
      const res = await api<{ comment: Comment }>(`/api/games/${game.id}/comments`, { method: "POST", body: JSON.stringify({ body }) });
      setComments((list) => [res.comment, ...(list || [])]);
      setBody("");
    } catch (e) {
      setError(e instanceof Error ? e.message : String(e));
    } finally {
      setBusy(false);
    }
  }
  async function remove(id: string) {
    try {
      await api(`/api/games/${game.id}/comments/${id}`, { method: "DELETE" });
      setComments((list) => list?.filter((c) => c.id !== id) ?? null);
    } catch (e) {
      setError(e instanceof Error ? e.message : String(e));
    }
  }

  return (
    <section className="comments" aria-labelledby="comments-heading">
      <h2 id="comments-heading">
        <MessageCircle size={16} /> Comments {comments ? `(${comments.length})` : ""}
      </h2>
      {user ? (
        <form className="comment-form" onSubmit={submit}>
          <textarea value={body} onChange={(e) => setBody(e.target.value)} maxLength={1000} placeholder="Say something about this game…" aria-label="Write a comment" />
          <div>
            <span className="muted small">{body.length}/1000</span>
            <button className="button primary" disabled={busy || !body.trim()}>
              {busy ? <Loader2 size={14} className="spin" /> : null} Post comment
            </button>
          </div>
        </form>
      ) : (
        <p className="muted comment-login">
          <Link to={`/login?next=${encodeURIComponent(location.pathname)}`}>Log in</Link> to leave a comment.
        </p>
      )}
      {error && (
        <div className="error-message" role="alert">
          {error}
        </div>
      )}
      {comments?.length === 0 && <p className="muted">No comments yet. Be the first.</p>}
      <ul className="comment-list">
        {comments?.map((c) => (
          <li key={c.id}>
            <span className="avatar">{c.author.display_name.slice(0, 1).toUpperCase()}</span>
            <div>
              <div className="comment-meta">
                <Link to={`/u/${c.author.username}`}>
                  <strong>{c.author.display_name}</strong> <span className="muted">@{c.author.username}</span>
                </Link>
                <span className="muted small">{timeAgo(c.created_at)}</span>
                {c.can_delete && (
                  <button className="icon-button" title="Delete comment" aria-label="Delete comment" onClick={() => remove(c.id)}>
                    <Trash2 size={13} />
                  </button>
                )}
              </div>
              <p>{c.body}</p>
            </div>
          </li>
        ))}
      </ul>
    </section>
  );
}

export function GamePage() {
  const { id = "" } = useParams();
  const user = useSession((s) => s.user);
  const status = useSession((s) => s.status);
  const navigate = useNavigate();
  const location = useLocation();
  const [game, setGame] = useState<GameDetail | null>(null);
  const [spec, setSpec] = useState<Spec | null>(null);
  const [error, setError] = useState("");
  const [restart, setRestart] = useState(0);
  const [copied, setCopied] = useState(false);
  const [shareUrl, setShareUrl] = useState("");
  const [liking, setLiking] = useState(false);

  useEffect(() => {
    if (status === "loading") return; // wait so owners can open their unpublished games
    let current = true;
    Promise.all([api<{ game: GameDetail }>(`/api/games/${id}`), api<Spec>(`/api/v2/games/${id}/spec`)])
      .then(([detail, ir]) => {
        if (!current) return;
        setGame(detail.game);
        setSpec(ir);
        if (!countedPlays.has(id)) {
          countedPlays.add(id);
          api<{ plays: number }>(`/api/games/${id}/play`, { method: "POST" })
            .then((res) => current && setGame((g) => (g ? { ...g, plays: res.plays } : g)))
            .catch(() => undefined);
        }
      })
      .catch((e) => current && setError(e instanceof Error ? e.message : String(e)));
    return () => {
      current = false;
    };
  }, [id, status, user?.id]);

  async function toggleLike() {
    if (!game) return;
    if (!user) {
      navigate(`/login?next=${encodeURIComponent(location.pathname)}`);
      return;
    }
    setLiking(true);
    try {
      const res = await api<{ liked: boolean; likes: number }>(`/api/games/${game.id}/like`, { method: "POST" });
      setGame({ ...game, liked_by_me: res.liked, likes: res.likes });
    } catch (e) {
      setError(e instanceof Error ? e.message : String(e));
    } finally {
      setLiking(false);
    }
  }

  async function share() {
    if (!game) return;
    try {
      const res = await api<{ path: string; shares: number }>(`/api/games/${game.id}/share`, { method: "POST" });
      const url = window.location.origin + res.path;
      setGame({ ...game, shares: res.shares });
      try {
        await navigator.clipboard.writeText(url);
        setCopied(true);
        setTimeout(() => setCopied(false), 2500);
      } catch {
        setShareUrl(url); // clipboard blocked: show the link to copy by hand
      }
    } catch (e) {
      setError(e instanceof Error ? e.message : String(e));
    }
  }

  if (error && !game)
    return (
      <div className="studio-theme community-page">
        <SiteHeader />
        <main className="community-main">
          <div className="empty-state">
            <h3>This game isn't available.</h3>
            <p className="muted">It may be unpublished or deleted.</p>
            <Link className="button primary" to="/explore">
              Explore other games
            </Link>
          </div>
        </main>
      </div>
    );

  return (
    <div className="studio-theme community-page">
      <SiteHeader />
      <main className="community-main game-page">
        {!game || !spec ? (
          <p className="page-center loading-row">
            <Loader2 className="spin" size={16} /> Loading game…
          </p>
        ) : (
          <>
            <div className="community-heading">
              <div>
                <div className="eyebrow">{(game.genre || "game").toUpperCase()} · MADE WITH AETHER</div>
                <h1>{game.title}</h1>
                {game.author && (
                  <p className="muted">
                    by <Link className="author-link" to={`/u/${game.author.username}`}>{game.author.display_name} (@{game.author.username})</Link>
                    {game.published_at ? ` · published ${timeAgo(game.published_at)}` : ""}
                  </p>
                )}
              </div>
              <div className="game-actions">
                <button className={`button ${game.liked_by_me ? "primary" : "ghost"}`} onClick={toggleLike} disabled={liking} aria-pressed={game.liked_by_me}>
                  <Heart size={15} fill={game.liked_by_me ? "currentColor" : "none"} /> {game.likes}
                </button>
                <button className="button ghost" onClick={share} disabled={!game.is_published} title={game.is_published ? "Copy a link to this game" : "Publish the game to share it"}>
                  {copied ? <Check size={15} /> : <Share2 size={15} />} {copied ? "Link copied" : "Share"}
                </button>
                <button className="button ghost" onClick={() => setRestart((v) => v + 1)} title="Restart (R)">
                  <RotateCcw size={15} /> Restart
                </button>
              </div>
            </div>
            {shareUrl && (
              <div className="share-fallback">
                Copy this link: <input readOnly value={shareUrl} onFocus={(e) => e.target.select()} aria-label="Share link" />
              </div>
            )}
            {!game.is_published && <div className="warnings">Only you can see this page until you publish the game from My Games.</div>}
            {error && (
              <div className="error-message" role="alert">
                {error}
              </div>
            )}
            <div className="preview-frame game-page-frame">
              <GameCanvas spec={spec} restart={restart} />
            </div>
            <div className="game-page-stats muted">
              <span>
                <Play size={13} /> {game.plays} plays
              </span>
              <span>
                <Heart size={13} /> {game.likes} likes
              </span>
              <span>
                <Share2 size={13} /> {game.shares} shares
              </span>
              <span className="prompt-quote">“{game.prompt}”</span>
            </div>
            <Comments game={game} />
          </>
        )}
      </main>
    </div>
  );
}

interface Profile {
  user: { id: string; username: string; display_name: string; joined_at: string };
  stats: { games: number; likes: number; plays: number };
  games: GameCard[];
}

export function ProfilePage() {
  const { username = "" } = useParams();
  const [profile, setProfile] = useState<Profile | null>(null);
  const [error, setError] = useState("");
  useEffect(() => {
    let current = true;
    api<Profile>(`/api/users/${encodeURIComponent(username)}`)
      .then((p) => current && setProfile(p))
      .catch((e) => current && setError(e instanceof Error ? e.message : String(e)));
    return () => {
      current = false;
    };
  }, [username]);

  return (
    <div className="studio-theme community-page">
      <SiteHeader />
      <main className="community-main">
        {error ? (
          <div className="empty-state">
            <h3>No one here by that name.</h3>
            <Link className="button primary" to="/explore">
              Explore games
            </Link>
          </div>
        ) : !profile ? (
          <p className="page-center loading-row">
            <Loader2 className="spin" size={16} /> Loading profile…
          </p>
        ) : (
          <>
            <div className="profile-head">
              <span className="avatar profile-avatar">{profile.user.display_name.slice(0, 1).toUpperCase()}</span>
              <div>
                <h1>{profile.user.display_name}</h1>
                <p className="muted">
                  @{profile.user.username} · joined {new Date(profile.user.joined_at).toLocaleDateString(undefined, { month: "long", year: "numeric" })}
                </p>
              </div>
              <dl className="profile-stats">
                <div>
                  <dt>Games</dt>
                  <dd>{profile.stats.games}</dd>
                </div>
                <div>
                  <dt>Likes</dt>
                  <dd>{profile.stats.likes}</dd>
                </div>
                <div>
                  <dt>Plays</dt>
                  <dd>{profile.stats.plays}</dd>
                </div>
              </dl>
            </div>
            <h2 className="section-label">Published games</h2>
            {profile.games.length === 0 ? (
              <p className="muted">No published games yet.</p>
            ) : (
              <div className="feed-grid">
                {profile.games.map((g) => (
                  <FeedCard key={g.id} game={g} />
                ))}
              </div>
            )}
          </>
        )}
      </main>
    </div>
  );
}
