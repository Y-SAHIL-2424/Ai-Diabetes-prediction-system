import { Bar, BarChart, CartesianGrid, Legend, ResponsiveContainer, Tooltip, XAxis, YAxis } from "recharts";
import Loader from "../components/Loader";
import { useDashboard } from "../hooks/useDashboard";

export default function Analytics() {
  const { data, loading } = useDashboard();
  if (loading) return <Loader />;
  const featureData = Object.entries(data.feature_averages).map(([feature, value]) => ({ feature: feature.replaceAll("_", " "), value }));
  const modelRows = Object.entries(data.model_metrics.models || {}).map(([name, metrics]) => ({ name, ...metrics }));
  return (
    <div className="space-y-6">
      <h2 className="text-3xl font-bold">Analytics</h2>
      <div className="panel">
        <h3 className="mb-4 font-semibold">Feature averages</h3>
        <div className="h-80">
          <ResponsiveContainer width="100%" height="100%">
            <BarChart data={featureData}>
              <CartesianGrid strokeDasharray="3 3" />
              <XAxis dataKey="feature" hide />
              <YAxis />
              <Tooltip />
              <Bar dataKey="value" fill="#0f766e" />
            </BarChart>
          </ResponsiveContainer>
        </div>
      </div>
      <div className="panel overflow-x-auto">
        <h3 className="mb-4 font-semibold">Model comparison</h3>
        <table className="w-full min-w-[720px] text-sm">
          <thead><tr className="text-left text-slate-500">{["Model", "Accuracy", "Precision", "Recall", "F1", "ROC-AUC"].map((h) => <th key={h} className="p-2">{h}</th>)}</tr></thead>
          <tbody>{modelRows.map((row) => <tr key={row.name} className="border-t border-slate-100 dark:border-slate-800"><td className="p-2 font-semibold">{row.name}</td><td className="p-2">{row.accuracy}</td><td className="p-2">{row.precision}</td><td className="p-2">{row.recall}</td><td className="p-2">{row.f1}</td><td className="p-2">{row.roc_auc}</td></tr>)}</tbody>
        </table>
      </div>
    </div>
  );
}

