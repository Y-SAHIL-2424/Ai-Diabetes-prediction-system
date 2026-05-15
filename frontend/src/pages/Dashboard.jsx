import { Area, AreaChart, CartesianGrid, ResponsiveContainer, Tooltip, XAxis, YAxis } from "recharts";
import Loader from "../components/Loader";
import StatCard from "../components/StatCard";
import { useDashboard } from "../hooks/useDashboard";

export default function Dashboard() {
  const { data, loading, error } = useDashboard();
  if (loading) return <Loader />;
  if (error) return <div className="panel text-red-600">{error}</div>;
  return (
    <div className="space-y-6">
      <div>
        <h2 className="text-3xl font-bold">Dashboard</h2>
        <p className="text-slate-500">Risk volume, trends, model performance, and activity.</p>
      </div>
      <div className="grid gap-4 md:grid-cols-4">
        <StatCard label="Total predictions" value={data.total_predictions} />
        <StatCard label="Diabetic" value={data.diabetic_count} tone="coral" />
        <StatCard label="Non-diabetic" value={data.non_diabetic_count} tone="blue" />
        <StatCard label="Average risk" value={`${Math.round(data.average_risk * 100)}%`} />
      </div>
      <div className="grid gap-4 lg:grid-cols-3">
        <div className="panel lg:col-span-2">
          <h3 className="mb-4 font-semibold">Prediction trend</h3>
          <div className="h-72">
            <ResponsiveContainer width="100%" height="100%">
              <AreaChart data={data.trends}>
                <CartesianGrid strokeDasharray="3 3" />
                <XAxis dataKey="date" />
                <YAxis domain={[0, 1]} />
                <Tooltip />
                <Area type="monotone" dataKey="probability" stroke="#0f766e" fill="#99f6e4" />
              </AreaChart>
            </ResponsiveContainer>
          </div>
        </div>
        <div className="panel">
          <h3 className="mb-4 font-semibold">Recent activity</h3>
          <div className="space-y-3">
            {data.recent_activity.map((item, index) => <div key={index} className="rounded-lg bg-slate-50 p-3 text-sm dark:bg-slate-800"><b>{item.action}</b><p className="text-slate-500">{item.detail}</p></div>)}
            {!data.recent_activity.length && <p className="text-sm text-slate-500">No activity yet.</p>}
          </div>
        </div>
      </div>
    </div>
  );
}

