import { create } from "zustand";

export interface SessionUser {
  id: string;
  username: string;
  display_name: string;
  email: string;
  created_at: string;
}

interface SessionResponse {
  token: string;
  expires_at: string;
  user: SessionUser;
}

type Status = "loading" | "ready";

interface SessionState {
  status: Status;
  token: string | null;
  user: SessionUser | null;
  restore: () => Promise<void>;
  login: (identifier: string, password: string) => Promise<void>;
  signup: (form: { email: string; username: string; password: string; display_name?: string }) => Promise<void>;
  logout: () => void;
  setUser: (user: SessionUser) => void;
}

const TOKEN_KEY = "aether-token";

/** An API error. `fields` holds per-field messages from signup validation. */
export class ApiError extends Error {
  status: number;
  fields: Record<string, string>;
  constructor(message: string, status: number, fields: Record<string, string> = {}) {
    super(message);
    this.status = status;
    this.fields = fields;
  }
}

async function readError(res: Response): Promise<ApiError> {
  try {
    const body = await res.json();
    const detail = body.detail;
    if (typeof detail === "string") return new ApiError(detail, res.status);
    if (detail && typeof detail.message === "string") return new ApiError(detail.message, res.status, detail.fields || {});
    if (Array.isArray(detail) && detail[0]?.msg) return new ApiError(detail[0].msg, res.status);
  } catch {
    /* fall through */
  }
  return new ApiError(res.statusText || `Request failed (${res.status})`, res.status);
}

function storeToken(token: string | null) {
  try {
    if (token) localStorage.setItem(TOKEN_KEY, token);
    else localStorage.removeItem(TOKEN_KEY);
  } catch {
    /* storage unavailable (private mode) */
  }
}

export const useSession = create<SessionState>((set) => ({
  status: "loading",
  token: null,
  user: null,
  async restore() {
    let token: string | null;
    try {
      token = localStorage.getItem(TOKEN_KEY);
    } catch {
      token = null;
    }
    if (!token) {
      set({ status: "ready", token: null, user: null });
      return;
    }
    try {
      const res = await fetch("/api/auth/me", { headers: { Authorization: `Bearer ${token}` } });
      if (res.ok) {
        const body = (await res.json()) as { user: SessionUser };
        set({ status: "ready", token, user: body.user });
        return;
      }
      if (res.status === 401) storeToken(null);
      // A server error keeps the token so a later reload can try again.
      set({ status: "ready", token: res.status === 401 ? null : token, user: null });
    } catch {
      set({ status: "ready", token, user: null });
    }
  },
  async login(identifier, password) {
    const res = await fetch("/api/auth/login", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ identifier, password }),
    });
    if (!res.ok) throw await readError(res);
    const body = (await res.json()) as SessionResponse;
    storeToken(body.token);
    set({ status: "ready", token: body.token, user: body.user });
  },
  async signup(form) {
    const res = await fetch("/api/auth/signup", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(form),
    });
    if (!res.ok) throw await readError(res);
    const body = (await res.json()) as SessionResponse;
    storeToken(body.token);
    set({ status: "ready", token: body.token, user: body.user });
  },
  logout() {
    storeToken(null);
    set({ token: null, user: null, status: "ready" });
  },
  setUser(user) {
    set({ user });
  },
}));

/**
 * fetch() that sends the session token and parses JSON. A 401 on a request
 * that carried a token means the session expired, so the user is logged out.
 */
export async function api<T>(url: string, options: RequestInit = {}): Promise<T> {
  const token = useSession.getState().token;
  const headers = new Headers(options.headers);
  if (token) headers.set("Authorization", `Bearer ${token}`);
  if (options.body && !headers.has("Content-Type")) headers.set("Content-Type", "application/json");
  const res = await fetch(url, { ...options, headers });
  if (!res.ok) {
    if (res.status === 401 && token) useSession.getState().logout();
    throw await readError(res);
  }
  if (res.status === 204) return undefined as T;
  return res.json() as Promise<T>;
}

/** Client-side copy of the server's signup rules, for instant feedback. */
export function validateSignup(form: { email: string; username: string; password: string; confirm: string }) {
  const errors: Record<string, string> = {};
  if (!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(form.email.trim())) errors.email = "Enter a valid email address.";
  if (!/^[A-Za-z0-9_]{3,20}$/.test(form.username.trim()))
    errors.username = "Username must be 3-20 characters: letters, numbers or underscores.";
  if (form.password.length < 8) errors.password = "Password must be at least 8 characters.";
  else if (new TextEncoder().encode(form.password).length > 72) errors.password = "Password must be at most 72 bytes.";
  else if (!/[A-Za-z]/.test(form.password) || !/\d/.test(form.password))
    errors.password = "Password must contain at least one letter and one number.";
  if (form.confirm !== form.password) errors.confirm = "Passwords do not match.";
  return errors;
}
