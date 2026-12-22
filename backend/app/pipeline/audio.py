"""Stage 4: narration, score and sound effects.

Narration comes before pictures on purpose: the spoken length decides every scene's length, so no generated
second of footage is paid for and then cut away.
"""
import hashlib
import re

from ..db import session_scope
from ..models import Project, Scene
from ..providers.base import ProviderError
from ..render import timeline
from ..render.ffmpeg import probe
from .context import Run, workdir


def voice_choice(run: Run) -> tuple[str, str]:
    order = run.tools.order("voice", run.settings.get("voice_provider"))
    if not order:
        raise ProviderError("No narration voice is available. Connect ElevenLabs or install the built-in voice.")
    pid = order[0]
    voices = run.tools.client(pid).voices()
    wanted = run.settings.get("voice_id")
    if wanted not in {v.id for v in voices}:
        wanted = voices[0].id
    return pid, wanted


def spoken_text(text: str) -> str:
    """Small normalisations that every voice reads better."""
    text = re.sub(r"\s*[—–]\s*", " — ", text)
    return re.sub(r"\s+", " ", text).strip()


def narrate(run: Run) -> None:
    scenes = run.scenes()
    pid, voice = voice_choice(run)
    speed = run.settings["voice_speed"]
    made = 0
    for i, s in enumerate(scenes):
        text = spoken_text(s.narration)
        key = hashlib.sha256(f"{pid}|{voice}|{speed}|{text}".encode()).hexdigest()
        if s.voice_key == key and (s.voice_asset_id or not text):
            continue
        if not text:
            with session_scope() as db:
                row = db.get(Scene, s.id)
                row.voice_asset_id, row.voice_key, row.words, row.voice_seconds = None, key, [], 2.2
            continue
        before = " ".join(x.narration for x in scenes[max(0, i - 2): i])
        after = scenes[i + 1].narration if i + 1 < len(scenes) else ""
        with workdir() as tmp:
            # One narrator per film: never fall back to a different voice halfway through.
            _, r = run.call("audio", "voice", "narration", lambda c, t=text: c.estimate_voice(len(t)),
                            lambda c, t=text, b=before, a=after, d=tmp: c.speak(text=t, voice=voice, speed=speed, before=b, after=a, workdir=d),
                            lambda r: (r.cost, r.model), only=[pid])
            seconds = probe(r.path).seconds
            with session_scope() as db:
                row = db.get(Scene, s.id)
                if row is None:
                    return
                a = run.save(db, r, "voice", pid, scene_id=s.id, prompt=text, seconds=seconds)
                row.voice_asset_id, row.voice_key, row.words, row.voice_seconds = a.id, key, r.words, seconds
        made += 1
    if made:
        run.say("audio", f"Narrated {made} scene{'s' if made != 1 else ''}")


def score(run: Run, force: bool = False) -> None:
    with session_scope() as db:
        p = db.get(Project, run.id)
        style, edit, have = p.style or {}, p.edit or {}, p.music_asset_id
    if not edit.get("music", True) or (have and not force):
        return
    total = timeline.build(run.scenes()).total
    mood = style.get("music_mood", "cinematic")
    seed = int(run.id[:6], 16) + (1 if force else 0)
    with workdir() as tmp:
        pid, r = run.call("audio", "music", "music", lambda c: c.estimate_music(total),
                          lambda c: c.music(prompt=style.get("music_prompt") or f"{mood} score", mood=mood, seconds=total, seed=seed, workdir=tmp),
                          lambda r: (r.cost, r.model), prefer=run.settings.get("music_provider"))
        with session_scope() as db:
            a = run.save(db, r, "music", pid, prompt=style.get("music_prompt"), seconds=probe(r.path).seconds)
            db.get(Project, run.id).music_asset_id = a.id
    run.say("audio", f"Scored {total:.0f} s in a {mood} mood")


def effects(run: Run) -> None:
    n = 0
    for s in run.scenes():
        if not s.sfx or s.sfx_asset_id:
            continue
        with workdir() as tmp:
            try:
                pid, r = run.call("audio", "sfx", "sound effect", lambda c: c.estimate_sfx(1.6),
                                  lambda c, t=s.sfx, d=tmp: c.sfx(prompt=t, seconds=1.6, workdir=d), lambda r: (r.cost, r.model))
            except ProviderError as e:  # a missing whoosh should not stop a film
                run.say("audio", f"Scene {s.idx + 1} goes without its sound effect: {e}", "warn")
                continue
            with session_scope() as db:
                if row := db.get(Scene, s.id):
                    row.sfx_asset_id = run.save(db, r, "sfx", pid, scene_id=s.id, prompt=s.sfx, seconds=probe(r.path).seconds).id
                    n += 1
    if n:
        run.say("audio", f"Added {n} sound effect{'s' if n != 1 else ''}")


def audio(run: Run) -> None:
    narrate(run)
    score(run)
    effects(run)
