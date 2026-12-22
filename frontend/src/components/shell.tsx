"use client";
import { useQuery } from "@tanstack/react-query";
import { BarChart3, CalendarClock, Clapperboard, Coins, LayoutGrid, Library, LogOut, Menu as MenuIcon, Plus, Send, Settings, X } from "lucide-react";
import Link from "next/link";
import { usePathname, useRouter } from "next/navigation";
import { createContext, use, useEffect, useState, type ReactNode } from "react";
import { api, ApiError, queryClient } from "@/lib/api";
import { cn } from "@/lib/format";
import type { Me, Publication } from "@/lib/types";
import { Logo } from "./logo";
import { Button, buttonClass, Failed } from "./ui";

const MeContext = createContext<Me | null>(null);
export const useMe = () => {
  const me = use(MeContext);
  if (!me) throw new Error("useMe outside the app shell");
  return me;
};

const NAV = [
  { href: "/", label: "Dashboard", icon: LayoutGrid },
  { href: "/library", label: "Library", icon: Library },
  { href: "/channels", label: "Channels", icon: CalendarClock },
  { href: "/publishing", label: "Publishing", icon: Send },
  { href: "/usage", label: "Usage", icon: BarChart3 },
  { href: "/settings", label: "Settings", icon: Settings },
];

export function Shell({ children }: { children: ReactNode }) {
  const path = usePathname();
  const router = useRouter();
  const [open, setOpen] = useState(false);
  const me = useQuery<Me>({ queryKey: ["/auth/me"], staleTime: 15_000 });
  const pubs = useQuery<{ items: Publication[] }>({ queryKey: ["/publications"], enabled: !!me.data, staleTime: 30_000 });
  const out = me.error instanceof ApiError && me.error.status === 401;
  useEffect(() => { if (out) router.replace("/login"); }, [out, router]);
  useEffect(() => setOpen(false), [path]);

  if (me.error && !out) return <div className="p-10"><Failed error={me.error} retry={() => me.refetch()} /></div>;
  if (!me.data) return <div className="min-h-dvh" aria-busy="true" />;
  const waiting = pubs.data?.items.filter((p) => p.status === "awaiting_approval").length ?? 0;

  const side = (
    <>
      <div className="flex items-center justify-between px-2">
        <Link href="/" aria-label="Reelforge dashboard"><Logo /></Link>
        <button className={cn(buttonClass("ghost", "icon"), "lg:hidden")} onClick={() => setOpen(false)} aria-label="Close menu"><X /></button>
      </div>
      <Link href="/new" className={buttonClass("primary", "md", "mt-6 w-full")}><Plus />New video</Link>
      <nav className="mt-5 space-y-0.5" aria-label="Main">
        {NAV.map(({ href, label, icon: Icon }) => {
          const on = href === "/" ? path === "/" : path.startsWith(href);
          return (
            <Link key={href} href={href} aria-current={on ? "page" : undefined} className={cn("flex items-center gap-2.5 rounded-md px-2.5 py-1.5 font-medium text-muted transition-colors hover:bg-raised hover:text-fg", on && "bg-raised text-fg")}>
              <Icon className="size-4 shrink-0" />{label}
              {href === "/publishing" && waiting > 0 && <span className="tnum ml-auto rounded-full bg-lamp-dim px-1.5 text-xs text-lamp" title="Waiting for approval">{waiting}</span>}
            </Link>
          );
        })}
      </nav>
      <div className="mt-auto space-y-3">
        {me.data.billing_enabled && (
          <Link href="/settings?tab=billing" className="flex items-center gap-2.5 rounded-md px-2.5 py-1.5 text-muted hover:bg-raised hover:text-fg">
            <Coins className="size-4" /><span className="tnum">{me.data.workspace.credits.toLocaleString("en-US")} credits</span>
          </Link>
        )}
        <div className="flex items-center gap-2 border-t pl-2.5 pt-3">
          <div className="min-w-0 flex-1">
            <p className="truncate font-medium">{me.data.workspace.name}</p>
            <p className="truncate text-xs text-faint">{me.data.email}</p>
          </div>
          <Button variant="ghost" size="icon" aria-label="Sign out" onClick={async () => { await api("/auth/logout", "POST"); queryClient.clear(); router.replace("/login"); }}><LogOut /></Button>
        </div>
      </div>
    </>
  );

  return (
    <MeContext value={me.data}>
      <div className="lg:grid lg:grid-cols-[224px_minmax(0,1fr)]">
        <aside className="sticky top-0 hidden h-dvh flex-col border-r px-3 py-4 lg:flex">{side}</aside>
        <header className="sticky top-0 z-30 flex items-center gap-3 border-b bg-bg/95 px-4 py-2.5 lg:hidden">
          <Button variant="ghost" size="icon" onClick={() => setOpen(true)} aria-label="Open menu"><MenuIcon /></Button>
          <Logo />
          <Link href="/new" className={buttonClass("primary", "sm", "ml-auto")}><Clapperboard />New</Link>
        </header>
        {open && (
          <div className="fixed inset-0 z-40 lg:hidden">
            <button className="absolute inset-0 bg-black/60" onClick={() => setOpen(false)} aria-label="Close menu" />
            <aside className="absolute inset-y-0 left-0 flex w-64 flex-col bg-panel px-3 py-4">{side}</aside>
          </div>
        )}
        <main className="min-w-0">{children}</main>
      </div>
    </MeContext>
  );
}

export const Page = ({ title, intro, actions, children, narrow }: { title: string; intro?: ReactNode; actions?: ReactNode; children: ReactNode; narrow?: boolean }) => (
  <div className={cn("mx-auto w-full px-4 pb-20 pt-7 sm:px-8 sm:pt-9", narrow ? "max-w-4xl" : "max-w-7xl")}>
    <div className="mb-7 flex flex-wrap items-end justify-between gap-4">
      <div className="min-w-0">
        <h1 className="text-2xl font-semibold">{title}</h1>
        {intro && <p className="mt-1 max-w-2xl text-muted">{intro}</p>}
      </div>
      {actions && <div className="flex flex-wrap gap-2">{actions}</div>}
    </div>
    {children}
  </div>
);
