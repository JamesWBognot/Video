from dataclasses import dataclass

import skia

from ..config import ROOT

FONTS = ROOT / "assets" / "fonts"


@dataclass(frozen=True)
class Theme:
    name: str
    bg: tuple[str, str]  # gradient top, bottom
    fg: str
    muted: str
    accent: str
    accent2: str
    heading: str
    body: str = "Poppins-SemiBold.ttf"
    mono: str = "IBMPlexMono-Medium.ttf"
    backdrop: str = "particles"  # speed | grid | particles | rays | waves
    upper: bool = False
    caption_font: str = "Poppins ExtraBold"


THEMES = {t.name: t for t in (
    Theme("velocity", ("#16090B", "#050304"), "#FFF6F0", "#B9A29C", "#FF2D1F", "#FF9A3C", "Anton-Regular.ttf", backdrop="speed", upper=True),
    Theme("midnight", ("#0B1020", "#04060D"), "#F4F7FF", "#93A0BF", "#5B8CFF", "#7DE2FF", "ArchivoBlack-Regular.ttf", backdrop="particles"),
    Theme("archive", ("#F1E8D8", "#DCCDB2"), "#221A12", "#776650", "#B3401F", "#2F5D62", "DMSerifDisplay-Regular.ttf", backdrop="rays"),
    Theme("neon", ("#0D0620", "#030109"), "#FBF4FF", "#A593C9", "#FF3DAE", "#30E3FF", "ArchivoBlack-Regular.ttf", backdrop="grid"),
    Theme("terra", ("#10201A", "#060D0A"), "#F5F3E7", "#9FB3A3", "#E9B44C", "#6FD08C", "DMSerifDisplay-Regular.ttf", backdrop="waves"),
    Theme("clean", ("#FFFFFF", "#E8EDF4"), "#0E1726", "#5F6C80", "#1F5EFF", "#00B894", "ArchivoBlack-Regular.ttf", backdrop="waves"),
)}

_faces: dict[str, skia.Typeface] = {}


def face(name: str) -> skia.Typeface:
    if name not in _faces:
        f = skia.Typeface.MakeFromFile(str(FONTS / name))
        if f is None:
            raise FileNotFoundError(name)
        _faces[name] = f
    return _faces[name]


def color(hexv: str, a: float = 1.0) -> int:
    v = int(hexv.lstrip("#"), 16)
    return skia.Color(v >> 16 & 255, v >> 8 & 255, v & 255, int(max(0, min(1, a)) * 255))
