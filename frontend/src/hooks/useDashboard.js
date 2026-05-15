import { useEffect, useState } from "react";
import { api } from "../api/client";

export function useDashboard() {
  const [data, setData] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");
  useEffect(() => {
    api.get("/dashboard").then((res) => setData(res.data)).catch((err) => setError(err.message)).finally(() => setLoading(false));
  }, []);
  return { data, loading, error };
}

