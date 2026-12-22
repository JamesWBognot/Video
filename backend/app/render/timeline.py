"""The cut: when each scene starts, how long it lasts, and how it hands over to the next."""
from dataclasses import dataclass, field

FPS = 30
MIN_SCENE = 1.6
END_HOLD = 1.1  # the last picture stays while the music resolves
# name -> (ffmpeg xfade transition, seconds)
TRANSITIONS: dict[str, tuple[str, float]] = {
    "cut": ("", 0.0),
    "fade": ("fade", 0.5),
    "dip_black": ("fadeblack", 0.6),
    "flash": ("fadewhite", 0.34),
    "slide_left": ("smoothleft", 0.4),
    "slide_up": ("smoothup", 0.4),
    "zoom": ("zoomin", 0.36),
    "blur": ("hblur", 0.36),
    "wipe": ("wiperight", 0.36),
    "circle": ("circleopen", 0.5),
}
RESOLUTIONS = {"720p": 720, "1080p": 1080, "1440p": 1440, "2160p": 2160}
ASPECTS = {"9:16": (9, 16), "16:9": (16, 9), "1:1": (1, 1)}


def frame_size(aspect: str, resolution: str) -> tuple[int, int]:
    a, b = ASPECTS[aspect]
    short = RESOLUTIONS[resolution]
    k = short / min(a, b)
    return round(a * k / 2) * 2, round(b * k / 2) * 2


def _snap(t: float) -> float:
    return round(t * FPS) / FPS


@dataclass
class Shot:
    scene_id: str
    start: float
    seconds: float  # until the next scene starts
    clip: float  # length to render, including the overlap under the next scene
    transition: str
    voice_at: float
    words: list[dict] = field(default_factory=list)  # in programme time


@dataclass
class Cut:
    shots: list[Shot]
    total: float

    @property
    def words(self) -> list[dict]:
        return [w for s in self.shots for w in s.words]


def build(scenes: list) -> Cut:
    """`scenes` need: id, lead, pause_after, transition, voice_seconds, words."""
    shots, at = [], 0.0
    for i, s in enumerate(scenes):
        last = i == len(scenes) - 1
        sec = _snap(max(MIN_SCENE, s.lead + (s.voice_seconds or 0) + s.pause_after) + (END_HOLD if last else 0))
        name = "cut" if last or s.transition not in TRANSITIONS else s.transition
        over = _snap(min(TRANSITIONS[name][1], sec * 0.4))
        words = [{"w": w["w"], "s": round(w["s"] + at + s.lead, 3), "e": round(w["e"] + at + s.lead, 3)} for w in s.words or []]
        shots.append(Shot(s.id, at, sec, sec + over, name, at + s.lead, words))
        at = _snap(at + sec)
    return Cut(shots, at)
