export type Aspect = "9:16" | "16:9" | "1:1";
export type Resolution = "720p" | "1080p" | "1440p" | "2160p";
export type Status = "draft" | "running" | "review" | "paused" | "complete" | "failed" | "cancelled";
export type Stage = "research" | "script" | "storyboard" | "audio" | "visuals" | "edit" | "qa" | "export";
export type VisualKind = "video" | "image" | "stock" | "motion" | "upload";

export type ProjectSettings = {
  source: "idea" | "script";
  platform: "tiktok" | "reels" | "shorts" | "youtube" | "other";
  aspect: Aspect;
  resolution: Resolution;
  seconds: number;
  style: string;
  tone: string;
  audience: string;
  look: string;
  theme: string;
  voice_provider: string | null;
  voice_id: string | null;
  voice_speed: number;
  music: boolean;
  music_mood: string;
  music_provider: string | null;
  captions: boolean;
  caption_style: "bold" | "clean" | "boxed";
  quality: "draft" | "standard" | "cinema";
  visual_mix: "auto" | "video" | "stills" | "stock" | "motion";
  video_provider: string | null;
  image_provider: string | null;
  review_script: boolean;
  review_storyboard: boolean;
};

export type Card = {
  id: string; title: string; status: Status; stage: Stage; error: string | null; created_at: string; updated_at: string;
  aspect: Aspect; seconds: number; platform: string; style: string; spent_usd: number; credits_spent: number;
  poster_asset_id: string | null; scenes: number; channel_id: string | null; video_asset_id: string | null; progress: number;
};

export type MotionItem = { value?: string; label?: string };
export type Motion = {
  template: string; headline?: string; kicker?: string; sub?: string; emphasis?: string; value?: string; unit?: string;
  label?: string; backdrop?: string; items?: MotionItem[];
};

export type Scene = {
  id: string; idx: number; narration: string; visual_kind: VisualKind; visual_prompt: string; camera: string; motion: Motion | null;
  overlay: string | null; sfx: string | null; transition: string; pause_after: number; clip_in: number;
  status: "planned" | "working" | "ready" | "failed"; error: string | null;
  voice_asset_id: string | null; visual_asset_id: string | null; sfx_asset_id: string | null; voice_seconds: number | null;
  start: number; seconds: number; review: { score?: number } | null;
};

export type Asset = {
  id: string; kind: string; provider: string; model: string; mime: string; width: number | null; height: number | null;
  seconds: number | null; size_bytes: number; cost_usd: number; prompt: string | null;
  license: Record<string, string> | null; rejected: string | null; scene_id: string | null; project_id: string | null;
  created_at: string; project_title?: string;
};

export type Export = {
  id: string; aspect: Aspect; resolution: Resolution; status: "queued" | "rendering" | "ready" | "failed"; progress: number;
  error: string | null; is_master: boolean; outdated?: boolean; video_asset_id: string | null; poster_asset_id: string | null;
  srt_asset_id: string | null; seconds: number | null; updated_at: string;
  project_id?: string; project_title?: string; size_bytes?: number | null;
};

export type Edit = {
  music_db: number; sfx_db: number; captions: boolean; caption_style: string; theme: string; grade: string; grain: number; music: boolean;
};

export type Project = Omit<Card, "scenes"> & {
  prompt: string; source_script: string | null; settings: ProjectSettings; budget_usd: number;
  research: {
    summary: string; facts: { claim: string; source_url: string; confidence: string }[]; angles: string[]; hooks: string[];
    cautions: string[]; sources: { url: string; title: string }[];
  } | null;
  script: { title: string; description: string; tags: string[]; beats: { narration: string; purpose: string; fact_numbers: number[] }[] } | null;
  style: { look: string; theme: string; music_mood: string; grade: string } | null;
  edit: Partial<Edit>;
  qa: {
    passed: boolean; at: string; score: number | null; checks: { name: string; detail: string; ran: boolean }[];
    findings: { code: string; severity: "error" | "warn"; message: string; at: number | null; scene_id: string | null }[];
  } | null;
  needs_render: boolean; music_asset_id: string | null; total_seconds: number; active_jobs: Record<string, number>;
} & { scenes: Scene[]; assets: Asset[]; exports: Export[]; events: { id: number; stage: string; level: string; message: string; at: string }[] };

export type Integration = {
  id: string; name: string; capabilities: string[]; summary: string; needs_key: boolean; key_url: string; pricing: string;
  commercial: string; evidence: "live" | "contract"; state: "off" | "unverified" | "working" | "error";
  source: "own" | "platform" | null; hint: string | null; last_ok_at: string | null; last_error: string | null;
};

export type Voice = { provider: string; id: string; name: string; description: string; gender: string; accent: string };

export type Estimate = {
  usd: number; credits: number; lines: { label: string; provider: string; usd: number; own_key: boolean }[];
  picture_kinds: string[]; clips: number; problems: string[]; balance: number; billing_enabled: boolean;
};

export type Me = {
  email: string; name: string; billing_enabled: boolean;
  workspace: { id: string; name: string; plan: string; credits: number; monthly_budget_usd: number; defaults: Partial<ProjectSettings> };
};

export type Channel = {
  id: string; name: string; niche: string; guidelines: string; settings: Partial<ProjectSettings>; weekdays: number[]; publish_time: string;
  timezone: string; lead_hours: number; active: boolean; require_approval: boolean; connection_id: string | null;
  privacy: "private" | "unlisted" | "public"; next_slot_at: string | null; last_error: string | null; topics_left: number; videos: number;
};
export type ChannelDetail = Channel & {
  upcoming: string[]; planning: boolean;
  topics: { id: string; title: string; angle: string; source: "user" | "ai"; has_script: boolean; project_id: string | null }[];
};

export type Publication = {
  id: string; project_id: string; project_title: string; channel_id: string | null; connection_id: string | null; title: string;
  description: string; tags: string[]; privacy: "private" | "unlisted" | "public"; status: string; scheduled_for: string | null;
  external_url: string | null; error: string | null; video_asset_id: string | null; poster_asset_id: string | null;
  aspect: Aspect | null; seconds: number | null; qa_passed: boolean | null; stale: boolean;
};
