import { useAuth } from "../state/AuthContext";

export default function Profile() {
  const { user } = useAuth();
  return (
    <div className="panel max-w-2xl">
      <h2 className="text-3xl font-bold">Profile</h2>
      <dl className="mt-6 space-y-4">
        <div><dt className="text-sm text-slate-500">Name</dt><dd className="font-semibold">{user?.full_name}</dd></div>
        <div><dt className="text-sm text-slate-500">Email</dt><dd className="font-semibold">{user?.email}</dd></div>
        <div><dt className="text-sm text-slate-500">Security</dt><dd className="font-semibold">JWT authenticated, bcrypt protected</dd></div>
      </dl>
    </div>
  );
}

