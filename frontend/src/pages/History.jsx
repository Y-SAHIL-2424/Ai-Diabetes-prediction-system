import { Download } from "lucide-react";
import { useEffect, useState } from "react";
import toast from "react-hot-toast";
import { api } from "../api/client";

export default function History() {
  const [items, setItems] = useState([]);
  useEffect(() => { api.get("/history").then((res) => setItems(res.data)); }, []);
  async function download(id) {
    const response = await api.get(`/reports/download/${id}`, { responseType: "blob" });
    const url = URL.createObjectURL(response.data);
    const link = document.createElement("a");
    link.href = url;
    link.download = `diacare-report-${id}.pdf`;
    link.click();
    URL.revokeObjectURL(url);
    toast.success("Report downloaded");
  }
  return (
    <div className="space-y-6">
      <h2 className="text-3xl font-bold">Prediction history</h2>
      <div className="grid gap-4">
        {items.map((item) => (
          <div key={item.id} className="panel flex flex-col justify-between gap-4 md:flex-row md:items-center">
            <div>
              <h3 className="font-semibold">{item.patient_name}</h3>
              <p className="text-sm text-slate-500">{new Date(item.created_at).toLocaleString()} · {item.result} · {item.risk_category}</p>
            </div>
            <button className="btn-secondary" onClick={() => download(item.id)}><Download size={16} /> PDF</button>
          </div>
        ))}
        {!items.length && <div className="panel text-slate-500">No predictions recorded yet.</div>}
      </div>
    </div>
  );
}

