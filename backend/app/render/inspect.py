"""Objective checks on generated clips and finished videos."""
import json
import re
import subprocess
from dataclasses import asdict, dataclass
from pathlib import Path

from .ffmpeg import SAFE_IN, RenderError, probe, run
from .timeline import FPS


@dataclass
class Finding:
    code: str
    severity: str  # error | warn
    message: str
    at: float | None = None
    scene_id: str | None = None

    def dict(self):
        return asdict(self)


def check_clip(path: Path, wanted: float) -> str | None:
    """Reason to reject a generated clip, or None. Cheap enough to run on every take."""
    try:
        info = probe(path)
    except RenderError:
        return "The file could not be decoded"
    if not info.width or min(info.width, info.height) < 340:
        return "The picture is missing or too small"
    if info.seconds < min(2.0, wanted * 0.5):
        return f"The clip is only {info.seconds:.1f} s long"
    log = run([*SAFE_IN, "-i", str(path), "-vf", "blackdetect=d=0.4:pix_th=0.08,freezedetect=n=-55dB:d=1.2", "-an", "-f", "null", "-"])
    black = sum(float(x) for x in re.findall(r"black_duration:([\d.]+)", log))
    if black > info.seconds * 0.25:
        return "Mostly black frames"
    frozen = sum(float(x) for x in re.findall(r"freeze_duration: ([\d.]+)", log))
    if "freeze_start" in log and "freeze_end" not in log or frozen > info.seconds * 0.5:
        return "The clip barely moves"
    return None


def check_image(path: Path) -> str | None:
    from PIL import Image, ImageStat

    try:
        with Image.open(path) as im:
            im.load()
            if min(im.size) < 500:
                return "The image is too small"
            if max(ImageStat.Stat(im.convert("L").resize((64, 64))).stddev) < 6:
                return "The image is blank"
    except (OSError, Image.DecompressionBombError):
        return "The file could not be decoded"
    return None


def inspect_video(path: Path, expected: float, scene_at) -> tuple[list[Finding], dict]:
    """Technical QA of the finished film. `scene_at(t)` maps a time to a scene id."""
    out: list[Finding] = []
    info = probe(path)
    streams = json.loads(subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "stream=codec_type,duration", "-of", "json", str(path)], capture_output=True, text=True).stdout)["streams"]
    length = {s["codec_type"]: float(s.get("duration", 0)) for s in streams}
    if abs(info.seconds - expected) > 0.25:
        out.append(Finding("duration", "error", f"The file is {info.seconds:.2f} s, the edit is {expected:.2f} s"))
    drift = abs(length.get("video", 0) - length.get("audio", 0))
    if drift > 0.12:
        out.append(Finding("sync", "error", f"Picture and sound differ in length by {drift * 1000:.0f} ms"))
    log = run(["-i", str(path), "-filter_complex",
               "[0:v]scale=480:-2,blackdetect=d=0.2:pix_th=0.06:pic_th=0.985,freezedetect=n=-60dB:d=1.5[v];"
               "[0:a]silencedetect=n=-48dB:d=1.2,ebur128=peak=true[a]",
               "-map", "[v]", "-map", "[a]", "-f", "null", "-"])
    for a, b in re.findall(r"black_start:([\d.]+) black_end:([\d.]+)", log):
        if float(b) < info.seconds - 0.1 and float(a) > 0.05:
            out.append(Finding("black", "error", f"Black frames from {float(a):.1f} to {float(b):.1f} s", float(a), scene_at(float(a))))
    for a in re.findall(r"freeze_start: ([\d.]+)", log):
        if float(a) < info.seconds - 2:
            out.append(Finding("freeze", "warn", f"The picture stops moving at {float(a):.1f} s", float(a), scene_at(float(a))))
    for a in re.findall(r"silence_start: ([\d.]+)", log):
        if float(a) < info.seconds - 1.6:
            out.append(Finding("silence", "error", f"The sound drops out at {float(a):.1f} s", float(a), scene_at(float(a))))
    summary = log[log.rfind("Summary:"):]
    lufs = re.search(r"I:\s+(-?[\d.]+) LUFS", summary)
    peak = re.search(r"Peak:\s+(-?[\d.]+) dBFS", summary)
    loud, tp = float(lufs[1]) if lufs else None, float(peak[1]) if peak else None
    if loud is not None and not -16.5 <= loud <= -12.5:
        out.append(Finding("loudness", "warn", f"Loudness is {loud:.1f} LUFS, the target is -14"))
    if tp is not None and tp > -0.3:
        out.append(Finding("peak", "warn", f"True peak is {tp:.1f} dBTP and may clip"))
    return out, {"seconds": round(info.seconds, 2), "width": info.width, "height": info.height, "fps": round(info.fps or FPS, 2),
                 "loudness_lufs": loud, "true_peak_dbtp": tp, "av_drift_ms": round(drift * 1000)}
