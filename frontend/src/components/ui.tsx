"use client";
import { Check, ChevronDown, Loader2, X } from "lucide-react";
import { Dialog as D, DropdownMenu as M, Select as S, Slider as Sl, Switch as Sw, Tabs as T, ToggleGroup as G, Tooltip as Tt } from "radix-ui";
import { useId, useState, type ComponentProps, type ReactNode } from "react";
import { cn } from "@/lib/format";

const VARIANT = {
  primary: "bg-fg text-bg hover:bg-white",
  secondary: "bg-raised text-fg hover:bg-hover ring-1 ring-inset ring-line-strong/60",
  ghost: "text-muted hover:text-fg hover:bg-raised",
  danger: "bg-bad/15 text-bad hover:bg-bad/25",
};
const SIZE = { sm: "h-8 px-2.5 text-[13px] gap-1.5", md: "h-9 px-3.5 gap-2", lg: "h-11 px-5 text-[15px] gap-2", icon: "size-8 justify-center" };

export type ButtonProps = ComponentProps<"button"> & { variant?: keyof typeof VARIANT; size?: keyof typeof SIZE; busy?: boolean };

export const buttonClass = (variant: keyof typeof VARIANT = "secondary", size: keyof typeof SIZE = "md", className?: string) =>
  cn("inline-flex shrink-0 items-center justify-center whitespace-nowrap rounded-md font-medium transition-colors disabled:pointer-events-none disabled:opacity-45 [&_svg]:size-4 [&_svg]:shrink-0",
    SIZE[size], VARIANT[variant], className);

export function Button({ variant, size, busy, className, children, disabled, type = "button", ...p }: ButtonProps) {
  return (
    <button type={type} disabled={disabled || busy} aria-busy={busy || undefined} className={buttonClass(variant, size, className)} {...p}>
      {busy && <Loader2 className="animate-spin" />}
      {children}
    </button>
  );
}

const box = "w-full rounded-md bg-bg/60 text-fg ring-1 ring-inset ring-line-strong/60 placeholder:text-faint hover:ring-line-strong focus:outline-none focus:ring-2 focus:ring-lamp/70 disabled:opacity-50";
export const Input = ({ className, ...p }: ComponentProps<"input">) => <input className={cn(box, "h-9 px-3", className)} {...p} />;
export const Textarea = ({ className, ...p }: ComponentProps<"textarea">) => <textarea className={cn(box, "block resize-y px-3 py-2 leading-relaxed", className)} {...p} />;

/** Label, control and hint. The control is given the id through a render prop, so labels always work. */
export function Field({ label, hint, children, className, aside }: { label: string; hint?: ReactNode; aside?: ReactNode; className?: string; children: (id: string) => ReactNode }) {
  const id = useId();
  return (
    <div className={cn("space-y-1.5", className)}>
      <div className="flex items-baseline justify-between gap-3">
        <label htmlFor={id} className="text-[13px] font-medium text-muted">{label}</label>
        {aside && <span className="tnum text-xs text-faint">{aside}</span>}
      </div>
      {children(id)}
      {hint && <p className="text-xs leading-relaxed text-faint">{hint}</p>}
    </div>
  );
}

export type Option = { value: string; label: string; hint?: string; icon?: ReactNode };
export const NONE = "__none";

export function Select({ value, onChange, options, id, disabled, className, label }: {
  value: string; onChange: (v: string) => void; options: readonly Option[]; id?: string; disabled?: boolean; className?: string; label?: string;
}) {
  return (
    <S.Root value={value || NONE} onValueChange={(v) => onChange(v === NONE ? "" : v)} disabled={disabled}>
      <S.Trigger id={id} aria-label={label} className={cn(box, "flex h-9 items-center justify-between gap-2 px-3 text-left", className)}>
        <span className="truncate"><S.Value /></span>
        <S.Icon><ChevronDown className="size-4 text-faint" /></S.Icon>
      </S.Trigger>
      <S.Portal>
        <S.Content position="popper" sideOffset={5} className="pop z-50 max-h-80 min-w-(--radix-select-trigger-width) overflow-hidden rounded-lg bg-raised p-1 shadow-2xl shadow-black/50 ring-1 ring-line-strong">
          <S.Viewport>
            {options.map((o) => (
              <S.Item key={o.value || NONE} value={o.value || NONE} className="relative flex cursor-pointer select-none items-center gap-2 rounded-md py-1.5 pl-2.5 pr-8 outline-none data-[highlighted]:bg-hover">
                {o.icon}
                <span className="min-w-0">
                  <S.ItemText>{o.label}</S.ItemText>
                  {o.hint && <span className="block text-xs text-faint">{o.hint}</span>}
                </span>
                <S.ItemIndicator className="absolute right-2.5"><Check className="size-3.5 text-lamp" /></S.ItemIndicator>
              </S.Item>
            ))}
          </S.Viewport>
        </S.Content>
      </S.Portal>
    </S.Root>
  );
}

export function Segmented({ value, onChange, options, label, className }: { value: string; onChange: (v: string) => void; options: readonly Option[]; label: string; className?: string }) {
  return (
    <G.Root type="single" value={value} onValueChange={(v) => v && onChange(v)} aria-label={label} className={cn("flex w-full gap-1 rounded-lg bg-bg/60 p-1 ring-1 ring-inset ring-line-strong/60", className)}>
      {options.map((o) => (
        <G.Item key={o.value} value={o.value} className="flex min-w-0 flex-1 items-center justify-center gap-1.5 truncate rounded-md px-2.5 py-1 text-[13px] font-medium text-muted transition-colors hover:text-fg data-[state=on]:bg-hover data-[state=on]:text-fg [&_svg]:size-4 [&_svg]:shrink-0">
          {o.icon}{o.label}
        </G.Item>
      ))}
    </G.Root>
  );
}

export function Toggle({ checked, onChange, label, hint, disabled }: { checked: boolean; onChange: (v: boolean) => void; label: string; hint?: ReactNode; disabled?: boolean }) {
  const id = useId();
  return (
    <div className="flex items-start justify-between gap-4">
      <label htmlFor={id} className="min-w-0 cursor-pointer">
        <span className="block font-medium">{label}</span>
        {hint && <span className="block text-xs leading-relaxed text-faint">{hint}</span>}
      </label>
      <Sw.Root id={id} checked={checked} onCheckedChange={onChange} disabled={disabled} className="mt-0.5 h-5 w-9 shrink-0 rounded-full bg-hover ring-1 ring-inset ring-line-strong transition-colors data-[state=checked]:bg-fg data-[state=checked]:ring-fg disabled:opacity-50">
        <Sw.Thumb className="block size-4 translate-x-0.5 rounded-full bg-muted transition-transform data-[state=checked]:translate-x-[18px] data-[state=checked]:bg-bg" />
      </Sw.Root>
    </div>
  );
}

export function Slider({ value, onChange, onCommit, min, max, step = 1, label, id, disabled }: {
  value: number; onChange: (v: number) => void; onCommit?: (v: number) => void; min: number; max: number; step?: number; label: string; id?: string; disabled?: boolean;
}) {
  return (
    <Sl.Root id={id} value={[value]} min={min} max={max} step={step} disabled={disabled} onValueChange={([v]) => onChange(v)} onValueCommit={([v]) => onCommit?.(v)} className="relative flex h-6 w-full touch-none select-none items-center data-[disabled]:opacity-50">
      <Sl.Track className="relative h-1 w-full grow rounded-full bg-hover"><Sl.Range className="absolute h-full rounded-full bg-muted" /></Sl.Track>
      <Sl.Thumb aria-label={label} className="block size-4 rounded-full bg-fg shadow ring-4 ring-bg" />
    </Sl.Root>
  );
}

export function Dialog({ open, onOpenChange, title, description, children, wide }: { open: boolean; onOpenChange: (v: boolean) => void; title: string; description?: ReactNode; children: ReactNode; wide?: boolean }) {
  return (
    <D.Root open={open} onOpenChange={onOpenChange}>
      <D.Portal>
        <D.Overlay className="fixed inset-0 z-40 bg-black/65" />
        <D.Content aria-describedby={description ? undefined : ""} className={cn("pop fixed inset-x-4 top-[8vh] z-50 mx-auto max-h-[84vh] overflow-y-auto rounded-xl bg-panel p-6 shadow-2xl ring-1 ring-line-strong", wide ? "max-w-2xl" : "max-w-md")}>
          <div className="mb-5 pr-8">
            <D.Title className="text-lg font-semibold">{title}</D.Title>
            {description && <D.Description className="mt-1 text-muted">{description}</D.Description>}
          </div>
          {children}
          <D.Close className={cn(buttonClass("ghost", "icon"), "absolute right-4 top-4")} aria-label="Close"><X /></D.Close>
        </D.Content>
      </D.Portal>
    </D.Root>
  );
}

/** A button that asks before doing something that can't be undone. */
export function Confirm({ title, body, action, onConfirm, children }: { title: string; body: ReactNode; action: string; onConfirm: () => Promise<unknown> | void; children: (open: () => void) => ReactNode }) {
  const [open, setOpen] = useState(false);
  const [busy, setBusy] = useState(false);
  return (
    <>
      {children(() => setOpen(true))}
      <Dialog open={open} onOpenChange={setOpen} title={title} description={body}>
        <div className="flex justify-end gap-2">
          <Button onClick={() => setOpen(false)}>Keep</Button>
          <Button variant="danger" busy={busy} onClick={async () => {
            setBusy(true);
            try { await onConfirm(); setOpen(false); } finally { setBusy(false); }
          }}>{action}</Button>
        </div>
      </Dialog>
    </>
  );
}

export function Tabs({ value, onChange, tabs, children, className }: { value: string; onChange: (v: string) => void; tabs: { value: string; label: ReactNode }[]; children: ReactNode; className?: string }) {
  return (
    <T.Root value={value} onValueChange={onChange} className={className}>
      <T.List className="flex shrink-0 gap-1 overflow-x-auto border-b px-1">
        {tabs.map((t) => (
          <T.Trigger key={t.value} value={t.value} className="-mb-px whitespace-nowrap border-b-2 border-transparent px-2.5 py-2.5 text-[13px] font-medium text-muted transition-colors hover:text-fg data-[state=active]:border-fg data-[state=active]:text-fg">{t.label}</T.Trigger>
        ))}
      </T.List>
      {children}
    </T.Root>
  );
}
export const TabPanel = ({ className, ...p }: ComponentProps<typeof T.Content>) => <T.Content className={cn("outline-none", className)} {...p} />;

export function Menu({ trigger, items }: { trigger: ReactNode; items: ({ label: string; icon?: ReactNode; onSelect: () => void; danger?: boolean; disabled?: boolean } | false)[] }) {
  return (
    <M.Root>
      <M.Trigger asChild>{trigger}</M.Trigger>
      <M.Portal>
        <M.Content align="end" sideOffset={6} className="pop z-50 min-w-52 rounded-lg bg-raised p-1 shadow-2xl shadow-black/50 ring-1 ring-line-strong">
          {items.filter((i) => !!i).map((i) => (
            <M.Item key={i.label} disabled={i.disabled} onSelect={i.onSelect} className={cn("flex cursor-pointer select-none items-center gap-2.5 rounded-md px-2.5 py-1.5 outline-none data-[highlighted]:bg-hover data-[disabled]:pointer-events-none data-[disabled]:opacity-40 [&_svg]:size-4 [&_svg]:text-faint", i.danger && "text-bad [&_svg]:text-bad")}>
              {i.icon}{i.label}
            </M.Item>
          ))}
        </M.Content>
      </M.Portal>
    </M.Root>
  );
}

export const TipProvider = Tt.Provider;
export function Tip({ text, children, side = "top" }: { text: ReactNode; children: ReactNode; side?: "top" | "right" | "bottom" | "left" }) {
  return (
    <Tt.Root>
      <Tt.Trigger asChild>{children}</Tt.Trigger>
      <Tt.Portal>
        <Tt.Content side={side} sideOffset={6} className="pop z-50 max-w-64 rounded-md bg-fg px-2.5 py-1.5 text-xs font-medium leading-snug text-bg shadow-xl">{text}</Tt.Content>
      </Tt.Portal>
    </Tt.Root>
  );
}

const TONE = { neutral: "bg-raised text-muted", lamp: "bg-lamp-dim text-lamp", good: "bg-good/12 text-good", bad: "bg-bad/12 text-bad", cool: "bg-cool/12 text-cool" };
export type Tone = keyof typeof TONE;
export const Badge = ({ tone = "neutral", children, className }: { tone?: Tone; children: ReactNode; className?: string }) => (
  <span className={cn("inline-flex items-center gap-1.5 whitespace-nowrap rounded-full px-2 py-0.5 text-xs font-medium [&_svg]:size-3", TONE[tone], className)}>{children}</span>
);

export const Panel = ({ className, ...p }: ComponentProps<"section">) => <section className={cn("rounded-xl bg-panel ring-1 ring-inset ring-line", className)} {...p} />;

export const Bar = ({ value, tone = "lamp", label, className }: { value: number; tone?: "lamp" | "muted" | "bad"; label: string; className?: string }) => (
  <div role="progressbar" aria-label={label} aria-valuemin={0} aria-valuemax={100} aria-valuenow={Math.round(value * 100)} className={cn("h-1 overflow-hidden rounded-full bg-hover", className)}>
    <div className={cn("h-full rounded-full transition-[width] duration-700", tone === "lamp" ? "bg-lamp" : tone === "bad" ? "bg-bad" : "bg-muted")} style={{ width: `${Math.min(100, Math.max(0, value * 100))}%` }} />
  </div>
);

export const Empty = ({ icon, title, children, action }: { icon?: ReactNode; title: string; children?: ReactNode; action?: ReactNode }) => (
  <div className="flex flex-col items-center rounded-xl border border-dashed border-line-strong px-6 py-14 text-center">
    {icon && <div className="mb-4 text-faint [&_svg]:size-7 [&_svg]:stroke-[1.5]">{icon}</div>}
    <p className="font-semibold">{title}</p>
    {children && <div className="mt-1 max-w-md text-muted">{children}</div>}
    {action && <div className="mt-5">{action}</div>}
  </div>
);

export const Failed = ({ error, retry }: { error: Error; retry?: () => void }) => (
  <Empty title="This didn't load" action={retry && <Button onClick={retry}>Try again</Button>}>{error.message}</Empty>
);

export const Notice = ({ tone = "neutral", children, action, className }: { tone?: "neutral" | "lamp" | "bad"; children: ReactNode; action?: ReactNode; className?: string }) => (
  <div role={tone === "bad" ? "alert" : undefined} className={cn("flex flex-wrap items-center justify-between gap-x-4 gap-y-2 rounded-lg px-3.5 py-2.5 text-[13px] leading-relaxed", tone === "bad" ? "bg-bad/10 text-bad" : tone === "lamp" ? "bg-lamp-dim/70 text-lamp" : "bg-raised text-muted", className)}>
    <div className="min-w-0 flex-1 basis-64">{children}</div>
    {action}
  </div>
);
