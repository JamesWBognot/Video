"""Subtitles from real word timings: burned-in animated captions (ASS) and SRT/VTT files."""
import re

ASPECT_LAYOUT = {  # words per caption, chars per line, font size (of 1080 short side), distance from bottom (share of height)
    "tall": (4, 16, 78, 0.235),
    "wide": (9, 40, 52, 0.075),
}
STYLES = {  # name: (upper, highlight active word, box behind text)
    "bold": (True, True, False),
    "clean": (False, False, False),
    "boxed": (False, True, True),
}


def spoken(words: list[dict]) -> list[dict]:
    """Attach stand-alone punctuation to the word before it."""
    out: list[dict] = []
    for w in words:
        if out and not re.search(r"\w", w["w"]):
            out[-1] = {**out[-1], "w": out[-1]["w"] + (" " + w["w"] if w["w"] in ("—", "–", "-") else w["w"])}
        else:
            out.append(dict(w))
    return out


def group(words: list[dict], max_words: int, max_chars: int, lines: int = 2) -> list[list[dict]]:
    """Split at sentence ends and pauses first, then by length."""
    groups, cur = [], []
    for w in words:
        if cur:
            text = " ".join(x["w"] for x in cur)
            stop = re.search(r"[.!?…:]\W*$", text) or w["s"] - cur[-1]["e"] > 0.45
            clause = re.search(r"[,;—–]$", text) and len(cur) >= max_words * 0.5
            if stop or clause or len(cur) >= max_words or len(text) + 1 + len(w["w"]) > max_chars * lines:
                groups.append(cur)
                cur = []
        cur.append(w)
    if cur:
        groups.append(cur)
    return groups


def spans(groups: list[list[dict]], total: float) -> list[tuple[float, float, list[dict]]]:
    """On-screen time per group: holds briefly after the last word, never overlapping the next caption."""
    out = []
    for i, g in enumerate(groups):
        nxt = groups[i + 1][0]["s"] if i + 1 < len(groups) else total
        end = min(max(g[-1]["e"] + 0.35, g[0]["s"] + 0.5), nxt, total)
        if nxt - end < 0.3:
            end = nxt  # close tiny gaps so captions do not flicker
        out.append((g[0]["s"], end, g))
    return out


def _ass_time(t: float) -> str:
    cs = max(0, round(t * 100))
    return f"{cs // 360000}:{cs // 6000 % 60:02d}:{cs // 100 % 60:02d}.{cs % 100:02d}"


def _bgr(hexv: str) -> str:
    h = hexv.lstrip("#")
    return f"&H00{h[4:6]}{h[2:4]}{h[0:2]}".upper()


def _clean(s: str) -> str:
    return s.replace("\\", "").replace("{", "(").replace("}", ")").replace("\n", " ")


def _break(g: list[dict], max_chars: int) -> int | None:
    """Index of the word that starts line two, chosen to balance the lines."""
    if len(" ".join(w["w"] for w in g)) <= max_chars or len(g) < 2:
        return None
    size = [len(w["w"]) + 1 for w in g]
    return min(range(1, len(g)), key=lambda i: abs(sum(size[:i]) - sum(size[i:])))


def ass(words: list[dict], total: float, w: int, h: int, accent: str, style: str = "bold", font_name: str = "Poppins ExtraBold") -> str:
    upper, hot, boxed = STYLES.get(style, STYLES["bold"])
    tall = h >= w
    max_words, chars, size, bottom = ASPECT_LAYOUT["tall" if tall else "wide"]
    if h == w:
        size, bottom = 62, 0.09
    if style == "clean":
        font_name, size, max_words, chars = "Poppins SemiBold", round(size * 0.78), max_words + 3, round(chars * 1.4)
    u = min(w, h) / 1080
    outline, shadow, border = (14, 0, 3) if boxed else (5.5, 2.5, 1)
    head = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {w}
PlayResY: {h}
WrapStyle: 2
ScaledBorderAndShadow: yes
YCbCr Matrix: TV.709

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: C,{font_name},{size * u * 1.4:.0f},&H00FFFFFF,&H00FFFFFF,{'&H30101010' if boxed else '&H00080808'},&H78000000,0,0,0,0,100,100,0,0,{border},{outline * u:.1f},{shadow * u:.1f},2,{w * 0.07:.0f},{w * 0.07:.0f},{h * bottom:.0f},1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    rows = []
    for start, end, g in spans(group(spoken(words), max_words, chars), total):
        brk = _break(g, chars)
        texts = [_clean(x["w"].upper() if upper else x["w"]) for x in g]
        states = [(start, end, -1)] if not hot else [
            (start if i == 0 else g[i]["s"], g[i + 1]["s"] if i + 1 < len(g) else end, i) for i in range(len(g))]
        for a, b, on in states:
            if b - a < 0.01:
                continue
            parts = []
            for i, t in enumerate(texts):
                if i == on:
                    t = f"{{\\c{_bgr(accent)}&}}{t}{{\\c&H00FFFFFF&}}"
                parts.append(("\\N" if i == brk else " " if i else "") + t)
            pop = "{\\fad(60,0)\\fscx92\\fscy92\\t(0,110,\\fscx100\\fscy100)}" if on <= 0 else ""
            rows.append(f"Dialogue: 0,{_ass_time(a)},{_ass_time(b)},C,,0,0,0,,{pop}{''.join(parts)}")
    return head + "\n".join(rows) + "\n"


def _stamp(t: float, sep: str) -> str:
    ms = max(0, round(t * 1000))
    return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d}{sep}{ms % 1000:03d}"


def srt(words: list[dict], total: float) -> str:
    out = []
    for i, (a, b, g) in enumerate(spans(group(spoken(words), 12, 40), total), 1):
        brk = _break(g, 40)
        text = "".join(("\n" if j == brk else " " if j else "") + x["w"] for j, x in enumerate(g))
        out.append(f"{i}\n{_stamp(a, ',')} --> {_stamp(b, ',')}\n{text}\n")
    return "\n".join(out)


def vtt(words: list[dict], total: float) -> str:
    return "WEBVTT\n\n" + re.sub(r"(\d\d:\d\d:\d\d),(\d{3})", r"\1.\2", srt(words, total))
