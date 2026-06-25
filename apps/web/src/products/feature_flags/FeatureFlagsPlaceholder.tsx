import { Flag } from "lucide-react";

export function FeatureFlagsPlaceholder() {
  return (
    <main className="min-h-screen px-5 py-5 md:px-8 md:py-8">
      <section className="mx-auto max-w-5xl">
        <div className="mb-6">
          <p className="mb-1.5 text-xs font-bold uppercase tracking-normal text-slate-500">Product shell</p>
          <h1 className="text-3xl font-bold tracking-normal text-slate-800">Feature Flags</h1>
        </div>

        <div className="rounded-lg border border-dashed border-slate-300 bg-white p-8">
          <div className="mb-5 inline-flex h-11 w-11 items-center justify-center rounded-md bg-amber-100 text-amber-700">
            <Flag size={22} />
          </div>
          <h2 className="mb-2 text-xl font-bold tracking-normal text-slate-900">Registered product placeholder</h2>
          <p className="max-w-2xl text-slate-600">
            The Feature Flags product is present in the miniPostHog shell. CRUD, Redis cache, and evaluation will be
            added in a later vertical slice.
          </p>
        </div>
      </section>
    </main>
  );
}
