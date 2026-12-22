"""Thin, safe wrappers around ffmpeg and ffprobe. Arguments are always lists; no shell is involved."""
import json
import re
import subprocess
from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path


class RenderError(Exception):
    pass


# Uploaded and downloaded media may be hostile: only local files may be opened, so playlists cannot fetch URLs.
SAFE_IN = ["-protocol_whitelist", "file,pipe"]
X264 = ["-c:v", "libx264", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709"]


@dataclass
class MediaInfo:
    seconds: float
    width: int | None
    height: int | None
    fps: float | None
    has_audio: bool
    format: str


def probe(path: Path) -> MediaInfo:
    r = subprocess.run(["ffprobe", "-v", "error", *SAFE_IN, "-show_format", "-show_streams", "-of", "json", str(path)],
                       capture_output=True, text=True, timeout=60)
    if r.returncode:
        raise RenderError(f"Unreadable media file: {r.stderr.strip()[-200:]}")
    d = json.loads(r.stdout)
    v = next((s for s in d["streams"] if s["codec_type"] == "video"), None)
    fps = None
    w = h = None
    if v:
        n, _, m = v.get("avg_frame_rate", "0/1").partition("/")
        fps = float(n) / float(m) if float(m or 0) else None
        w, h = v["width"], v["height"]
        turn = next((abs(int(x.get("rotation", 0))) for x in v.get("side_data_list", []) if "rotation" in x), 0)
        if turn in (90, 270):
            w, h = h, w
    seconds = d["format"].get("duration") or (v or {}).get("duration") or 0
    return MediaInfo(float(seconds), w, h, fps, any(s["codec_type"] == "audio" for s in d["streams"]), d["format"].get("format_name", ""))


def run(args: list[str], *, seconds: float | None = None, progress: Callable[[float], None] | None = None, timeout: float = 3600) -> str:
    """Run ffmpeg and return stderr (which carries analysis filter output)."""
    cmd = ["ffmpeg", "-hide_banner", "-nostdin", "-y", *args]
    if progress and seconds:
        import tempfile

        with tempfile.TemporaryFile("w+") as err:
            p = subprocess.Popen([*cmd[:4], "-progress", "pipe:1", *cmd[4:]], stdout=subprocess.PIPE, stderr=err, text=True)
            last = 0.0
            for line in p.stdout:
                m = re.match(r"out_time_us=(\d+)", line)
                if m and (x := min(1.0, int(m[1]) / 1e6 / seconds)) - last >= 0.02:
                    last = x
                    progress(x)
            code = p.wait()
            err.seek(0)
            text = err.read()
    else:
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
        code, text = r.returncode, r.stderr
    if code:
        raise RenderError(f"ffmpeg failed: {text.strip()[-600:]}")
    return text


class FrameWriter:
    """Pipe raw RGBA frames into an H.264 file (or a transparent QuickTime file with alpha=True)."""

    def __init__(self, path: Path, w: int, h: int, fps: int, alpha: bool = False):
        codec = ["-c:v", "qtrle"] if alpha else [*X264, "-preset", "veryfast", "-crf", "14"]
        vf = [] if alpha else ["-vf", "scale=out_color_matrix=bt709"]
        self.err = open(path.with_suffix(".log"), "w+")  # noqa: SIM115
        self.p = subprocess.Popen(
            ["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{w}x{h}",
             "-r", str(fps), "-i", "pipe:0", *vf, *codec, "-r", str(fps), str(path)],
            stdin=subprocess.PIPE, stderr=self.err)

    def write(self, frame) -> None:
        try:
            self.p.stdin.write(frame)
        except BrokenPipeError:
            self.__exit__(None, None, None)

    def __enter__(self):
        return self

    def __exit__(self, exc_type, *_):
        if not self.p.stdin.closed:
            self.p.stdin.close()
        code = self.p.wait()
        self.err.seek(0)
        text = self.err.read()
        self.err.close()
        Path(self.err.name).unlink(missing_ok=True)
        if code and exc_type is None:
            raise RenderError(f"Encoding failed: {text[-300:]}")


def grab(path: Path, at: float, out: Path, height: int = 720) -> Path:
    run(["-ss", f"{max(0, at):.3f}", *SAFE_IN, "-i", str(path), "-frames:v", "1", "-vf", f"scale=-2:{height}", "-q:v", "3", str(out)])
    return out
