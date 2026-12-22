import type { ProjectSettings } from "./types";

export const PLATFORMS = [
  { value: "shorts", label: "YouTube Shorts", aspect: "9:16", seconds: 45 },
  { value: "tiktok", label: "TikTok", aspect: "9:16", seconds: 45 },
  { value: "reels", label: "Instagram Reels", aspect: "9:16", seconds: 45 },
  { value: "youtube", label: "YouTube", aspect: "16:9", seconds: 180 },
  { value: "other", label: "Other", aspect: "16:9", seconds: 60 },
] as const;

export const ASPECTS = [
  { value: "9:16", label: "Vertical 9:16" },
  { value: "16:9", label: "Wide 16:9" },
  { value: "1:1", label: "Square 1:1" },
];
export const RESOLUTIONS = ["720p", "1080p", "1440p", "2160p"].map((v) => ({ value: v, label: v === "2160p" ? "4K (2160p)" : v }));
export const STYLES = ["cinematic", "documentary", "educational", "explainer", "storytelling", "entertainment", "advert"];
export const MOODS = ["cinematic", "tense", "uplifting", "calm", "energetic"];
export const THEMES: { value: string; label: string; colors: [string, string] }[] = [
  { value: "velocity", label: "Velocity", colors: ["#16090B", "#FF2D1F"] },
  { value: "midnight", label: "Midnight", colors: ["#0B1020", "#5B8CFF"] },
  { value: "archive", label: "Archive", colors: ["#F1E8D8", "#B3401F"] },
  { value: "neon", label: "Neon", colors: ["#0D0620", "#FF3DAE"] },
  { value: "terra", label: "Terra", colors: ["#10201A", "#E9B44C"] },
  { value: "clean", label: "Clean", colors: ["#FFFFFF", "#1F5EFF"] },
];
export const QUALITIES = [
  { value: "draft", label: "Draft", hint: "Stills only, one take each. Cheapest way to test an idea." },
  { value: "standard", label: "Standard", hint: "Up to 45% generated footage, up to 2 takes, 720p clips." },
  { value: "cinema", label: "Cinema", hint: "Footage throughout, up to 3 takes, 1080p clips." },
];
export const MIXES = [
  { value: "auto", label: "Best for each scene" },
  { value: "video", label: "Generated footage" },
  { value: "stills", label: "Generated stills" },
  { value: "stock", label: "Stock and archive" },
  { value: "motion", label: "Motion graphics" },
];
export const KIND_LABEL: Record<string, string> = {
  video: "Generated footage", image: "Generated still", stock: "Stock or archive", motion: "Motion graphics", upload: "Your upload",
};
export const TRANSITIONS = ["cut", "fade", "dip_black", "flash", "slide_left", "slide_up", "zoom", "blur", "wipe", "circle"];
export const CAMERAS = ["push_in", "pull_out", "pan_left", "pan_right", "tilt_up", "tilt_down"];
export const TEMPLATES = ["title", "statement", "stat", "timeline", "compare", "list", "quote"];
export const GRADES = ["none", "cinematic", "vintage", "vivid", "mono"];
export const STAGES = [
  { id: "research", label: "Research" }, { id: "script", label: "Script" }, { id: "storyboard", label: "Storyboard" },
  { id: "audio", label: "Voice and music" }, { id: "visuals", label: "Pictures" }, { id: "edit", label: "Edit" },
  { id: "qa", label: "Quality check" }, { id: "export", label: "Export" },
] as const;

export const DEFAULTS: ProjectSettings = {
  source: "idea", platform: "shorts", aspect: "9:16", resolution: "1080p", seconds: 60, style: "cinematic", tone: "confident, vivid",
  audience: "curious general audience", look: "", theme: "auto", voice_provider: null, voice_id: null, voice_speed: 1, music: true,
  music_mood: "auto", music_provider: null, captions: true, caption_style: "bold", quality: "standard", visual_mix: "auto",
  video_provider: null, image_provider: null, review_script: false, review_storyboard: false,
};
