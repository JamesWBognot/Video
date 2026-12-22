"""Creating projects and predicting what they will cost."""
from dataclasses import dataclass

from sqlalchemy.orm import Session

from ..config import get_settings
from ..models import Project, Workspace
from ..pipeline.schemas import ProjectSettings
from ..pipeline.writing import VIDEO_SHARE
from ..providers.registry import INFO, Toolbox
from ..render.timeline import RESOLUTIONS
from . import credits


class NotReady(Exception):
    """The request cannot work with the providers that are connected."""


@dataclass
class Line:
    label: str
    provider: str
    usd: float
    own_key: bool


def estimate(tools: Toolbox, s: ProjectSettings) -> dict:
    """Expected and worst-case cost, itemised by the provider that would really be used."""
    lines: list[Line] = []

    def add(label: str, pid: str, usd: float) -> None:
        lines.append(Line(label, INFO[pid].name, round(usd, 3), tools.uses_own_key(pid)))

    scenes = max(3, round(s.seconds / 4.2))
    kinds = set()
    if tools.has("reasoning"):
        writing = 0.10 if s.source == "script" else 0.55 + s.seconds * 0.0015
        add("Research, script and storyboard" if s.source == "idea" else "Storyboard", tools.order("reasoning")[0], writing)
    img, vid = tools.order("image", s.image_provider), tools.order("video", s.video_provider)
    takes = {"draft": 1.0, "standard": 1.25, "cinema": 1.5}[s.quality]
    clips = 0
    if img and s.visual_mix in ("auto", "video", "stills"):
        share = {"auto": 0.8, "video": 1.0, "stills": 0.85}[s.visual_mix]
        stills = round(scenes * share)
        add(f"About {stills} pictures", img[0], stills * takes * tools.client(img[0]).estimate_image().usd)
        kinds.add("image")
        want = 1.0 if s.visual_mix == "video" else VIDEO_SHARE[s.quality]
        if vid and want and s.visual_mix != "stills":
            clips = min(stills, max(1, round(scenes * want)))
            c = tools.client(vid[0])
            each = c.estimate(max(c.min_seconds, s.seconds / scenes + 1), "1080p" if s.quality == "cinema" else "720p").usd
            add(f"About {clips} video clips", vid[0], clips * takes * each)
            kinds.add("video")
        if tools.has("reasoning"):
            add("Reviewing every take and the final film", tools.order("reasoning")[0], (stills + clips) * takes * 0.012 + 0.08)
    if s.visual_mix in ("auto", "stock") and (tools.has("stock_video") or tools.has("stock_image")):
        kinds.add("stock")
    kinds.add("motion")
    if voice := tools.order("voice", s.voice_provider):
        add("Narration", voice[0], tools.client(voice[0]).estimate_voice(int(s.seconds * 15)).usd)
    if s.music and (music := tools.order("music", s.music_provider)):
        add("Music", music[0], tools.client(music[0]).estimate_music(s.seconds).usd)
    if sfx := tools.order("sfx"):
        add("Sound effects", sfx[0], tools.client(sfx[0]).estimate_sfx(1.6).usd * scenes * 0.4)
    usd = sum(x.usd for x in lines)
    billed = sum(x.usd for x in lines if not x.own_key)
    render = credits.RENDER_CREDITS_PER_MINUTE[s.resolution] * max(1, -(-s.seconds // 60))
    return {"usd": round(usd, 2), "credits": credits.to_credits(billed) + render, "lines": [x.__dict__ for x in lines],
            "picture_kinds": [k for k in ("video", "image", "stock", "motion") if k in kinds], "clips": clips,
            "billing_enabled": get_settings().billing_enabled}


def problems(tools: Toolbox, s: ProjectSettings) -> list[str]:
    out = []
    if s.source == "idea" and not tools.has("reasoning"):
        out.append("Starting from an idea needs Claude for research and writing. Connect it in Settings > Integrations, or start from your own script.")
    if not tools.has("voice"):
        out.append("No narration voice is available. Connect ElevenLabs or install the built-in voice.")
    if s.visual_mix in ("video",) and not (tools.has("video") and tools.has("image")):
        out.append("Generated footage needs a video provider and an image provider. Connect Gemini or fal.ai for both.")
    if s.visual_mix == "stills" and not tools.has("image"):
        out.append("Generated pictures need Gemini or fal.ai.")
    if s.visual_mix == "stock" and not (tools.has("stock_video") or tools.has("stock_image")):
        out.append("No stock library is available.")
    return out


def check_plan(ws: Workspace, s: ProjectSettings) -> None:
    if not get_settings().billing_enabled:
        return
    plan = credits.PLANS[ws.plan]
    if s.seconds > plan.max_seconds:
        raise NotReady(f"The {plan.name} plan makes videos up to {plan.max_seconds} seconds")
    if RESOLUTIONS[s.resolution] > RESOLUTIONS[plan.max_resolution]:
        raise NotReady(f"The {plan.name} plan exports up to {plan.max_resolution}")


def create(db: Session, ws: Workspace, *, title: str, prompt: str, source_script: str | None, settings: ProjectSettings, budget_usd: float | None = None,
           channel_id: str | None = None, extra: dict | None = None) -> Project:
    p = Project(workspace_id=ws.id, title=title[:200], prompt=prompt, source_script=source_script, channel_id=channel_id,
                settings={**settings.model_dump(), **(extra or {})}, budget_usd=budget_usd or get_settings().default_project_budget_usd, stage="research")
    db.add(p)
    db.flush()
    return p


def start(db: Session, ws: Workspace, p: Project) -> None:
    from ..pipeline.director import start_stage

    s = ProjectSettings(**{k: v for k, v in p.settings.items() if k in ProjectSettings.model_fields})
    tools = Toolbox.load(db, ws.id)
    if issues := problems(tools, s):
        raise NotReady(" ".join(issues))
    check_plan(ws, s)
    credits.hold(db, p, estimate(tools, s)["credits"])
    start_stage(db, p, "research")
