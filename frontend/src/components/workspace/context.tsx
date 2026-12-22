"use client";
import { createContext, use, type RefObject } from "react";
import { api, refresh } from "@/lib/api";
import type { Project, Scene } from "@/lib/types";

/** Shared by the player, timeline and inspector. Playback time lives in a ref-backed store, not in React state,
 *  so a playing video does not re-render the whole workspace 60 times a second. */
export type Work = {
  p: Project;
  locked: boolean;
  selected: Scene | undefined;
  select: (id: string | null, seek?: boolean) => void;
  video: RefObject<HTMLVideoElement | null>;
  seek: (t: number) => void;
  act: (path: string, method?: string, body?: unknown) => Promise<unknown>;
};
export const WorkContext = createContext<Work | null>(null);
export const useWork = () => {
  const w = use(WorkContext);
  if (!w) throw new Error("useWork outside the workspace");
  return w;
};

export const projectAction = (id: string) => async (path: string, method = "POST", body?: unknown) => {
  const r = await api(`/projects/${id}${path}`, method, body);
  await refresh(`/projects/${id}`, "/dashboard");
  return r;
};
