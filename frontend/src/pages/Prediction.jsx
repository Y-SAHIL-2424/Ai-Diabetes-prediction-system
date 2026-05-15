import { motion } from "framer-motion";
import { useState } from "react";
import toast from "react-hot-toast";
import { api, apiError } from "../api/client";

const initial = { patient_name: "", pregnancies: 0, glucose: 120, blood_pressure: 72, skin_thickness: 25, insulin: 90, bmi: 28, diabetes_pedigree_function: 0.47, age: 35, physical_activity_level: 5, cholesterol: 180 };
const fields = Object.keys(initial);

export default function Prediction() {
  const [form, setForm] = useState(initial);
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);
  async function submit(event) {
    event.preventDefault();
    setLoading(true);
    try {
      const payload = Object.fromEntries(Object.entries(form).map(([k, v]) => [k, k === "patient_name" ? v : Number(v)]));
      const { data } = await api.post("/predict", payload);
      setResult(data);
      toast.success("Prediction complete");
    } catch (error) {
      toast.error(apiError(error));
    } finally {
      setLoading(false);
    }
  }
  return (
    <div className="grid gap-6 lg:grid-cols-[1.2fr_0.8fr]">
      <form onSubmit={submit} className="panel">
        <h2 className="text-3xl font-bold">New prediction</h2>
        <div className="mt-5 grid gap-4 md:grid-cols-2">
          {fields.map((key) => (
            <label key={key} className="text-sm font-medium capitalize">
              {key.replaceAll("_", " ")}
              <input className="input mt-1" type={key === "patient_name" ? "text" : "number"} step="0.01" required value={form[key]} onChange={(e) => setForm({ ...form, [key]: e.target.value })} />
            </label>
          ))}
        </div>
        <button className="btn-primary mt-5" disabled={loading}>{loading ? "Analyzing..." : "Run prediction"}</button>
      </form>
      <motion.div initial={{ opacity: 0, y: 16 }} animate={{ opacity: 1, y: 0 }} className="panel">
        <h3 className="text-xl font-bold">Result</h3>
        {result ? (
          <div className="mt-4 space-y-4">
            <div className="rounded-lg bg-teal-50 p-4 dark:bg-teal-950">
              <p className="text-sm text-slate-500">Classification</p>
              <p className="text-3xl font-bold text-mint">{result.result}</p>
              <p className="mt-1">{result.risk_category} · {Math.round(result.confidence * 100)}% confidence</p>
            </div>
            <p className="text-sm leading-6 text-slate-600 dark:text-slate-300">{result.explanation.summary}</p>
            <div>
              <h4 className="mb-2 font-semibold">Top contributors</h4>
              {result.explanation.top_contributors.map((item) => <div key={item.feature} className="mb-2 flex justify-between rounded-lg bg-slate-50 p-2 text-sm dark:bg-slate-800"><span>{item.feature.replaceAll("_", " ")}</span><b>{item.impact}</b></div>)}
            </div>
          </div>
        ) : <p className="mt-4 text-sm text-slate-500">Submit clinical values to generate a risk result and explanation.</p>}
      </motion.div>
    </div>
  );
}

