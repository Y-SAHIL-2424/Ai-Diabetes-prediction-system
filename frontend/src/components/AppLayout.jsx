import { Activity, BarChart3, ClipboardPlus, History, LogOut, Moon, Sun, UserRound } from "lucide-react";
import { NavLink, Outlet } from "react-router-dom";
import { useAuth } from "../state/AuthContext";

const links = [
  { to: "/dashboard", label: "Dashboard", icon: Activity },
  { to: "/predict", label: "Predict", icon: ClipboardPlus },
  { to: "/analytics", label: "Analytics", icon: BarChart3 },
  { to: "/history", label: "History", icon: History },
  { to: "/profile", label: "Profile", icon: UserRound }
];

export default function AppLayout() {
  const { user, logout, theme, setTheme } = useAuth();
  return (
    <div className="min-h-screen bg-slate-50 text-ink dark:bg-slate-950 dark:text-slate-100">
      <aside className="fixed inset-y-0 left-0 hidden w-64 border-r border-slate-200 bg-white p-4 dark:border-slate-800 dark:bg-slate-900 lg:block">
        <div className="mb-8 text-xl font-bold text-mint">DiaCare AI</div>
        <nav className="space-y-1">
          {links.map(({ to, label, icon: Icon }) => (
            <NavLink key={to} to={to} className={({ isActive }) => `flex items-center gap-3 rounded-lg px-3 py-2 text-sm font-medium ${isActive ? "bg-teal-50 text-mint dark:bg-teal-950" : "text-slate-600 hover:bg-slate-100 dark:text-slate-300 dark:hover:bg-slate-800"}`}>
              <Icon size={18} /> {label}
            </NavLink>
          ))}
        </nav>
      </aside>
      <main className="lg:pl-64">
        <header className="sticky top-0 z-20 flex items-center justify-between border-b border-slate-200 bg-white/90 px-4 py-3 backdrop-blur dark:border-slate-800 dark:bg-slate-900/90">
          <div>
            <p className="text-xs text-slate-500">Clinical risk workspace</p>
            <h1 className="font-semibold">{user?.full_name || "Care Team"}</h1>
          </div>
          <div className="flex items-center gap-2">
            <button className="btn-secondary px-3" onClick={() => setTheme(theme === "dark" ? "light" : "dark")} aria-label="Toggle theme">
              {theme === "dark" ? <Sun size={17} /> : <Moon size={17} />}
            </button>
            <button className="btn-secondary px-3" onClick={logout} aria-label="Logout">
              <LogOut size={17} />
            </button>
          </div>
        </header>
        <div className="border-b border-slate-200 bg-white px-3 py-2 dark:border-slate-800 dark:bg-slate-900 lg:hidden">
          <div className="flex gap-2 overflow-x-auto">
            {links.map(({ to, label }) => (
              <NavLink key={to} to={to} className={({ isActive }) => `rounded-lg px-3 py-2 text-sm ${isActive ? "bg-teal-50 text-mint" : "text-slate-600 dark:text-slate-300"}`}>
                {label}
              </NavLink>
            ))}
          </div>
        </div>
        <section className="mx-auto max-w-7xl p-4 md:p-8">
          <Outlet />
        </section>
      </main>
    </div>
  );
}

