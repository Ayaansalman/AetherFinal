import { Link, NavLink } from "react-router-dom";
import { AccountMenu } from "./AccountMenu";
import type { GameCard } from "../lib/games";

/** Top bar for the community pages (feed, My Games, profiles, game pages). */
export function SiteHeader() {
  return (
    <header className="site-header">
      <Link className="brand" to="/">
        <span className="brand-icon">a</span>aether
        <span className="brand-dot">®</span>
      </Link>
      <nav>
        <NavLink to="/explore">Explore</NavLink>
        <NavLink to="/studio">Create</NavLink>
      </nav>
      <AccountMenu />
    </header>
  );
}

export function Thumbnail({ game }: { game: Pick<GameCard, "thumbnail_url" | "title" | "genre"> }) {
  return game.thumbnail_url ? (
    <img className="thumb" src={game.thumbnail_url} alt={`Gameplay screenshot of ${game.title}`} loading="lazy" />
  ) : (
    <div className={`thumb thumb-empty ${game.genre || ""}`}>
      <span>{(game.genre || "game").toUpperCase()}</span>
    </div>
  );
}
