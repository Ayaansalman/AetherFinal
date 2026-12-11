import { lazy, Suspense, useEffect } from "react";
import { BrowserRouter, useLocation } from "react-router-dom";
import { useSession } from "./lib/session";
const Studio = lazy(() => import("./pages/Studio"));
const LegacyApp = lazy(() => import("./LegacyApp"));
function Content() {
  const path = useLocation().pathname;
  const studio =
    path === "/" ||
    path === "/forge" ||
    path.startsWith("/studio") ||
    path === "/login" ||
    path === "/signup" ||
    path === "/explore" ||
    path === "/my-games" ||
    path.startsWith("/g/") ||
    path.startsWith("/u/");
  return (
    <Suspense
      fallback={
        <div
          style={{
            padding: 40,
            background: "#fafbf8",
            color: "#34745b",
            minHeight: "100vh",
          }}
        >
          Opening Aether…
        </div>
      }
    >
      {studio ? <Studio /> : <LegacyApp />}
    </Suspense>
  );
}
export default function App() {
  // Restore the saved login (token in localStorage) once on page load.
  useEffect(() => {
    void useSession.getState().restore();
  }, []);
  return (
    <BrowserRouter>
      <Content />
    </BrowserRouter>
  );
}
