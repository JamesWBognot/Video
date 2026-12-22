"use client";
import { QueryClientProvider } from "@tanstack/react-query";
import type { ReactNode } from "react";
import { Toaster } from "sonner";
import { queryClient } from "@/lib/api";
import { TipProvider } from "./ui";

export function Providers({ children }: { children: ReactNode }) {
  return (
    <QueryClientProvider client={queryClient}>
      <TipProvider delayDuration={250}>{children}</TipProvider>
      <Toaster theme="dark" position="bottom-right" toastOptions={{ style: { background: "var(--color-raised)", border: "1px solid var(--color-line-strong)", color: "var(--color-fg)", fontFamily: "var(--font-sans)" } }} />
    </QueryClientProvider>
  );
}
