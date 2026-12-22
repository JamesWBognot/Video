"use client";
import { closestCenter, DndContext, KeyboardSensor, PointerSensor, useSensor, useSensors, type DragEndEvent } from "@dnd-kit/core";
import { arrayMove, horizontalListSortingStrategy, SortableContext, sortableKeyboardCoordinates, useSortable } from "@dnd-kit/sortable";
import { CSS } from "@dnd-kit/utilities";
import { AlertTriangle, Loader2, Minus, Plus } from "lucide-react";
import { useLayoutEffect, useMemo, useRef, useState } from "react";
import { toast } from "sonner";
import { Button, Tip } from "@/components/ui";
import { fileUrl } from "@/lib/api";
import { clock, cn } from "@/lib/format";
import { THEMES } from "@/lib/options";
import type { Scene } from "@/lib/types";
import { useWork } from "./context";
import { usePlayhead } from "./player";

/** One row per track, all on the same time scale. Drag a scene to reorder it, or its right edge to change the pause after it. */
export function Timeline() {
  const { p, act, locked, seek } = useWork();
  const [px, setPx] = useState(26);
  const strip = useRef<HTMLDivElement>(null);
  // Start with the whole film in view, but never so small that scenes cannot be read.
  useLayoutEffect(() => { if (strip.current && p.total_seconds) setPx(Math.max(14, Math.min(60, (strip.current.clientWidth - 40) / p.total_seconds))); }, [p.id]); // eslint-disable-line react-hooks/exhaustive-deps
  const [order, setOrder] = useState<string[] | null>(null);
  const scenes = useMemo(() => (order ? order.map((id) => p.scenes.find((s) => s.id === id)!).filter(Boolean) : p.scenes), [order, p.scenes]);
  const sensors = useSensors(useSensor(PointerSensor, { activationConstraint: { distance: 6 } }), useSensor(KeyboardSensor, { coordinateGetter: sortableKeyboardCoordinates }));
  const width = p.total_seconds * px;
  const step = px < 14 ? 10 : px < 34 ? 5 : 2;

  const drop = async ({ active, over }: DragEndEvent) => {
    if (!over || active.id === over.id) return;
    const ids = scenes.map((s) => s.id);
    const next = arrayMove(ids, ids.indexOf(String(active.id)), ids.indexOf(String(over.id)));
    setOrder(next);
    try { await act("/scenes/order", "PUT", { ids: next }); } catch (e) { toast.error((e as Error).message); } finally { setOrder(null); }
  };

  return (
    <div className="border-t bg-panel">
      <div className="flex items-center justify-between gap-4 px-4 pt-2 text-xs text-faint">
        <span className="tnum">{p.scenes.length} scenes, {clock(p.total_seconds, true)}</span>
        <span className="flex items-center">
          <Button variant="ghost" size="icon" aria-label="Zoom out" onClick={() => setPx(Math.max(6, px / 1.4))}><Minus /></Button>
          <Button variant="ghost" size="icon" aria-label="Zoom in" onClick={() => setPx(Math.min(120, px * 1.4))}><Plus /></Button>
        </span>
      </div>
      <div ref={strip} className="overflow-x-auto px-4 pb-4">
        <div className="relative" style={{ width: Math.max(width, 200) }}>
          <div className="relative h-6 cursor-pointer" onClick={(e) => seek((e.clientX - e.currentTarget.getBoundingClientRect().left) / px)}>
            {Array.from({ length: Math.floor(p.total_seconds / step) + 1 }, (_, i) => (
              <span key={i} className="tnum pointer-events-none absolute bottom-1 border-l border-line-strong pl-1 font-mono text-[10px] text-faint" style={{ left: i * step * px }}>{clock(i * step)}</span>
            ))}
          </div>
          <DndContext id="timeline" sensors={sensors} collisionDetection={closestCenter} onDragEnd={drop}>
            <SortableContext items={scenes.map((s) => s.id)} strategy={horizontalListSortingStrategy} disabled={locked}>
              <div className="flex">{scenes.map((s) => <Clip key={s.id} s={s} px={px} />)}</div>
            </SortableContext>
          </DndContext>
          <div className="relative mt-1 h-5">
            {scenes.map((s) => s.voice_seconds ? <span key={s.id} title="Narration" className="absolute inset-y-0 rounded-sm bg-cool/25" style={{ left: (s.start + 0.12) * px, width: s.voice_seconds * px }} /> : null)}
          </div>
          <div className="relative mt-1 h-3">
            {p.music_asset_id && p.edit.music !== false && <span title="Music" className="absolute inset-0 rounded-sm bg-good/15" style={{ width }} />}
            {scenes.map((s) => s.sfx_asset_id ? <span key={s.id} title={`Sound effect: ${s.sfx}`} className="absolute inset-y-0 w-1 rounded-sm bg-good" style={{ left: s.start * px }} /> : null)}
          </div>
          <Playhead px={px} />
        </div>
      </div>
    </div>
  );
}

function Playhead({ px }: { px: number }) {
  const { p } = useWork();
  const t = usePlayhead();
  if (!p.exports.some((e) => e.is_master && e.video_asset_id)) return null;
  return <span className="pointer-events-none absolute inset-y-0 z-10 w-px bg-lamp before:absolute before:-left-[4px] before:top-0 before:size-[9px] before:rounded-full before:bg-lamp" style={{ left: t * px }} />;
}

function Clip({ s, px }: { s: Scene; px: number }) {
  const { p, selected, select, locked, act } = useWork();
  const { setNodeRef, attributes, listeners, transform, transition, isDragging } = useSortable({ id: s.id });
  const [extra, setExtra] = useState(0);
  const drag = useRef({ x: 0, d: 0 });
  const asset = p.assets.find((a) => a.id === s.visual_asset_id);
  const theme = THEMES.find((t) => t.value === p.edit.theme) ?? THEMES[1];
  const on = selected?.id === s.id;
  const w = (s.seconds + extra) * px;
  return (
    <div ref={setNodeRef} style={{ width: w, transform: CSS.Translate.toString(transform), transition }} className={cn("relative h-16 shrink-0 pr-0.5", isDragging && "z-20 opacity-80")}>
      <button {...attributes} {...listeners} onClick={() => select(s.id, true)} aria-pressed={on} aria-label={`Scene ${s.idx + 1}: ${s.narration || "no narration"}`}
        className={cn("relative size-full overflow-hidden rounded-md text-left ring-1 ring-inset", on ? "ring-2 ring-lamp" : "ring-line-strong hover:ring-faint")}
        style={asset ? undefined : { background: `linear-gradient(160deg, ${theme.colors[0]}, ${theme.colors[0]} 70%, ${theme.colors[1]} 260%)` }}>
        {asset?.kind === "image" && <span className="absolute inset-0 bg-cover bg-center" style={{ backgroundImage: `url(${fileUrl(asset.id)})` }} />}
        {asset?.kind === "video" && <video src={`${fileUrl(asset.id)}#t=0.5`} preload="metadata" muted className="absolute inset-0 size-full object-cover" />}
        <span className="absolute inset-x-0 bottom-0 flex items-center gap-1 truncate bg-black/65 px-1.5 py-0.5 text-[11px] text-white">
          <span className="tnum">{s.idx + 1}</span>
          {s.status === "working" && <Loader2 className="size-3 animate-spin" />}
          {s.status === "failed" && <AlertTriangle className="size-3 text-bad" />}
          <span className="truncate opacity-75">{s.motion && s.visual_kind === "motion" ? s.motion.headline || s.motion.value || s.motion.template : s.visual_prompt}</span>
        </span>
      </button>
      {!locked && (
        <Tip text={`Pause after: ${(s.pause_after + extra).toFixed(1)} s`}>
          <span role="separator" aria-orientation="vertical" className="absolute inset-y-0 right-0 w-2 cursor-ew-resize rounded-r-md hover:bg-lamp/60"
            onPointerDown={(e) => { e.currentTarget.setPointerCapture(e.pointerId); drag.current = { x: e.clientX, d: 0 }; }}
            onPointerMove={(e) => {
              if (!e.currentTarget.hasPointerCapture(e.pointerId)) return;
              const d = Math.max(-s.pause_after, Math.min(5 - s.pause_after, (e.clientX - drag.current.x) / px));
              drag.current.d = Math.round(d * 10) / 10;
              setExtra(drag.current.d);
            }}
            onPointerUp={async () => {
              const d = drag.current.d;
              if (!d) return;
              try { await act(`/scenes/${s.id}`, "PATCH", { pause_after: Math.round((s.pause_after + d) * 100) / 100 }); } catch (e) { toast.error((e as Error).message); } finally { setExtra(0); drag.current.d = 0; }
            }} />
        </Tip>
      )}
    </div>
  );
}
