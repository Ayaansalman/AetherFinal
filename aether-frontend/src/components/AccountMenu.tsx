import { useEffect, useRef, useState } from "react";
import type { ReactNode } from "react";
import { Link, Navigate, useLocation, useNavigate } from "react-router-dom";
import { ChevronDown, Gamepad2, Loader2, LogOut, Sparkles, UserRound } from "lucide-react";
import { useSession } from "../lib/session";
import { ThemeToggle } from "./ThemeToggle";

/** Theme switch plus the account controls, shown in every Studio header. */
export function AccountMenu() {
  return (
    <>
      <ThemeToggle />
      <AccountControls />
    </>
  );
}

/** Login / Sign up buttons when logged out, avatar menu when logged in. */
function AccountControls() {
  const { user, status, logout } = useSession();
  const [open, setOpen] = useState(false);
  const ref = useRef<HTMLDivElement>(null);
  const navigate = useNavigate();
  const location = useLocation();

  useEffect(() => {
    if (!open) return;
    const close = (event: MouseEvent | KeyboardEvent) => {
      if (event instanceof KeyboardEvent ? event.key === "Escape" : !ref.current?.contains(event.target as Node))
        setOpen(false);
    };
    document.addEventListener("mousedown", close);
    document.addEventListener("keydown", close);
    return () => {
      document.removeEventListener("mousedown", close);
      document.removeEventListener("keydown", close);
    };
  }, [open]);

  if (status === "loading") return <span className="avatar" aria-label="Checking session" />;
  if (!user) {
    const next = encodeURIComponent(location.pathname + location.search);
    return (
      <div className="account-buttons">
        <Link className="button ghost" to={`/login?next=${next}`}>
          Log in
        </Link>
        <Link className="button primary" to={`/signup?next=${next}`}>
          Sign up
        </Link>
      </div>
    );
  }
  return (
    <div className="account-menu" ref={ref}>
      <button
        className="account-trigger"
        aria-haspopup="menu"
        aria-expanded={open}
        onClick={() => setOpen((v) => !v)}
      >
        <span className="avatar">{(user.display_name || user.username).slice(0, 1).toUpperCase()}</span>
        <span className="account-name">{user.display_name}</span>
        <ChevronDown size={13} />
      </button>
      {open && (
        <div className="account-dropdown" role="menu">
          <div className="account-who">
            <strong>{user.display_name}</strong>
            <span>@{user.username}</span>
          </div>
          <Link role="menuitem" to="/studio" onClick={() => setOpen(false)}>
            <Sparkles size={14} /> Create a game
          </Link>
          <Link role="menuitem" to="/my-games" onClick={() => setOpen(false)}>
            <Gamepad2 size={14} /> My games
          </Link>
          <Link role="menuitem" to={`/u/${user.username}`} onClick={() => setOpen(false)}>
            <UserRound size={14} /> Public profile
          </Link>
          <button
            role="menuitem"
            onClick={() => {
              setOpen(false);
              logout();
              navigate("/");
            }}
          >
            <LogOut size={14} /> Log out
          </button>
        </div>
      )}
    </div>
  );
}

/** Renders children only for logged-in users; others are sent to /login. */
export function RequireAuth({ children }: { children: ReactNode }) {
  const { user, status } = useSession();
  const location = useLocation();
  if (status === "loading")
    return (
      <div className="studio-theme page-center">
        <Loader2 className="spin" size={18} /> Checking your session…
      </div>
    );
  if (!user) return <Navigate to={`/login?next=${encodeURIComponent(location.pathname + location.search)}`} replace />;
  return <>{children}</>;
}
