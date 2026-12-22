"""Stages 6-8: edit, quality control, export."""
import logging
import os
import shutil
import time
from difflib import SequenceMatcher
from pathlib import Path

from sqlalchemy import select

from ..config import get_settings
from ..db import session_scope
from ..models import Asset, Export, Project, Scene, now
from ..providers.base import Cost, MediaResult, ProviderError
from ..render import captions, inspect, timeline
from ..render.compose import Look, ShotSource, SoundCue, assemble, mix_audio
from ..render.ffmpeg import grab
from ..render.ffmpeg import run as ff
from ..render.theme import THEMES
from ..services import credits
from ..storage import storage
from . import prompts
from .context import Run, workdir
from .schemas import FilmReview
from .writing import words as split_words

log = logging.getLogger("reelforge.finishing")
REGENERATE = ("video", "image", "stock")


def _master(run: Run) -> str:
    """The export row for the project's own aspect and resolution."""
    with session_scope() as db:
        e = db.scalar(select(Export).where(Export.project_id == run.id, Export.is_master))
        if e is None:
            e = Export(project_id=run.id, is_master=True, aspect=run.settings["aspect"], resolution=run.settings["resolution"])
            db.add(e)
        e.status, e.progress, e.error = "rendering", 0, None
        db.flush()
        return e.id


def drop_old_shots(db=None, keep_days: float = 3) -> None:
    """Rendered shots only make the next edit faster. Remove those of films nobody has edited for a while."""
    root = get_settings().data_dir / "shots"
    for d in root.iterdir() if root.exists() else ():
        if time.time() - d.stat().st_mtime > keep_days * 86400:
            shutil.rmtree(d, ignore_errors=True)


def render_export(run: Run, export_id: str) -> None:
    """Render the current edit at one aspect and resolution. Motion scenes are re-laid out natively, footage is re-framed."""
    with session_scope() as db:
        ex = db.get(Export, export_id)
        p = db.get(Project, run.id)
        if ex is None:
            return
        aspect, res, edit, music_id, pid = ex.aspect, ex.resolution, p.edit or {}, p.music_asset_id, int(p.id[:6], 16)
        ex.status, ex.error = "rendering", None
        scenes = list(db.scalars(select(Scene).where(Scene.project_id == run.id).order_by(Scene.idx)))
        ids = {i for s in scenes for i in (s.voice_asset_id, s.visual_asset_id, s.sfx_asset_id) if i} | ({music_id} if music_id else set())
        assets = {a.id: a for a in db.scalars(select(Asset).where(Asset.id.in_(ids)))}
        old = [ex.video_asset_id, ex.poster_asset_id, ex.srt_asset_id]
    if not scenes:
        raise ValueError("There are no scenes to render")
    cut = timeline.build(scenes)
    w, h = timeline.frame_size(aspect, res)
    path = lambda i: storage().local(assets[i].storage_key)  # noqa: E731
    sources = []
    for s in scenes:
        a = assets.get(s.visual_asset_id or "")
        kind = a.kind if a else "motion"
        sources.append(ShotSource(kind, path(a.id) if a else None, s.motion, s.camera, s.clip_in, s.overlay or None, pid + s.idx))
    cues = []
    for shot, s in zip(cut.shots, scenes, strict=True):
        if s.sfx_asset_id in assets:
            cues.append(SoundCue(path(s.sfx_asset_id), max(0, shot.start - 0.08), -15))
    last = [0.0]

    def progress(x: float) -> None:
        if x - last[0] >= 0.03:
            last[0] = x
            with session_scope() as db:
                db.get(Export, export_id).progress = round(x, 2)

    with workdir() as tmp:
        voices = [(path(s.voice_asset_id), shot.voice_at) for shot, s in zip(cut.shots, scenes, strict=True) if s.voice_asset_id in assets]
        track = mix_audio(voices, cues, path(music_id) if music_id in assets and edit.get("music", True) else None, cut.total, tmp,
                          edit.get("music_db", -17), edit.get("sfx_db", 0))
        look = Look(THEMES[edit.get("theme", "midnight")], edit.get("caption_style", "bold"), edit.get("captions", True), edit.get("grain", 4), edit.get("grade", "cinematic"))
        cache = get_settings().data_dir / "shots" / run.id
        cache.mkdir(parents=True, exist_ok=True)
        os.utime(cache)
        out = assemble(cut, sources, track, look, w, h, tmp, cache, tmp / "film.mp4", progress)
        poster = grab(out, min(cut.shots[0].start + cut.shots[0].seconds * 0.7, cut.total / 2), tmp / "poster.jpg", 720)
        srt = tmp / "captions.srt"
        srt.write_text(captions.srt(cut.words, cut.total), encoding="utf-8")
        free = Cost(0, cut.total, "seconds")
        with session_scope() as db:
            ex = db.get(Export, export_id)
            ex.video_asset_id = run.save(db, MediaResult(out, "video/mp4", free, res), "render", "reelforge", size=(w, h), seconds=cut.total).id
            ex.poster_asset_id = run.save(db, MediaResult(poster, "image/jpeg", free, res), "poster", "reelforge").id
            ex.srt_asset_id = run.save(db, MediaResult(srt, "application/x-subrip", free, res), "captions", "reelforge").id
            ex.seconds, ex.progress = round(cut.total, 2), 1
            if not ex.is_master:
                ex.status = "ready"
            for a in db.scalars(select(Asset).where(Asset.id.in_([i for i in old if i]))):
                storage().delete(a.storage_key)
                db.delete(a)
        _bill_render(run, res, cut.total)


def _bill_render(run: Run, res: str, seconds: float) -> None:
    minutes = max(1, int(-(-seconds // 60)))
    with session_scope() as db:
        credits.record(db, key=f"render:{run.job_id}", workspace_id=run.ws, project_id=run.id, provider="reelforge", model=res, operation="render",
                       cost=Cost(0, seconds, "seconds"), own_key=False, credits=credits.RENDER_CREDITS_PER_MINUTE[res] * minutes)


def edit(run: Run) -> None:
    scenes = run.scenes()
    cut = timeline.build(scenes)
    run.say("edit", f"Cutting {len(scenes)} scenes to {cut.total:.1f} s and mixing the sound")
    with session_scope() as db:
        db.get(Project, run.id).needs_render = False
    render_export(run, _master(run))
    run.say("edit", "First cut rendered")


def _word_match(a: str, b: str) -> float:
    return SequenceMatcher(None, split_words(a), split_words(b), autojunk=False).ratio()


def qa(run: Run) -> bool:
    """Check the rendered film. Returns True if some scenes were sent back for new pictures."""
    with session_scope() as db:
        p = db.get(Project, run.id)
        ex = db.scalar(select(Export).where(Export.project_id == run.id, Export.is_master))
        film = storage().local(db.get(Asset, ex.video_asset_id).storage_key)
        round_, captions_on = p.qa_round, (p.edit or {}).get("captions", True)
    scenes = run.scenes()
    cut = timeline.build(scenes)
    at = lambda t: next((s.scene_id for s in reversed(cut.shots) if s.start <= t + 0.01), None)  # noqa: E731
    findings, stats = inspect.inspect_video(film, cut.total, at)
    checks = [{"name": "Technical", "detail": f"{stats['width']}x{stats['height']}, {stats['loudness_lufs']} LUFS, sync within {stats['av_drift_ms']} ms", "ran": True}]

    late = max((w["e"] for w in cut.words), default=0) - cut.total
    if late > 0.05:
        findings.append(inspect.Finding("captions", "error", f"Captions run {late:.2f} s past the end"))
    text = " ".join(s.narration for s in scenes)
    caption_text = " ".join(w["w"] for w in cut.words)
    match = _word_match(text, caption_text) if text.strip() else 1
    if captions_on and match < 0.98:
        findings.append(inspect.Finding("captions", "warn", f"Captions match only {match:.0%} of the script"))
    checks.append({"name": "Captions against script", "detail": f"{match:.0%} of words match", "ran": True})

    if run.tools.has("transcribe") and text.strip():
        with workdir() as tmp:
            wav = tmp / "mix.mp3"
            ff(["-i", str(film), "-vn", "-ac", "1", "-b:a", "96k", str(wav)])
            try:
                _, (heard, _) = run.call("qa", "transcribe", "caption check", lambda c: Cost(0.01, 0, ""), lambda c: c.transcribe(wav, cut.total),
                                         lambda r: (r[1], "scribe_v2"))
                m = _word_match(text, heard)
                checks.append({"name": "Narration as heard", "detail": f"{m:.0%} of words recognised in the final mix", "ran": True})
                if m < 0.85:
                    findings.append(inspect.Finding("intelligibility", "warn", f"Only {m:.0%} of the narration is recognisable in the mix"))
            except ProviderError as e:
                checks.append({"name": "Narration as heard", "detail": str(e), "ran": False})
    else:
        checks.append({"name": "Narration as heard", "detail": "Needs a transcription provider (ElevenLabs)", "ran": False})

    redo, review = [], None
    if run.tools.has("reasoning"):
        review = _film_review(run, film, scenes, cut)
    if review:
        checks.append({"name": "Editorial review", "detail": f"{review.overall_score}/10. {review.summary}", "ran": True})
        for n in review.notes:
            if 1 <= n.scene_number <= len(scenes):
                s = scenes[n.scene_number - 1]
                again = n.severity == "regenerate" and s.visual_kind in REGENERATE
                findings.append(inspect.Finding("picture", "error" if again else "warn", n.problem, cut.shots[n.scene_number - 1].start, s.id))
                if again:
                    redo.append((s.id, n.direction))
    else:
        checks.append({"name": "Editorial review", "detail": "Needs a reasoning provider (Claude)", "ran": False})
    redo = redo[: max(1, len(scenes) // 3)] if round_ == 0 else []
    errors = [f for f in findings if f.severity == "error"]
    with session_scope() as db:
        p = db.get(Project, run.id)
        p.qa = {"passed": not errors, "findings": [f.dict() for f in findings], "checks": checks, "stats": stats, "at": now().isoformat(),
                "score": review.overall_score if review else None}
        if redo:
            p.qa_round += 1
            for sid, direction in redo:
                s = db.get(Scene, sid)
                s.status, s.note = "planned", direction[:500]
    run.say("qa", ("Passed" if not errors else f"{len(errors)} problem(s) found") + f": {checks[0]['detail']}", "info" if not errors else "warn")
    if redo:
        run.say("qa", f"Sending {len(redo)} scene(s) back for new pictures")
    return bool(redo)


def _film_review(run: Run, film: Path, scenes: list[Scene], cut: timeline.Cut) -> FilmReview | None:
    step = max(1, -(-len(scenes) // 24))
    chosen = list(range(0, len(scenes), step))
    with workdir() as tmp:
        frames = [grab(film, cut.shots[i].start + cut.shots[i].seconds * 0.6, tmp / f"{i:03d}.jpg", 540) for i in chosen]
        b = prompts.brief(run.project.prompt or run.project.title, run.settings, run.channel)
        listed = [{"kind": scenes[i].visual_kind, "narration": scenes[i].narration} for i in chosen]
        try:
            rev = run.think("qa", "film review", lambda c: c.structured(system=prompts.REVIEW_SYSTEM, prompt=prompts.film_review(b, listed), schema=FilmReview, images=frames), 0.08).value
        except ProviderError as e:
            run.say("qa", f"Editorial review skipped: {e}", "warn")
            return None
    for n in rev.notes:  # the model numbered the frames it saw
        n.scene_number = chosen[n.scene_number - 1] + 1 if 1 <= n.scene_number <= len(chosen) else 0
    return rev


def credits_text(assets: list[Asset]) -> str:
    rows = []
    for a in assets:
        lic = a.license or {}
        if lic.get("ref"):
            rows.append(f"{lic['source']}: {lic.get('author', 'Unknown')} ({lic.get('license', '')}) {lic.get('url', '')}")
    return "\n".join(dict.fromkeys(rows))


def export(run: Run) -> None:
    with session_scope() as db:
        ex = db.scalar(select(Export).where(Export.project_id == run.id, Export.is_master))
        ex.status = "ready"
        a = db.get(Asset, ex.video_asset_id)
        size = a.size_bytes / 1e6
    run.say("export", f"Ready: {run.settings['aspect']} {run.settings['resolution']}, {size:.0f} MB, with subtitles and poster")
