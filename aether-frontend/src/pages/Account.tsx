import { useState } from "react";
import type { FormEvent } from "react";
import { Link, Navigate, useNavigate, useSearchParams } from "react-router-dom";
import { ArrowRight, Loader2 } from "lucide-react";
import { ApiError, useSession, validateSignup } from "../lib/session";

function safeNext(value: string | null) {
  // Only follow same-site paths after login.
  return value && value.startsWith("/") && !value.startsWith("//") ? value : "/studio";
}

function Field({ id, label, error, ...input }: { id: string; label: string; error?: string } & React.InputHTMLAttributes<HTMLInputElement>) {
  return (
    <div className={`auth-field ${error ? "invalid" : ""}`}>
      <label htmlFor={id}>{label}</label>
      <input id={id} name={id} aria-invalid={!!error} aria-describedby={error ? `${id}-error` : undefined} {...input} />
      {error && (
        <span className="field-error" id={`${id}-error`}>
          {error}
        </span>
      )}
    </div>
  );
}

function AuthShell({ title, subtitle, children }: { title: string; subtitle: string; children: React.ReactNode }) {
  return (
    <div className="studio-theme auth-page">
      <Link className="brand" to="/">
        <span className="brand-icon">a</span>aether
      </Link>
      <div className="auth-card">
        <div className="eyebrow">YOUR AETHER ACCOUNT</div>
        <h1>{title}</h1>
        <p className="muted">{subtitle}</p>
        {children}
      </div>
    </div>
  );
}

export function LoginPage() {
  const { user, login } = useSession();
  const [params] = useSearchParams();
  const navigate = useNavigate();
  const next = safeNext(params.get("next"));
  const [identifier, setIdentifier] = useState("");
  const [password, setPassword] = useState("");
  const [error, setError] = useState("");
  const [busy, setBusy] = useState(false);
  if (user) return <Navigate to={next} replace />;

  async function submit(event: FormEvent) {
    event.preventDefault();
    if (!identifier.trim() || !password) {
      setError("Enter your email or username and your password.");
      return;
    }
    setBusy(true);
    setError("");
    try {
      await login(identifier.trim(), password);
      navigate(next, { replace: true });
    } catch (e) {
      setError(e instanceof Error ? e.message : String(e));
      setBusy(false);
    }
  }

  return (
    <AuthShell title="Welcome back." subtitle="Log in to create, publish and share your games.">
      <form onSubmit={submit} noValidate>
        <Field id="identifier" label="Email or username" autoComplete="username" value={identifier} onChange={(e) => setIdentifier(e.target.value)} autoFocus />
        <Field id="password" label="Password" type="password" autoComplete="current-password" value={password} onChange={(e) => setPassword(e.target.value)} />
        {error && (
          <div className="error-message" role="alert">
            {error}
          </div>
        )}
        <button className="button primary auth-submit" disabled={busy}>
          {busy ? <Loader2 size={16} className="spin" /> : null} Log in <ArrowRight size={16} />
        </button>
      </form>
      <p className="auth-switch">
        New to Aether? <Link to={`/signup?next=${encodeURIComponent(next)}`}>Create an account</Link>
      </p>
    </AuthShell>
  );
}

export function SignupPage() {
  const { user, signup } = useSession();
  const [params] = useSearchParams();
  const navigate = useNavigate();
  const next = safeNext(params.get("next"));
  const [form, setForm] = useState({ email: "", username: "", display_name: "", password: "", confirm: "" });
  const [errors, setErrors] = useState<Record<string, string>>({});
  const [error, setError] = useState("");
  const [busy, setBusy] = useState(false);
  if (user) return <Navigate to={next} replace />;

  const update = (key: keyof typeof form) => (e: React.ChangeEvent<HTMLInputElement>) => {
    setForm((f) => ({ ...f, [key]: e.target.value }));
    setErrors((errs) => {
      const rest = { ...errs };
      delete rest[key];
      return rest;
    });
  };

  async function submit(event: FormEvent) {
    event.preventDefault();
    const found = validateSignup(form);
    setErrors(found);
    setError("");
    if (Object.keys(found).length) return;
    setBusy(true);
    try {
      await signup({
        email: form.email.trim(),
        username: form.username.trim(),
        password: form.password,
        display_name: form.display_name.trim() || undefined,
      });
      navigate(next, { replace: true });
    } catch (e) {
      if (e instanceof ApiError && Object.keys(e.fields).length) setErrors(e.fields);
      else setError(e instanceof Error ? e.message : String(e));
      setBusy(false);
    }
  }

  return (
    <AuthShell title="Make your account." subtitle="Your games, your profile, and a place in the feed.">
      <form onSubmit={submit} noValidate>
        <Field id="email" label="Email" type="email" autoComplete="email" value={form.email} onChange={update("email")} error={errors.email} autoFocus />
        <Field id="username" label="Username" autoComplete="username" value={form.username} onChange={update("username")} error={errors.username} placeholder="3-20 letters, numbers or _" />
        <Field id="display_name" label="Display name (optional)" value={form.display_name} onChange={update("display_name")} error={errors.display_name} maxLength={40} />
        <Field id="password" label="Password" type="password" autoComplete="new-password" value={form.password} onChange={update("password")} error={errors.password} placeholder="8+ characters with a letter and a number" />
        <Field id="confirm" label="Confirm password" type="password" autoComplete="new-password" value={form.confirm} onChange={update("confirm")} error={errors.confirm} />
        {error && (
          <div className="error-message" role="alert">
            {error}
          </div>
        )}
        <button className="button primary auth-submit" disabled={busy}>
          {busy ? <Loader2 size={16} className="spin" /> : null} Create account <ArrowRight size={16} />
        </button>
      </form>
      <p className="auth-switch">
        Already have an account? <Link to={`/login?next=${encodeURIComponent(next)}`}>Log in</Link>
      </p>
    </AuthShell>
  );
}
