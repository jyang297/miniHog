import type { Metadata } from "next";
import type { ReactNode } from "react";

import { AppShell } from "./AppShell";
import "./globals.css";

export const metadata: Metadata = {
  title: "miniPostHog",
  description: "Local-first product analytics learning system"
};

export default function RootLayout({
  children
}: Readonly<{
  children: ReactNode;
}>) {
  return (
    <html lang="en">
      <body>
        <AppShell>{children}</AppShell>
      </body>
    </html>
  );
}
