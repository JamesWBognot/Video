import { clsx, type ClassValue } from "clsx";
import { twMerge } from "tailwind-merge";

export const cn = (...c: ClassValue[]) => twMerge(clsx(c));

export const clock = (s: number, tenths = false) => {
  const v = Math.max(0, s);
  const m = Math.floor(v / 60);
  const rest = tenths ? (Math.floor((v - m * 60) * 10) / 10).toFixed(1).padStart(4, "0") : String(Math.floor(v - m * 60)).padStart(2, "0");
  return `${m}:${rest}`;
};

export const usd = (v: number) => (v > 0 && v < 0.01 ? "<$0.01" : `$${v.toFixed(2)}`);
export const bytes = (n: number) => (n > 1e9 ? `${(n / 1e9).toFixed(1)} GB` : n > 1e6 ? `${(n / 1e6).toFixed(1)} MB` : `${Math.max(1, Math.round(n / 1e3))} KB`);
export const plural = (n: number, one: string, many = `${one}s`) => `${n.toLocaleString("en-US")} ${n === 1 ? one : many}`;
export const sentence = (s: string) => (s ? s[0].toUpperCase() + s.slice(1).replaceAll("_", " ") : "");

const PROVIDERS: Record<string, string> = { builtin: "Built-in", fal: "fal.ai", elevenlabs: "ElevenLabs", kling: "Kling AI", wikimedia: "Wikimedia Commons", upload: "Your upload" };
export const provider = (id: string) => PROVIDERS[id] ?? sentence(id);

export function ago(iso: string): string {
  const s = (Date.now() - new Date(iso).getTime()) / 1000;
  if (s < 45) return "just now";
  if (s < 3600) return `${Math.round(s / 60)} min ago`;
  if (s < 86400) return `${Math.round(s / 3600)} h ago`;
  if (s < 86400 * 7) return `${Math.round(s / 86400)} d ago`;
  return new Date(iso).toLocaleDateString(undefined, { month: "short", day: "numeric", year: "numeric" });
}

export const when = (iso: string, timeZone?: string) =>
  new Date(iso).toLocaleString(undefined, { weekday: "short", month: "short", day: "numeric", hour: "2-digit", minute: "2-digit", timeZone });
