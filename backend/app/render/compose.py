"""Turns prepared shots, narration, music and effects into a finished file."""
import hashlib
import json
import multiprocessing
import os
import shutil
from collections.abc import Callable
from concurrent.futures import ProcessPoolExecutor, as_completed
from dataclasses import dataclass
from pathlib import Path

import numpy as np
import soundfile as sf
from scipy.signal import resample_poly

from . import captions, motion
from .ffmpeg import SAFE_IN, X264, probe, run
from .theme import FONTS, Theme
from .timeline import FPS, TRANSITIONS, Cut

SR = 48000
LOUDNESS, TRUE_PEAK = -14.0, -1.0  # what YouTube, TikTok and Instagram normalise to

GRADES = {
    "none": "",
    "cinematic": "curves=r='0/0.0 0.25/0.22 0.5/0.51 0.75/0.79 1/1':b='0/0.03 0.25/0.26 0.5/0.49 0.75/0.72 1/0.95',eq=contrast=1.05:saturation=1.05",
    "vintage": "curves=r='0/0.05 0.5/0.55 1/0.98':g='0/0.03 0.5/0.5 1/0.95':b='0/0.06 0.5/0.44 1/0.84',eq=saturation=0.78",
    "vivid": "eq=contrast=1.06:saturation=1.22",
    "mono": "hue=s=0,eq=contrast=1.12",
}


@dataclass
class ShotSource:
    """What fills one shot. kind: motion | image | video"""

    kind: str
    path: Path | None = None
    spec: dict | None = None
    move: str = "push_in"
    clip_in: float = 0.0
    overlay: str | None = None
    seed: int = 0


def shot_key(src: ShotSource, theme: Theme, w: int, h: int, seconds: float, words: list[dict], grade: str) -> str:
    """Identical inputs give the same key, so an edit only re-renders the shots it touched."""
    stat = src.path.stat() if src.path else None
    raw = json.dumps([7, src.kind, str(src.path), stat and (stat.st_size, stat.st_mtime_ns), src.spec, src.move, round(src.clip_in, 3), src.overlay,
                      src.seed, theme.name, w, h, round(seconds, 3), words if src.kind == "motion" else None, grade], sort_keys=True)
    return hashlib.sha256(raw.encode()).hexdigest()[:32]


def render_shot(src: ShotSource, theme: Theme, w: int, h: int, seconds: float, words: list[dict], out: Path, grade: str) -> Path:
    tmp = out.with_suffix(".base.mp4")
    if src.kind == "motion":
        motion.render_motion(src.spec or {}, theme, w, h, FPS, seconds, tmp, words, src.seed)
    elif src.kind == "image":
        motion.render_still(src.path, src.move, w, h, FPS, seconds, tmp, src.seed)
    else:
        tmp = src.path
    footage = src.kind != "motion"
    if not footage and not src.overlay:
        return tmp.replace(out)
    chain = [f"fps={FPS}", f"scale={w}:{h}:force_original_aspect_ratio=increase:flags=lanczos", f"crop={w}:{h}", "setsar=1", "format=yuv420p"]
    pre = []
    if src.kind == "video":
        info = probe(src.path)
        clip_in = min(src.clip_in, max(0.0, info.seconds - 0.5))
        room = info.seconds - clip_in
        pre = ["-ss", f"{clip_in:.3f}"]
        if room < seconds:
            # Slow the clip slightly if that covers the gap; otherwise also hold its last frame.
            slow = min(1.3, (seconds + 0.05) / max(0.1, room))
            chain.insert(0, f"setpts={slow:.4f}*PTS")
        chain.append(f"tpad=stop_mode=clone:stop_duration={max(0.0, seconds):.3f}")
    if footage and GRADES.get(grade):
        chain.append(GRADES[grade])
    args = [*pre, *SAFE_IN, "-i", str(tmp)]
    graph = f"[0:v]{','.join(chain)}[v]"
    last = "[v]"
    if src.overlay:
        label = out.with_suffix(".label.mov")
        motion.render_overlay(src.overlay, theme, w, h, FPS, seconds, label)
        args += ["-i", str(label)]
        graph += ";[v][1:v]overlay=eof_action=pass:format=auto,format=yuv420p[o]"
        last = "[o]"
    part = out.with_suffix(".part.mp4")
    run([*args, "-filter_complex", graph, "-map", last, "-an", "-t", f"{seconds:.3f}", *X264, "-preset", "veryfast", "-crf", "15", "-r", str(FPS), str(part)])
    for f in (out.with_suffix(".base.mp4"), out.with_suffix(".label.mov")):
        f.unlink(missing_ok=True)
    return part.replace(out)


def _load(path: Path) -> np.ndarray:
    """Any audio file as 48 kHz stereo floats."""
    if path.suffix == ".wav":
        x, sr = sf.read(path, dtype="float32", always_2d=True)
    else:
        wav = path.with_suffix(".decoded.wav")
        run([*SAFE_IN, "-i", str(path), "-ar", str(SR), "-ac", "2", str(wav)])
        x, sr = sf.read(wav, dtype="float32", always_2d=True)
        wav.unlink()
    if sr != SR:
        x = resample_poly(x, SR, sr, axis=0).astype(np.float32)
    return np.repeat(x, 2, axis=1) if x.shape[1] == 1 else x[:, :2]


def _fade(x: np.ndarray, a: float, b: float) -> np.ndarray:
    n, m = min(len(x), int(a * SR)), min(len(x), int(b * SR))
    x = x.copy()
    if n:
        x[:n] *= np.linspace(0, 1, n, dtype=np.float32)[:, None]
    if m:
        x[-m:] *= np.linspace(1, 0, m, dtype=np.float32)[:, None]
    return x


def _db(v: float) -> float:
    return 10 ** (v / 20)


def _rms(x: np.ndarray) -> float:
    mono = np.abs(x).max(axis=1)
    live = mono[mono > 0.01]
    return float(np.sqrt((live**2).mean())) if len(live) else 0.0


@dataclass
class SoundCue:
    path: Path
    at: float
    gain_db: float = -9.0


def mix_audio(voices: list[tuple[Path, float]], cues: list[SoundCue], music: Path | None, total: float, workdir: Path,
              music_db: float = -17.0, sfx_db: float = 0.0) -> Path:
    """Voice first. Music sits `music_db` under it and dips further while someone speaks; the sum is loudness-normalised."""
    n = int(total * SR) + 1
    voice = np.zeros((n, 2), np.float32)
    ref = 0.12  # target voice RMS before mastering
    for path, at in voices:
        x = _load(path)
        x = _fade(x * (ref / (_rms(x) or ref)), 0.008, 0.03)
        i = int(at * SR)
        x = x[: n - i]
        voice[i: i + len(x)] += x
    fx = np.zeros((n, 2), np.float32)
    for c in cues:
        x = _load(c.path)
        x = _fade(x / (np.abs(x).max() + 1e-6) * 0.8 * _db(c.gain_db + sfx_db), 0.004, 0.08)
        i = int(max(0, c.at) * SR)
        x = x[: max(0, n - i)]
        fx[i: i + len(x)] += x
    bed = np.zeros((n, 2), np.float32)
    if music:
        x = _load(music)
        x *= ref / (_rms(x) or ref) * _db(music_db)
        if len(x) < n:  # loop with an equal-power crossfade, so no seam is heard
            f = min(int(2.0 * SR), len(x) // 3)
            ramp = np.linspace(0, np.pi / 2, f, dtype=np.float32)[:, None]
            while len(x) < n:
                y = x[: len(x)].copy()
                x = np.concatenate([x[:-f], x[-f:] * np.cos(ramp) + y[:f] * np.sin(ramp), y[f:]])
        bed = _fade(x[:n], 0.25, min(2.2, total * 0.15))
    files = []
    for name, x in (("voice", voice), ("fx", fx), ("bed", bed)):
        p = workdir / f"{name}.wav"
        sf.write(p, x, SR, subtype="FLOAT")
        files.append(p)
    graph = (
        "[0:a]highpass=f=75,equalizer=f=3200:t=q:w=1.2:g=1.8,acompressor=threshold=-21dB:ratio=2.6:attack=8:release=140:makeup=1.6,asplit=2[v][key];"
        "[2:a][key]sidechaincompress=threshold=0.02:ratio=3.2:attack=25:release=420[duck];"
        "[v][1:a][duck]amix=inputs=3:normalize=0:duration=first[mix]")
    inputs = [a for f in files for a in ("-i", str(f))]
    pre = workdir / "premix.wav"
    run([*inputs, "-filter_complex", graph, "-map", "[mix]", "-ar", str(SR), "-c:a", "pcm_f32le", str(pre)])
    # Two-pass loudness: measure, then apply a constant gain so dynamics survive.
    target = f"loudnorm=I={LOUDNESS}:TP={TRUE_PEAK}:LRA=11"
    log = run(["-i", str(pre), "-af", f"{target}:print_format=json", "-f", "null", "-"])
    m = json.loads(log[log.rindex("{"): log.rindex("}") + 1])
    out = workdir / "mix.wav"
    if m["input_i"] == "-inf":
        return pre.replace(out)
    gain = LOUDNESS - float(m["input_i"])
    run(["-i", str(pre), "-af", f"volume={gain:.2f}dB,alimiter=limit={_db(TRUE_PEAK - 0.4):.4f}:attack=4:release=60:level=disabled",
         "-ar", str(SR), str(out)])
    return out


@dataclass
class Look:
    theme: Theme
    caption_style: str = "bold"
    captions: bool = True
    grain: float = 4.0
    grade: str = "cinematic"


def assemble(cut: Cut, sources: list[ShotSource], audio: Path, look: Look, w: int, h: int, workdir: Path, cache: Path, out: Path,
             progress: Callable[[float], None] = lambda p: None, workers: int | None = None) -> Path:
    cache.mkdir(parents=True, exist_ok=True)
    files, todo = [], {}
    for shot, src in zip(cut.shots, sources, strict=True):
        local = [{"w": x["w"], "s": x["s"] - shot.start, "e": x["e"] - shot.start} for x in shot.words]
        path = cache / f"{shot_key(src, look.theme, w, h, shot.clip, local, look.grade)}.mp4"
        files.append(path)
        if not path.exists():
            todo[path] = (src, look.theme, w, h, shot.clip, local, workdir / path.name, look.grade)
    done = len(files) - len(todo)
    if todo:
        # Drawing frames holds Python's interpreter lock, so shots are drawn in separate processes. "spawn" because
        # the worker already runs threads, which a forked child would inherit in an undefined state.
        with ProcessPoolExecutor(min(workers or max(1, (os.cpu_count() or 2) - 1), len(todo)), mp_context=multiprocessing.get_context("spawn")) as pool:
            jobs = {pool.submit(render_shot, *args): path for path, args in todo.items()}
            try:
                for f in as_completed(jobs):
                    made, kept = f.result(), jobs[f]
                    part = kept.with_name(f"{made.parent.name}-{kept.name}.part")
                    shutil.move(made, part)  # the cache is often on another disk than the working folder
                    part.replace(kept)
                    done += 1
                    progress(0.6 * done / len(files))
            except BaseException:
                pool.shutdown(cancel_futures=True)
                raise

    # Join. Cuts concatenate; everything else overlaps the outgoing tail with the incoming shot.
    graph, cur = [], "s0"
    for i, s in enumerate(cut.shots):
        graph.append(f"[{i}:v]trim=duration={s.clip:.4f},setpts=PTS-STARTPTS,settb=1/{FPS},fps={FPS},format=yuv420p[s{i}]")
    for i, s in enumerate(cut.shots[:-1]):
        name = TRANSITIONS[s.transition][0]
        over, nxt = s.clip - s.seconds, f"x{i + 1}"
        if not name or over <= 0:
            graph.append(f"[{cur}][s{i + 1}]concat=n=2:v=1,settb=1/{FPS},fps={FPS}[{nxt}]")
        else:
            graph.append(f"[{cur}][s{i + 1}]xfade=transition={name}:duration={over:.4f}:offset={cut.shots[i + 1].start:.4f}[{nxt}]")
        cur = nxt
    post = []
    if look.captions and cut.words:
        sub = workdir / "captions.ass"
        sub.write_text(captions.ass(cut.words, cut.total, w, h, look.theme.accent, look.caption_style, look.theme.caption_font))
        post.append(f"ass=filename={_esc(sub)}:fontsdir={_esc(FONTS)}")
    if look.grain:
        post.append(f"noise=c0s={look.grain:.0f}:c0f=t+u")
    post.append(f"fade=t=out:st={cut.total - 0.45:.3f}:d=0.45")
    graph.append(f"[{cur}]{','.join(post)},format=yuv420p[v]")
    inputs = [a for f in files for a in ("-i", str(f))]
    part = workdir / "final.mp4"
    run([*inputs, "-i", str(audio), "-filter_complex", ";".join(graph), "-map", "[v]", "-map", f"{len(files)}:a",
         "-t", f"{cut.total:.3f}", *X264, "-preset", "medium", "-crf", "18", "-maxrate", "24M" if min(w, h) <= 1080 else "60M", "-bufsize", "48M",
         "-g", str(FPS * 2), "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", str(part)],
        seconds=cut.total, progress=lambda p: progress(0.6 + 0.4 * p))
    return part.replace(out)


def _esc(p: Path) -> str:
    return str(p).replace("\\", "/").replace(":", "\\:").replace("'", "\\'").replace(",", "\\,").replace("[", "\\[").replace("]", "\\]")
