import { Link } from "react-router-dom";

export default function NotFound() {
  return (
    <main className="grid min-h-screen place-items-center bg-slate-50 p-6 dark:bg-slate-950">
      <div className="text-center">
        <h1 className="text-6xl font-bold text-mint">404</h1>
        <p className="mt-3 text-slate-500">This clinical workspace page does not exist.</p>
        <Link className="btn-primary mt-6" to="/dashboard">Go to dashboard</Link>
      </div>
    </main>
  );
}

