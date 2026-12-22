"""Your own script, with optional directions. Needs no AI provider.

Scenes are separated by blank lines. A scene may start with a direction line:

    @stat value=1.80 | unit=seconds | label=Fastest pit stop ever | transition=zoom | sfx=impact
    The fastest stop on record took one point eight seconds.

The word after @ is a picture kind (video, image, stock) or a motion template (title, statement, stat, timeline,
compare, list, quote). Lists are written as items=1950: First race; 1978: Ground effect.
`# Title: ...` on the first line names the video. Scenes without directions are designed automatically.
"""
import re
from typing import get_args

from .schemas import Camera, Transition

TEMPLATES = ("title", "statement", "stat", "timeline", "compare", "list", "quote")
KINDS = ("video", "image", "stock")
CHOICES = {"transition": get_args(Transition), "camera": get_args(Camera), "backdrop": ("speed", "grid", "particles", "rays", "waves")}
SCENE_KEYS = {"transition", "sfx", "overlay", "camera", "backdrop"}
STOP = set("a an the of to in on at for and or but is are was were be been it its this that with from by as he she they we you i his her their our your not no so than then into over more most".split())
CYCLE = ("cut", "slide_up", "cut", "zoom", "cut", "blur")


class ScriptError(ValueError):
    pass


def _norm(w: str) -> str:
    return re.sub(r"[^\w]", "", w.lower())


def key_words(text: str, n: int = 2) -> str:
    """The most distinctive words, for colour emphasis."""
    words = [w for w in re.findall(r"[\w'’-]+", text) if _norm(w) not in STOP and len(w) > 3]
    return " ".join(sorted(words, key=len, reverse=True)[:n][:1])


def auto_motion(text: str, first: bool) -> dict:
    """Design a scene from its narration alone."""
    years = re.findall(r"\b(1[5-9]\d\d|20\d\d)\b", text)
    if len(set(years)) >= 2:
        parts = re.split(r"(?<=[,;.])\s+", text)
        items = []
        for y in dict.fromkeys(years):
            part = next((p for p in parts if y in p), "")
            label = re.sub(rf"\b(in|by|on|and|then)?\s*{y}\b[,:]?", "", part, flags=re.I).strip(" ,.;")
            items.append({"value": y, "label": label[:1].upper() + label[1:60]})
        return {"template": "timeline", "headline": "", "items": items[:4]}
    found = re.finditer(r"([$€£]?\d[\d,]*\.?\d*)\s*(%|percent|million|billion|thousand|seconds?|minutes?|hours?|days?|years?|km/h|mph|miles|metres|meters|kg|people|times)?", text)
    m = next((x for x in found if not re.fullmatch(r"(1[5-9]|20)\d\d", x[1])), None)  # a lone year is a date, not a statistic
    if m and not first and m[1].strip("$€£").replace(",", "").replace(".", ""):
        rest = (text[: m.start()] + text[m.end():]).strip(" .,")
        return {"template": "stat", "value": m[1].rstrip(".,"), "unit": (m[2] or "").replace("percent", "%"), "label": " ".join(rest.split()[:14])}
    quote = re.search(r"[“\"]([^”\"]{12,160})[”\"]", text)
    if quote:
        return {"template": "quote", "headline": quote[1], "sub": ""}
    short = re.split(r"(?<=[.!?])\s+", text)[0]
    if len(short.split()) > 12:
        short = " ".join(re.split(r"[,;:—–]", short)[0].split()[:12])
    return {"template": "statement", "headline": short.rstrip(".,;"), "emphasis": key_words(short)}


def _split(text: str) -> list[str]:
    """Undirected paragraphs: one scene per sentence or two, never a wall of words."""
    out, cur = [], ""
    for s in re.split(r"(?<=[.!?])\s+", text.strip()):
        if cur and len((cur + " " + s).split()) > 15:
            out.append(cur)
            cur = s
        else:
            cur = f"{cur} {s}".strip()
    return [*out, cur] if cur else out


def parse(source: str) -> dict:
    title, scenes = "", []
    source = source.replace("\r\n", "\n").strip()
    m = re.match(r"#\s*(?:title:)?\s*(.+)\n?", source, re.I)
    if m:
        title, source = m[1].strip(), source[m.end():]
    for block in re.split(r"\n\s*\n", source):
        lines = [x.strip() for x in block.strip().split("\n") if x.strip()]
        if not lines:
            continue
        if not lines[0].startswith("@"):
            for part in _split(" ".join(lines)):
                scenes.append({"narration": part, "visual_kind": "motion", "motion": auto_motion(part, not scenes),
                               "transition": CYCLE[len(scenes) % len(CYCLE)], "auto": True})
            continue
        head, _, rest = lines[0][1:].partition(" ")
        kind = head.lower()
        if kind not in TEMPLATES + KINDS:
            raise ScriptError(f"Unknown direction “@{head}”. Use one of: {', '.join(TEMPLATES + KINDS)}")
        scene: dict = {"narration": " ".join(lines[1:]), "visual_kind": kind if kind in KINDS else "motion", "transition": "cut"}
        spec: dict = {"template": kind}
        for pair in filter(None, (p.strip() for p in rest.split("|"))):
            key, eq, value = pair.partition("=")
            key, value = key.strip().lower(), value.strip()
            if not eq and kind in KINDS and "visual_prompt" not in scene:  # "@image a red car in rain"
                scene["visual_prompt"] = pair
                continue
            if not eq:
                raise ScriptError(f"Could not read “{pair}” in “{lines[0]}”. Directions are written as name=value, separated by |")
            if key in CHOICES and value not in CHOICES[key]:
                raise ScriptError(f"Unknown {key} “{value}”. Use one of: {', '.join(CHOICES[key])}")
            if key in SCENE_KEYS:
                (spec if key == "backdrop" else scene)[key] = value
            elif key in ("prompt", "query"):
                scene["visual_prompt"] = value
            elif key == "pause":
                if not re.fullmatch(r"\d+(\.\d+)?", value):
                    raise ScriptError(f"“pause={value}” should be a number of seconds")
                scene["pause_after"] = min(5.0, float(value))
            elif key == "items":
                spec["items"] = [
                    {"value": a.strip(), "label": b.strip()} if sep else {"value": "", "label": a.strip()}
                    for a, sep, b in (x.partition(":") for x in value.split(";")) if a.strip()]
            elif key in ("headline", "kicker", "sub", "emphasis", "value", "unit", "label"):
                spec[key] = value
            else:
                raise ScriptError(f"Unknown setting “{key}” in “{lines[0]}”")
        if kind == "compare":  # written "Label: number"
            spec["items"] = [{"label": i["value"], "value": i["label"]} for i in spec.get("items", [])]
        if kind in TEMPLATES:
            scene["motion"] = spec
        elif not scene.get("visual_prompt"):
            scene["visual_prompt"] = scene["narration"]
        if not scene["narration"] and kind in KINDS and not scene.get("visual_prompt"):
            raise ScriptError(f"“{lines[0]}” needs narration or a prompt")
        scenes.append(scene)
    if not scenes:
        raise ScriptError("The script is empty")
    if len(scenes) > 120:
        raise ScriptError("A script can have at most 120 scenes")
    return {"title": title, "scenes": scenes}


def guess_look(text: str) -> tuple[str, str]:
    """Theme and music mood from the subject, when nobody chose them."""
    low = text.lower()
    for words, theme, mood in (
        (("race", "racing", "formula", "speed", "sport", "football", "fight", "car "), "velocity", "energetic"),
        (("war", "crime", "murder", "danger", "mystery", "disaster"), "midnight", "tense"),
        (("ancient", "history", "empire", "century", "king", "queen", "museum"), "archive", "cinematic"),
        (("game", "ai ", "robot", "cyber", "crypto", "music", "tech"), "neon", "energetic"),
        (("nature", "ocean", "forest", "animal", "climate", "health", "food"), "terra", "calm"),
        (("business", "product", "startup", "money", "learn", "how to"), "clean", "uplifting"),
    ):
        if any(w in low for w in words):
            return theme, mood
    return "midnight", "cinematic"
