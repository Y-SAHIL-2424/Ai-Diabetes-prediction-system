export default function StatCard({ label, value, tone = "mint" }) {
  const color = tone === "coral" ? "text-coral" : tone === "blue" ? "text-blue-600" : "text-mint";
  return (
    <div className="panel">
      <p className="text-sm text-slate-500 dark:text-slate-400">{label}</p>
      <p className={`mt-2 text-3xl font-bold ${color}`}>{value}</p>
    </div>
  );
}

