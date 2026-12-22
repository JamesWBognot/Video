"""Stages 1-3: research, script, storyboard."""
import re
from difflib import SequenceMatcher

from sqlalchemy import delete

from ..db import session_scope
from ..models import Project, Scene
from . import prompts, shooting_script
from .context import Run
from .schemas import ResearchBrief, Script, ScriptReview, Storyboard

VIDEO_SHARE = {"draft": 0.0, "standard": 0.45, "cinema": 1.0}  # share of scenes that may be generated footage


def _update(run: Run, **values) -> None:
    with session_scope() as db:
        p = db.get(Project, run.id)
        for k, v in values.items():
            setattr(p, k, v)


def words(text: str) -> list[str]:
    return re.findall(r"[^\W_]+(?:['’][^\W_]+)*", text.lower())


def research(run: Run) -> None:
    if run.settings["source"] == "script":
        run.say("research", "Skipped: this video uses your own script.")
        return
    b = prompts.brief(run.project.prompt, run.settings, run.channel)
    run.say("research", "Searching the web for facts and angles")
    notes = run.think("research", "web research", lambda c: c.research(system=prompts.RESEARCH_SYSTEM, prompt=prompts.research(b)), 0.35)
    sources = notes.meta["sources"]
    out = run.think("research", "research brief", lambda c: c.structured(
        system=prompts.RESEARCH_SYSTEM, prompt=prompts.structure_research(notes.value, sources), schema=ResearchBrief))
    data = out.value.model_dump()
    # A fact survives only if its source is a page the search really returned.
    kept = [f for f in data["facts"] if f["source_url"] in sources]
    dropped = len(data["facts"]) - len(kept)
    data["facts"] = kept
    data["sources"] = [{"url": u, "title": sources[u]} for u in dict.fromkeys(f["source_url"] for f in kept)]
    _update(run, research=data)
    run.say("research", f"{len(kept)} sourced facts from {len(data['sources'])} pages"
            + (f"; dropped {dropped} without a matching source" if dropped else ""))


def script(run: Run, note: str | None = None) -> None:
    s = run.settings
    if s["source"] == "script":
        parsed = shooting_script.parse(run.project.source_script or "")
        narration = " ".join(x["narration"] for x in parsed["scenes"])
        _update(run, script={"title": parsed["title"] or run.project.title, "description": "", "tags": [], "beats": [
            {"narration": x["narration"], "purpose": "development", "fact_numbers": []} for x in parsed["scenes"] if x["narration"]]})
        if parsed["title"]:
            _update(run, title=parsed["title"][:200])
        run.say("script", f"Using your script: {len(words(narration))} words, {len(parsed['scenes'])} scenes")
        return
    b = prompts.brief(run.project.prompt, s, run.channel)
    target = round(s["seconds"] * prompts.WORDS_PER_SECOND * s["voice_speed"])
    run.say("script", f"Writing about {target} words")
    draft = run.think("script", "script", lambda c: c.structured(
        system=prompts.WRITER_SYSTEM, prompt=prompts.script(b, run.project.research, target, note), schema=Script, effort="high")).value
    for attempt in range(2):
        rev = run.think("script", "script review", lambda c, d=draft: c.structured(
            system=prompts.WRITER_SYSTEM, prompt=prompts.script_review(b, run.project.research, d.model_dump(), target), schema=ScriptReview)).value
        n = len(words(" ".join(x.narration for x in draft.beats)))
        if rev.unsupported_claims:
            run.say("script", f"Review found {len(rev.unsupported_claims)} unsupported claim(s): {'; '.join(rev.unsupported_claims)[:300]}", "warn")
        if rev.revised is None:
            break
        draft = rev.revised
        if not rev.unsupported_claims and abs(n - target) <= target * 0.12 and attempt == 0:
            break
    data = draft.model_dump()
    n = len(words(" ".join(x["narration"] for x in data["beats"])))
    _update(run, script=data, title=data["title"][:200])
    run.say("script", f"Script ready: “{data['title']}”, {n} words")


def picture_kinds(run: Run) -> list[str]:
    """What this project can actually use, given its settings and connected providers."""
    t, mix = run.tools, run.settings["visual_mix"]
    has = {"video": t.has("video") and t.has("image"), "image": t.has("image"), "stock": t.has("stock_video") or t.has("stock_image"), "motion": True}
    if VIDEO_SHARE[run.settings["quality"]] == 0 and mix != "video":
        has["video"] = False
    want = {"auto": ("video", "image", "stock", "motion"), "video": ("video", "motion"), "stills": ("image", "motion"),
            "stock": ("stock", "motion"), "motion": ("motion",)}[mix]
    return [k for k in want if has[k]]


def storyboard(run: Run, note: str | None = None) -> None:
    s = run.settings
    with session_scope() as db:
        run.project = db.get(Project, run.id)
    parsed = shooting_script.parse(run.project.source_script or "") if s["source"] == "script" else None
    directed = parsed and any(not x.get("auto") for x in parsed["scenes"])
    kinds = picture_kinds(run)
    if s["visual_mix"] != "motion" and kinds == ["motion"]:
        run.say("storyboard", "No image, video or stock provider is connected, so every scene will be motion graphics.", "warn")
    if parsed and (directed or not run.tools.has("reasoning")):
        style, scenes = _from_script(run, parsed)
    else:
        style, scenes = _from_model(run, kinds, note)
    with session_scope() as db:
        db.execute(delete(Scene).where(Scene.project_id == run.id))
        for i, x in enumerate(scenes):
            db.add(Scene(project_id=run.id, idx=i, **x))
        p = db.get(Project, run.id)
        p.style = style
        p.edit = {"music_db": -17, "sfx_db": 0, "captions": s["captions"], "caption_style": s["caption_style"], "theme": style["theme"],
                  "grade": style["grade"], "grain": 4, "music": s["music"], **(p.edit or {})}
    tally = {k: sum(x["visual_kind"] == k for x in scenes) for k in ("video", "image", "stock", "motion")}
    run.say("storyboard", f"{len(scenes)} scenes: " + ", ".join(f"{n} {k}" for k, n in tally.items() if n))


def _from_script(run: Run, parsed: dict) -> tuple[dict, list[dict]]:
    s = run.settings
    theme, mood = shooting_script.guess_look(f"{run.project.title} {run.project.prompt} {run.project.source_script}")
    style = {"look": s["look"] or f"{s['style']}, {s['tone']}", "theme": theme if s["theme"] == "auto" else s["theme"],
             "music_mood": mood if s["music_mood"] == "auto" else s["music_mood"], "music_prompt": f"{s['style']} background score",
             "grade": "cinematic", "cast": []}
    out = []
    for x in parsed["scenes"]:
        kind = x["visual_kind"]
        out.append({"narration": x["narration"], "visual_kind": kind, "visual_prompt": x.get("visual_prompt", ""),
                    "camera": x.get("camera", ("push_in", "pan_right", "pull_out", "pan_left")[len(out) % 4]), "motion": x.get("motion"),
                    "overlay": x.get("overlay"), "sfx": x.get("sfx"), "transition": x.get("transition", "cut"), "pause_after": x.get("pause_after", 0.3)})
    return style, out


def _from_model(run: Run, kinds: list[str], note: str | None) -> tuple[dict, list[dict]]:
    s = run.settings
    narration = "\n".join(b["narration"] for b in run.project.script["beats"])
    b = prompts.brief(run.project.prompt or run.project.title, s, run.channel)
    secs = len(words(narration)) / prompts.WORDS_PER_SECOND
    n = (max(3, round(secs / 5.5)), max(4, round(secs / 3.2)))
    max_video = max(1, round(n[1] * VIDEO_SHARE[s["quality"]])) if "video" in kinds else 0
    run.say("storyboard", "Directing the shot list")
    problem = None
    for _ in range(2):
        board = run.think("storyboard", "storyboard", lambda c, p=problem: c.structured(
            system=prompts.BOARD_SYSTEM, schema=Storyboard, effort="high",
            prompt=prompts.storyboard(b, narration, kinds, max_video, n, s["theme"], s["music_mood"], "; ".join(filter(None, (note, p))) or None)), 0.2).value
        want, got = words(narration), words(" ".join(x.narration for x in board.scenes))
        if want == got:
            break
        ratio = SequenceMatcher(None, want, got, autojunk=False).ratio()
        problem = "The last attempt changed the narration. Copy every word exactly."
        if ratio > 0.985:
            break
    else:
        run.say("storyboard", "The storyboard paraphrased the script slightly; the storyboard's wording is used.", "warn")
    style = board.style.model_dump()
    style["cast"] = style["cast"][:3]
    if s["theme"] != "auto":
        style["theme"] = s["theme"]
    if s["music_mood"] != "auto":
        style["music_mood"] = s["music_mood"]
    out, videos = [], 0
    for x in board.scenes:
        d = x.model_dump()
        kind = d["visual_kind"] if d["visual_kind"] in kinds else ("image" if "image" in kinds else kinds[-1])
        if kind == "video":
            videos += 1
            if videos > max_video:
                kind = "image"
        motion = d["motion"] if kind == "motion" and d["motion"] else shooting_script.auto_motion(d["narration"], not out) if kind == "motion" else None
        cast = " ".join(f"[{c}]" for c in d["cast_ids"])
        out.append({"narration": d["narration"], "visual_kind": kind, "visual_prompt": f"{d['visual_prompt']} {cast}".strip(), "camera": d["camera"],
                    "motion": motion, "overlay": (d["overlay"] or None) and d["overlay"][:120], "sfx": d["sfx"][:200] or None, "transition": d["transition"],
                    "pause_after": max(0.0, min(1.5, d["pause_after"]))})
    return style, out
