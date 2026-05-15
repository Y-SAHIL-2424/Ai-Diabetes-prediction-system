import { motion } from "framer-motion";
import { ArrowRight, ShieldCheck, Stethoscope } from "lucide-react";
import { Link } from "react-router-dom";

export default function Landing() {
  return (
    <main className="min-h-screen bg-[#f4fbf9] text-ink">
      <section className="relative min-h-[86vh] overflow-hidden bg-[url('https://images.unsplash.com/photo-1576091160550-2173dba999ef?auto=format&fit=crop&w=1800&q=80')] bg-cover bg-center">
        <div className="absolute inset-0 bg-gradient-to-r from-white via-white/85 to-white/25" />
        <nav className="relative z-10 mx-auto flex max-w-7xl items-center justify-between px-6 py-5">
          <div className="text-xl font-bold text-mint">DiaCare AI</div>
          <div className="flex gap-3">
            <Link className="btn-secondary" to="/login">Login</Link>
            <Link className="btn-primary" to="/register">Register</Link>
          </div>
        </nav>
        <motion.div initial={{ opacity: 0, y: 18 }} animate={{ opacity: 1, y: 0 }} className="relative z-10 mx-auto max-w-7xl px-6 py-20">
          <div className="max-w-2xl">
            <div className="mb-4 inline-flex items-center gap-2 rounded-full bg-white/85 px-3 py-1 text-sm text-mint"><ShieldCheck size={16} /> Secure clinical AI workspace</div>
            <h1 className="text-5xl font-bold leading-tight md:text-7xl">DiaCare AI</h1>
            <p className="mt-5 text-lg leading-8 text-slate-700">Predict diabetes risk, explain drivers with SHAP-backed intelligence, track history, and generate clinical PDF reports from one healthcare SaaS dashboard.</p>
            <Link className="btn-primary mt-8" to="/register">Start assessment <ArrowRight size={18} /></Link>
          </div>
        </motion.div>
      </section>
      <section className="mx-auto grid max-w-7xl gap-4 px-6 py-8 md:grid-cols-3">
        {["Real trained ML pipeline", "Explainable risk narratives", "Secure patient history"].map((item) => (
          <div key={item} className="panel flex items-center gap-3"><Stethoscope className="text-mint" /> <span className="font-semibold">{item}</span></div>
        ))}
      </section>
    </main>
  );
}

