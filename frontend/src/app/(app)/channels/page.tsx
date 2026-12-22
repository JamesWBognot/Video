"use client";
import { useQuery } from "@tanstack/react-query";
import { CalendarClock, Plus } from "lucide-react";
import Link from "next/link";
import { useState } from "react";
import { ChannelForm, scheduleText } from "@/components/channel-form";
import { Page } from "@/components/shell";
import { Badge, Button, Dialog, Empty, Failed, Panel } from "@/components/ui";
import { plural, when } from "@/lib/format";
import type { Channel } from "@/lib/types";

export default function ChannelsPage() {
  const [creating, setCreating] = useState(false);
  const q = useQuery<{ items: Channel[] }>({ queryKey: ["/channels"] });
  const add = <Button variant="primary" onClick={() => setCreating(true)}><Plus />New channel</Button>;
  return (
    <Page title="Channels" intro="A channel makes videos on a subject to a schedule. Finished videos wait for your approval unless you say otherwise." actions={!!q.data?.items.length && add}>
      {q.error && !q.data ? <Failed error={q.error} /> : !q.data ? <div className="skeleton h-40 rounded-xl" /> : !q.data.items.length ? (
        <Empty icon={<CalendarClock />} title="No channels yet" action={add}>For example: three Formula 1 videos every week, ready on Monday, Wednesday and Friday at 17:00.</Empty>
      ) : (
        <Panel className="divide-y divide-line">
          {q.data.items.map((c) => (
            <Link key={c.id} href={`/channels/${c.id}`} className="flex flex-wrap items-center gap-x-6 gap-y-2 px-5 py-4 first:rounded-t-xl last:rounded-b-xl hover:bg-raised">
              <div className="min-w-0 flex-1 basis-64">
                <p className="flex items-center gap-2 font-medium">{c.name}<Badge tone={c.last_error ? "bad" : c.active ? "good" : "neutral"}>{c.last_error ? "Needs attention" : c.active ? "On" : "Off"}</Badge></p>
                <p className="truncate text-[13px] text-muted">{c.niche}</p>
              </div>
              <div className="text-[13px] text-muted sm:w-64">
                <p>{scheduleText(c)}</p>
                <p className="text-faint">{c.next_slot_at ? `Next: ${when(c.next_slot_at, c.timezone)}` : "Nothing scheduled"}</p>
              </div>
              <p className="tnum text-[13px] text-faint sm:w-36 sm:text-right">{plural(c.videos, "video")}, {plural(c.topics_left, "topic")} left</p>
            </Link>
          ))}
        </Panel>
      )}
      <Dialog wide open={creating} onOpenChange={setCreating} title="New channel"><ChannelForm onDone={() => setCreating(false)} /></Dialog>
    </Page>
  );
}
