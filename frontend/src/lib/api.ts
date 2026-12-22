import { QueryClient } from "@tanstack/react-query";
import { toast } from "sonner";

export class ApiError extends Error {
  constructor(public status: number, message: string) {
    super(message);
  }
}

function explain(body: unknown): string {
  const d = (body as { detail?: unknown })?.detail;
  if (typeof d === "string") return d;
  if (Array.isArray(d) && d[0]) {
    const field = String(d[0].loc?.at(-1) ?? "").replaceAll("_", " ");
    return `${field ? field[0].toUpperCase() + field.slice(1) + ": " : ""}${String(d[0].msg).replace(/^Value error, /, "")}`;
  }
  return "Something went wrong. Try again.";
}

export async function api<T = { ok: true }>(path: string, method = "GET", body?: unknown): Promise<T> {
  const form = body instanceof FormData;
  let r: Response;
  try {
    r = await fetch(`/api${path}`, {
      method,
      headers: body && !form ? { "content-type": "application/json" } : undefined,
      body: form ? body : body === undefined ? undefined : JSON.stringify(body),
    });
  } catch {
    throw new ApiError(0, "The server can't be reached. Check your connection and try again.");
  }
  if (!r.ok) throw new ApiError(r.status, explain(await r.json().catch(() => null)));
  return r.json();
}

export const fileUrl = (id: string, download = false) => `/api/assets/${id}/file${download ? "?download=true" : ""}`;

export const queryClient = new QueryClient({
  defaultOptions: {
    queries: {
      queryFn: ({ queryKey }) => api(queryKey[0] as string),
      retry: (n, e) => n < 2 && !(e instanceof ApiError && e.status >= 400 && e.status < 500),
      staleTime: 1500,
    },
    mutations: { onError: (e) => void toast.error(e.message) },
  },
});

/** Refresh every query whose path starts with one of these. */
export const refresh = (...paths: string[]) =>
  Promise.all(paths.map((p) => queryClient.invalidateQueries({ predicate: (q) => String(q.queryKey[0]).startsWith(p) })));
