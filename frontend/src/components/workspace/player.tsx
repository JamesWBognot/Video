"use client";
import { Maximize, Pause, Play, Volume2, VolumeX } from "lucide-react";
import { useEffect, useState } from "react";
import { stageLabel } from "@/components/project-card";
import { Button, Notice } from "@/components/ui";
import { fileUrl } from "@/lib/api";
import { clock, cn } from "@/lib/format";
import { STAGES } from "@/lib/options";
import { useWork } from "./context";

/** Subscribe a small component to the playhead. */
export function usePlayhead() {
  const { video, p } = useWork();
  const [t, setT] = useState(0);
  const master = p.exports.find((e) => e.is_master);
  useEffect(() => {
    let raf = 0;
    let last = -1;
    const loop = () => {
      const now = video.current?.currentTime ?? 0;
      if (Math.abs(now - last) > 0.03) setT((last = now));
      raf = requestAnimationFrame(loop);
    };
    raf = requestAnimationFrame(loop);
    return () => cancelAnimationFrame(raf);
  }, [video, master?.video_asset_id]);
  return t;
}

export function Player() {
  const { p, video } = useWork();
  const master = p.exports.find((e) => e.is_master);
  const [playing, setPlaying] = useState(false);
  const [muted, setMuted] = useState(false);
  const ratio = p.aspect.replace(":", "/");
  const toggle = () => { const v = video.current; if (v) void (v.paused ? v.play().catch(() => {}) : v.pause()); };
  useEffect(() => {
    const key = (e: KeyboardEvent) => {
      if (e.code === "Space" && !(e.target as HTMLElement).closest("input,textarea,button,a,[role=slider],[role=combobox],[role=dialog],[role=menu]")) { e.preventDefault(); toggle(); }
    };
    window.addEventListener("keydown", key);
    return () => window.removeEventListener("keydown", key);
  });

  if (!master?.video_asset_id) return <Progress />;
  return (
    <div className="flex h-full min-h-0 flex-col items-center justify-center gap-3">
      {p.needs_render && p.status === "complete" && (
        <Notice tone="lamp" className="w-full max-w-xl shrink-0">This is the last render. Your edits show up after you render again.</Notice>
      )}
      <div className="relative min-h-0 max-w-full flex-1 overflow-hidden rounded-lg bg-black" style={{ aspectRatio: ratio }}>
        <video ref={video} key={master.video_asset_id} src={fileUrl(master.video_asset_id)} poster={master.poster_asset_id ? fileUrl(master.poster_asset_id) : undefined}
          playsInline preload="auto" muted={muted} onPlay={() => setPlaying(true)} onPause={() => setPlaying(false)} onClick={toggle} className="size-full object-contain" />
      </div>
      <div className="flex shrink-0 items-center gap-1">
        <Button variant="ghost" size="icon" onClick={toggle} aria-label={playing ? "Pause" : "Play"}>{playing ? <Pause /> : <Play />}</Button>
        <Time total={master.seconds ?? p.total_seconds} />
        <Button variant="ghost" size="icon" onClick={() => setMuted(!muted)} aria-label={muted ? "Unmute" : "Mute"}>{muted ? <VolumeX /> : <Volume2 />}</Button>
        <Button variant="ghost" size="icon" onClick={() => video.current?.requestFullscreen?.()} aria-label="Full screen"><Maximize /></Button>
      </div>
    </div>
  );
}

function Time({ total }: { total: number }) {
  const t = usePlayhead();
  return <span className="tnum w-32 text-center font-mono text-xs text-muted"><span className="text-fg">{clock(t, true)}</span> / {clock(total, true)}</span>;
}

/** What the player shows until there is a first cut: the real stage list and the latest thing that happened. */
function Progress() {
  const { p } = useWork();
  const at = STAGES.findIndex((s) => s.id === p.stage);
  const ready = p.scenes.filter((s) => s.status === "ready").length;
  const master = p.exports.find((e) => e.is_master);
  return (
    <div className="mx-auto flex h-full w-full max-w-md flex-col justify-center py-6">
      <ol>
        {STAGES.map((s, i) => {
          const done = i < at || p.status === "complete";
          const now = i === at && !done;
          const last = p.events.find((e) => e.stage === s.id);
          return (
            <li key={s.id} className="relative flex gap-4 pb-5 last:pb-0">
              {i < STAGES.length - 1 && <span className={cn("absolute left-[5px] top-4 h-full w-px", done ? "bg-muted" : "bg-line-strong")} />}
              <span className={cn("relative mt-1.5 size-[11px] shrink-0 rounded-full ring-1", done ? "bg-muted ring-muted" : now ? "bg-lamp ring-lamp" : "bg-bg ring-line-strong", now && p.status === "running" && "motion-safe:animate-pulse")} />
              <div className="min-w-0">
                <p className={cn("font-medium", now ? "text-lamp" : !done && "text-faint")}>
                  {s.label}
                  {now && s.id === "visuals" && <span className="tnum ml-2 text-muted">{ready} of {p.scenes.length}</span>}
                  {now && s.id === "edit" && master && <span className="tnum ml-2 text-muted">{Math.round(master.progress * 100)}%</span>}
                </p>
                {(done || now) && last && <p className={cn("mt-0.5 line-clamp-2 text-[13px]", last.level === "error" ? "text-bad" : "text-muted")}>{last.message}</p>}
              </div>
            </li>
          );
        })}
      </ol>
      {p.status !== "running" && <p className="mt-6 text-[13px] text-muted">Stopped at {stageLabel(p.stage).toLowerCase()}.</p>}
    </div>
  );
}
