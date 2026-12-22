"""Stage 5: pictures. Each scene runs as its own job, so scenes generate in parallel and fail alone."""
import re
from pathlib import Path

from PIL import Image
from sqlalchemy import select

from ..db import session_scope
from ..models import Asset, Project, Scene
from ..providers.base import Cost, ProviderError, VideoRequest, VideoTask
from ..queue import Defer
from ..render import inspect, timeline
from ..render.ffmpeg import grab, probe
from ..services import credits
from . import prompts, shooting_script
from .context import Run, asset_path, note_health, workdir
from .schemas import TakeReview

TAKES = {"draft": 1, "standard": 2, "cinema": 3}
PASS_SCORE = 6


def shot_seconds(run: Run, scene_id: str) -> float:
    return next(s.clip for s in timeline.build(run.scenes()).shots if s.scene_id == scene_id)


def _info(scene: Scene) -> dict:
    ids = re.findall(r"\[([a-z0-9_]+)\]", scene.visual_prompt)
    return {"visual_prompt": re.sub(r"\s*\[[a-z0-9_]+\]", "", scene.visual_prompt), "cast_ids": ids, "camera": scene.camera}


def cast_references(run: Run) -> None:
    """Draw each recurring subject once, so every shot can be generated against the same reference."""
    with session_scope() as db:
        style = dict(db.get(Project, run.id).style or {})
    if not style.get("cast") or not run.tools.has("image"):
        return
    used = " ".join(s.visual_prompt for s in run.scenes() if s.visual_kind in ("video", "image"))
    refs = dict(style.get("references", {}))
    for c in style["cast"]:
        if c["id"] in refs or f"[{c['id']}]" not in used:
            continue
        with workdir() as tmp:
            try:
                pid, r = run.call("visuals", "image", "reference", lambda cl: cl.estimate_image(), lambda cl, c=c, d=tmp: cl.image(
                    prompt=f"Reference sheet of one subject on a plain neutral background: {c['description']}. {style['look']} No text.",
                    aspect="1:1", references=[], workdir=d), lambda r: (r.cost, r.model), prefer=run.settings.get("image_provider"))
            except ProviderError as e:
                run.say("visuals", f"No reference for {c['id']}: {e}", "warn")
                continue
            with session_scope() as db:
                refs[c["id"]] = run.save(db, r, "image", pid, prompt=c["description"]).id
                db.get(Project, run.id).style = {**style, "references": refs}
    if refs:
        run.say("visuals", f"{len(refs)} reference picture(s) ready for consistency")


def _review(run: Run, frames: list[Path], prompt: str) -> TakeReview | None:
    """Visual judgement by the reasoning model. None when no such provider is connected."""
    if not run.tools.has("reasoning"):
        return None
    try:
        return run.think("visuals", "shot review", lambda c: c.structured(
            system=prompts.REVIEW_SYSTEM, prompt=prompts.take_review(prompt, len(frames)), schema=TakeReview, images=frames, effort="low"), 0.03).value
    except ProviderError as e:
        run.say("visuals", f"Shot review skipped: {e}", "warn")
        return None


def _verdict(rev: TakeReview | None) -> str | None:
    if rev is None or (rev.score >= PASS_SCORE and rev.matches_brief and not rev.severe_defects):
        return None
    return "; ".join(rev.severe_defects) or f"Scored {rev.score}/10 against the brief"


def _finish(run: Run, scene_id: str, asset_id: str | None, review: dict | None, **extra) -> None:
    with session_scope() as db:
        if s := db.get(Scene, scene_id):
            s.visual_asset_id, s.review, s.status, s.error = asset_id, review, "ready", None
            for k, v in extra.items():
                setattr(s, k, v)


def make_image(run: Run, scene: Scene, tmp: Path, for_video: bool = False) -> tuple[Asset, Path] | None:
    """Generate stills until one passes review. Returns None if every take was refused."""
    with session_scope() as db:
        style = db.get(Project, run.id).style or {}
        info = _info(scene)
        refs = [asset_path(db, style["references"][c]) for c in info["cast_ids"] if c in style.get("references", {})]
    hint, best = scene.note, None
    for take in range(TAKES[run.settings["quality"]]):
        prompt = prompts.picture(info, style, hint, False)
        d = tmp / f"take{take}"
        d.mkdir(exist_ok=True)
        try:
            pid, r = run.call("visuals", "image", "image", lambda c: c.estimate_image(),
                              lambda c, p=prompt, d=d: c.image(prompt=p, aspect=run.settings["aspect"], references=refs, workdir=d),
                              lambda r: (r.cost, r.model), prefer=run.settings.get("image_provider"))
        except ProviderError as e:
            if e.retryable and best is None:
                raise
            break
        reason, rev = inspect.check_image(r.path), None
        if not reason:
            rev = _review(run, [_jpeg(r.path, d / "review.jpg")], prompt)
            reason = _verdict(rev)
        with session_scope() as db:
            size = _size(r.path) if inspect.check_image(r.path) is None else (None, None)
            a = run.save(db, r, "image", pid, scene_id=scene.id, prompt=prompt, size=size, rejected=reason)
        if not reason:
            return a, r.path
        run.say("visuals", f"Scene {scene.idx + 1}: rejected a still ({reason})", "warn")
        if rev:
            hint = " ".join(filter(None, (scene.note, rev.suggestion)))
            if not rev.severe_defects and rev.matches_brief and (best is None or rev.score > best[2]):
                best = (a, r.path, rev.score)
    return best[:2] if best else None


def _size(p: Path) -> tuple[int, int]:
    with Image.open(p) as im:
        return im.size


def _jpeg(src: Path, dst: Path) -> Path:
    with Image.open(src) as im:
        im = im.convert("RGB")
        im.thumbnail((1024, 1024))
        im.save(dst, quality=85)
    return dst


def _to_motion(run: Run, scene: Scene, why: str) -> None:
    run.say("visuals", f"Scene {scene.idx + 1}: {why} Using a motion-graphics scene instead.", "warn")
    text = scene.narration or scene.visual_prompt
    _finish(run, scene.id, None, None, visual_kind="motion", motion=scene.motion or shooting_script.auto_motion(text, scene.idx == 0))


def stock(run: Run, scene: Scene, tmp: Path) -> bool:
    seconds = shot_seconds(run, scene.id)
    with session_scope() as db:
        used = {(x or {}).get("ref") for x in db.scalars(select(Asset.license).where(Asset.project_id == run.id, Asset.license.isnot(None)))} - {None}
    query = _info(scene)["visual_prompt"]
    for kind, cap in (("video", "stock_video"), ("image", "stock_image")):
        for pid in run.tools.order(cap):
            try:
                _, r = run.call("visuals", cap, "stock search", lambda c: Cost(0, 1, "items"), lambda c, k=kind: c.find(
                    query=query, kind=k, aspect=run.settings["aspect"], seconds=seconds, workdir=tmp, skip=used),
                    lambda r: (Cost(0, 1, "items"), r.model if r else ""), only=[pid])
            except ProviderError:
                continue
            if not r:
                continue
            reason = inspect.check_image(r.path) if kind == "image" else inspect.check_clip(r.path, seconds)
            if reason:
                continue
            info = probe(r.path)
            with session_scope() as db:
                a = run.save(db, r, kind, pid, scene_id=scene.id, prompt=query, size=(info.width, info.height), seconds=info.seconds if kind == "video" else None)
            _finish(run, scene.id, a.id, None)
            return True
    return False


def scene_visual(run: Run, payload: dict) -> None:
    scene_id = payload["scene_id"]
    with session_scope() as db:
        scene = db.get(Scene, scene_id)
        if scene is None or scene.project_id != run.id:
            return
        scene.status = "working"
    if scene.visual_kind in ("motion", "upload"):
        if scene.visual_kind == "upload" and not scene.visual_asset_id:
            return _to_motion(run, scene, "no file was uploaded.")
        return _finish(run, scene.id, scene.visual_asset_id if scene.visual_kind == "upload" else None, None,
                       motion=scene.motion or (shooting_script.auto_motion(scene.narration, scene.idx == 0) if scene.visual_kind == "motion" else None))
    with workdir() as tmp:
        if scene.visual_kind == "stock":
            if stock(run, scene, tmp):
                return None
            if not run.tools.has("image"):
                return _to_motion(run, scene, f"no usable stock found for “{_info(scene)['visual_prompt'][:60]}”.")
            run.say("visuals", f"Scene {scene.idx + 1}: no usable stock found, generating a picture", "warn")
        if payload.get("frame"):  # the still is approved already; continue with the clip
            return _video(run, scene, payload, tmp)
        if not run.tools.has("image"):
            return _to_motion(run, scene, "no image provider is connected.")
        made = make_image(run, scene, tmp)
        if not made:
            return _to_motion(run, scene, "no acceptable picture could be generated.")
        asset, _ = made
        if scene.visual_kind != "video" or not run.tools.has("video"):
            return _finish(run, scene.id, asset.id, None)
        return _video(run, scene, {**payload, "frame": asset.id, "take": 0}, tmp)


def _video(run: Run, scene: Scene, payload: dict, tmp: Path) -> None:
    """Submit, then poll by deferring the job. The submitted task lives in the job payload, so a restart resumes it."""
    q = run.settings["quality"]
    tried = payload.get("tried", [])
    ids = [p for p in run.tools.order("video", run.settings.get("video_provider")) if p not in tried]
    with session_scope() as db:
        style = db.get(Project, run.id).style or {}
        frame = asset_path(db, payload["frame"])
    need = shot_seconds(run, scene.id)
    if not payload.get("task"):
        if not ids:
            run.say("visuals", f"Scene {scene.idx + 1}: keeping the still with a camera move", "warn")
            return _finish(run, scene.id, payload["frame"], None)
        pid = ids[0]
        client = run.tools.client(pid)
        res = "1080p" if q == "cinema" else "720p"
        prompt = prompts.picture(_info(scene), style, payload.get("hint") or scene.note, True)
        seconds = max(client.min_seconds, min(client.max_seconds, need + 0.3))
        req = VideoRequest(prompt, float(-(-seconds // 1)), run.settings["aspect"], res, frame)
        req.seconds = min(req.seconds, client.max_seconds)
        cost = client.estimate(req.seconds, res)
        try:
            with session_scope() as db:
                credits.reserve(db, run.id, cost.usd, run.tools.uses_own_key(pid))
            try:
                task = client.submit(req, tmp)
            except BaseException:
                with session_scope() as db:
                    credits.unreserve(db, run.id, cost.usd)
                raise
        except ProviderError as e:
            return _next(run, scene, payload, pid, e)
        payload = {**payload, "provider": pid, "reserved": cost.usd, "polls": 0,
                   "req": {"prompt": prompt, "seconds": req.seconds, "resolution": res}, "task": {"id": task.id, "state": task.state, "data": task.data}}
        if task.state != "done":
            raise Defer(8, payload)
    pid = payload["provider"]
    client = run.tools.client(pid)
    task = VideoTask(**payload["task"])
    req = VideoRequest(payload["req"]["prompt"], payload["req"]["seconds"], run.settings["aspect"], payload["req"]["resolution"], frame)
    try:
        if task.state != "done":
            task = client.poll(task)
            if task.state != "done":
                if payload["polls"] > 150:
                    raise ProviderError("the clip took more than 20 minutes")
                raise Defer(8, {**payload, "polls": payload["polls"] + 1})
        r = client.fetch(task, req, tmp)
    except ProviderError as e:
        if e.retryable and payload.get("hiccups", 0) < 4:
            raise Defer(15, {**payload, "hiccups": payload.get("hiccups", 0) + 1}) from e
        _release(run, payload)
        return _next(run, scene, payload, pid, e)
    _release(run, payload)
    run.book(pid, r.model, "video", r.cost, key=f"video:{pid}:{task.id}")
    note_health(run.ws, pid, None)
    reason, rev = inspect.check_clip(r.path, need), None
    if not reason:
        length = probe(r.path).seconds
        frames = [grab(r.path, length * x, tmp / f"f{i}.jpg") for i, x in enumerate((0.08, 0.5, 0.9))]
        rev = _review(run, frames, req.prompt)
        reason = _verdict(rev)
    info = probe(r.path) if reason != "The file could not be decoded" else None
    with session_scope() as db:
        a = run.save(db, r, "video", pid, scene_id=scene.id, prompt=req.prompt, size=(info.width, info.height) if info else (None, None),
                     seconds=info.seconds if info else None, rejected=reason)
    if not reason:
        return _finish(run, scene.id, a.id, rev and rev.model_dump())
    run.say("visuals", f"Scene {scene.idx + 1}: rejected take {payload['take'] + 1} ({reason})", "warn")
    base = {k: payload[k] for k in ("scene_id", "frame")}
    if payload["take"] + 1 < TAKES[q]:
        return _video(run, scene, {**base, "tried": tried, "take": payload["take"] + 1, "hint": rev.suggestion if rev else None}, tmp)
    run.say("visuals", f"Scene {scene.idx + 1}: no take passed, using the approved still with a camera move", "warn")
    return _finish(run, scene.id, payload["frame"], None)


def _release(run: Run, payload: dict) -> None:
    with session_scope() as db:
        credits.unreserve(db, run.id, payload.get("reserved", 0))


def _next(run: Run, scene: Scene, payload: dict, pid: str, e: ProviderError) -> None:
    note_health(run.ws, pid, str(e))
    run.say("visuals", f"Scene {scene.idx + 1}: {pid} could not make the clip ({e})", "warn")
    raise Defer(1, {"scene_id": scene.id, "frame": payload["frame"], "take": payload.get("take", 0), "tried": [*payload.get("tried", []), pid]})
