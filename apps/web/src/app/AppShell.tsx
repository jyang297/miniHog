"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";
import type { ReactNode } from "react";

import { products } from "../products/registry";

export function AppShell({ children }: { children: ReactNode }) {
  const pathname = usePathname();

  return (
    <div className="min-h-screen bg-slate-50 text-slate-900">
      <aside className="fixed inset-y-0 left-0 hidden w-64 border-r border-slate-200 bg-white px-4 py-5 md:block">
        <div className="mb-7 px-2">
          <p className="text-xs font-bold uppercase tracking-normal text-emerald-600">miniPostHog</p>
          <h1 className="mt-1 text-xl font-bold tracking-normal text-slate-900">Product OS shell</h1>
        </div>
        <nav className="grid gap-1.5" aria-label="Products">
          {products.map((product) => {
            const Icon = product.icon;
            const isActive = pathname === product.path || (pathname === "/" && product.key === "analytics");

            return (
              <Link
                className={[
                  "flex min-h-[44px] items-center gap-3 rounded-md px-3 text-sm font-semibold transition",
                  isActive ? "bg-slate-900 text-white" : "text-slate-600 hover:bg-slate-100 hover:text-slate-900"
                ].join(" ")}
                href={product.path}
                key={product.key}
              >
                <Icon size={18} />
                <span className="min-w-0 flex-1 truncate">{product.name}</span>
                {product.status === "placeholder" ? (
                  <span className="rounded-full bg-amber-100 px-2 py-0.5 text-[11px] font-bold text-amber-700">
                    shell
                  </span>
                ) : null}
              </Link>
            );
          })}
        </nav>
      </aside>
      <div className="md:pl-64">
        <header className="sticky top-0 z-10 border-b border-slate-200 bg-white/95 px-4 py-3 backdrop-blur md:hidden">
          <p className="text-sm font-bold text-slate-900">miniPostHog</p>
          <nav className="mt-3 flex gap-2 overflow-x-auto pb-1" aria-label="Products">
            {products.map((product) => (
              <Link
                className="whitespace-nowrap rounded-md border border-slate-200 px-3 py-2 text-sm font-semibold text-slate-700"
                href={product.path}
                key={product.key}
              >
                {product.name}
              </Link>
            ))}
          </nav>
        </header>
        {children}
      </div>
    </div>
  );
}
