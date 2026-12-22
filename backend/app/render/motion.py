"""Motion graphics: designed, animated scenes drawn natively at the output size.

Each template is a function that draws one frame at time t. Reveals are cued to the narration: an item whose label
is spoken appears on that word.
"""
import math
import random
import re
from collections.abc import Callable
from dataclasses import dataclass, field
from pathlib import Path

import skia

from .ffmpeg import FrameWriter
from .theme import Theme, color, face


def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))


def out_expo(x):
    x = clamp(x)
    return 1 if x >= 1 else 1 - 2 ** (-10 * x)


def out_cubic(x):
    return 1 - (1 - clamp(x)) ** 3


def in_out(x):
    x = clamp(x)
    return x * x * (3 - 2 * x)


ONES = "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split()
TENS = "twenty thirty forty fifty sixty seventy eighty ninety".split()


def spoken(n: int) -> str:
    """0 to 99 the way a script spells it, joined: 67 gives "sixtyseven"."""
    return ONES[n] if n < 20 else TENS[n // 10 - 2] + (ONES[n % 10] if n % 10 else "")


def _norm(s: str) -> str:
    return re.sub(r"[^a-z0-9]", "", s.lower())


@dataclass
class Ctx:
    c: skia.Canvas
    w: int
    h: int
    t: float
    dur: float
    theme: Theme
    words: list[dict] = field(default_factory=list)  # narration, already offset to scene time

    @property
    def u(self) -> float:
        return min(self.w, self.h) / 1080

    @property
    def tall(self) -> bool:
        return self.h > self.w

    @property
    def box(self) -> skia.Rect:
        """Where content may sit: clear of platform UI and of the caption band."""
        if self.tall:
            return skia.Rect.MakeLTRB(self.w * 0.085, self.h * 0.13, self.w * 0.915, self.h * 0.655)
        return skia.Rect.MakeLTRB(self.w * 0.09, self.h * 0.12, self.w * 0.91, self.h * 0.76)

    def cue(self, text: str, fallback: float, after: float = 0.0) -> float:
        """When the narration says `text` (its first word of substance), else `fallback`."""
        want = [_norm(x) for x in text.split() if len(_norm(x)) > 2 or any(ch.isdigit() for ch in x)]
        for w in want[:2]:
            # A figure on screen is often a word in the script: "5 titles" is read "five titles".
            whole = re.match(r"\d+", text.strip("$€£ "))
            forms = (w, spoken(int(whole[0]))) if whole and len(whole[0]) < 3 and w.startswith(whole[0]) else (w,)
            for x in self.words:
                if x["s"] >= after - 0.01 and _norm(x["w"]).startswith(forms):
                    return max(0.0, x["s"] - 0.12)
        return fallback


# ---- text -------------------------------------------------------------------------------------------------------
def font(name: str, size: float) -> skia.Font:
    f = skia.Font(face(name), size)
    f.setEdging(skia.Font.Edging.kAntiAlias)
    f.setSubpixel(True)
    return f


def wrap(text: str, f: skia.Font, width: float) -> list[str]:
    lines, cur = [], ""
    for word in text.split():
        trial = f"{cur} {word}".strip()
        if cur and f.measureText(trial) > width:
            lines.append(cur)
            cur = word
        else:
            cur = trial
    return [*lines, cur] if cur else lines


def fit(text: str, name: str, size: float, width: float, height: float, lead: float = 1.08) -> tuple[skia.Font, list[str], float]:
    """The largest size up to `size` at which the text fits the box."""
    while True:
        f = font(name, size)
        lines = wrap(text, f, width)
        if (len(lines) * size * lead <= height and all(f.measureText(x) <= width for x in lines)) or size < 16:
            return f, lines, size * lead
        size *= 0.94


def _rise(k: Ctx, text: str, x: float, y: float, f: skia.Font, paint: skia.Paint, start: float, center=False, dur=0.7):
    """A line of text sliding up from behind an invisible edge."""
    p = out_expo((k.t - start) / dur)
    if p <= 0:
        return
    size = f.getSize()
    if center:
        x -= f.measureText(text) / 2
    k.c.save()
    k.c.clipRect(skia.Rect.MakeLTRB(-k.w, y - size * 1.08, k.w * 2, y + size * 0.3))
    k.c.drawString(text, x, y + (1 - p) * size * 1.25, f, paint)
    k.c.restore()


def _paint(hexv: str, a: float = 1.0) -> skia.Paint:
    return skia.Paint(Color=color(hexv, a), AntiAlias=True)


def _head(k: Ctx, s: str) -> str:
    return s.upper() if k.theme.upper else s


def _kicker(k: Ctx, text: str, x: float, y: float, start: float, center=False):
    f = font(k.theme.mono, 30 * k.u)
    text = text.upper()
    a = out_cubic((k.t - start) / 0.5)
    w = sum(f.measureText(ch) + 4 * k.u for ch in text)
    if center:
        x -= (w + 62 * k.u) / 2
    k.c.drawRect(skia.Rect.MakeXYWH(x, y - 13 * k.u, 44 * k.u * a, 5 * k.u), _paint(k.theme.accent))
    x += 62 * k.u
    for i, ch in enumerate(text):  # letter-spaced, typed on
        if k.t > start + 0.15 + i * 0.018:
            k.c.drawString(ch, x, y, f, _paint(k.theme.muted))
        x += f.measureText(ch) + 4 * k.u


def _block(k: Ctx, text: str, size: float, x: float, y: float, w: float, h: float, start: float, hexv: str | None = None,
           name: str | None = None, center=False, stagger=0.09, emphasis: str | None = None) -> float:
    """A wrapped heading, revealed line by line. Returns the y below it."""
    f, lines, lh = fit(text, name or k.theme.heading, size, w, h)
    y += f.getSize() * 0.86
    hot = {_norm(x) for x in (emphasis or "").split()}
    for i, line in enumerate(lines):
        x0 = x - f.measureText(line) / 2 if center else x
        for word in line.split(" "):
            col = k.theme.accent if _norm(word) in hot and hot else (hexv or k.theme.fg)
            _rise(k, word, x0, y, f, _paint(col), start + i * stagger)
            x0 += f.measureText(word + " ")
        y += lh
    return y - lh + f.getSize() * 0.25


# ---- backdrops --------------------------------------------------------------------------------------------------
def _speed(c, w, h, t, th: Theme, rng):
    vx, vy = w * (0.5 + 0.12 * math.sin(t * 0.25)), h * 0.44
    reach = math.hypot(w, h) * 0.75
    for i in range(230):
        ang, seed, sp = rng.uniform(0, math.tau), rng.random(), rng.uniform(0.35, 0.95)
        z = (seed + t * sp) % 1
        r0, r1 = reach * z**2.4, reach * min(1.3, z + 0.10 + 0.12 * z) ** 2.4
        dx, dy = math.cos(ang), math.sin(ang) * 0.82
        p = _paint((th.accent, th.accent2, th.fg)[(i % 7 == 0) + (i % 11 == 0)], (0.25 + 0.75 * z) * min(1, z * 6))
        p.setStrokeWidth((0.9 + 6.5 * z**2) * w / 1080)
        p.setStrokeCap(skia.Paint.kRound_Cap)
        c.drawLine(vx + dx * r0, vy + dy * r0, vx + dx * r1, vy + dy * r1, p)


def _grid(c, w, h, t, th: Theme, rng):
    hy = h * 0.6
    glow = skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeLinear(
        [skia.Point(0, hy - w * 0.42), skia.Point(0, hy)], [color(th.accent2, 0.5), color(th.accent, 0.75)]))
    c.save()
    c.clipRect(skia.Rect.MakeLTRB(0, 0, w, hy))
    c.drawCircle(w / 2, hy - w * 0.08, w * 0.3, glow)
    c.restore()
    for i in range(-16, 17):
        c.drawLine(w / 2 + i * w * 0.03, hy, w / 2 + i * w * 0.36, h, skia.Paint(Color=color(th.accent, 0.5), AntiAlias=True, StrokeWidth=1.6 * w / 1080))
    for i in range(14):
        z = ((i + t * 0.8) % 14) / 14
        y = hy + (h - hy) * z**2.6
        c.drawLine(0, y, w, y, skia.Paint(Color=color(th.accent, 0.15 + 0.6 * z), AntiAlias=True, StrokeWidth=(0.6 + 2.5 * z) * w / 1080))


def _particles(c, w, h, t, th: Theme, rng):
    for i in range(64):
        z, x, y = rng.random(), rng.random(), rng.random()
        px = (x + t * 0.012 * (0.4 + z) + 0.02 * math.sin(t * 0.4 + i)) % 1.1 * w - 0.05 * w
        py = (y - t * 0.02 * (0.3 + z)) % 1.1 * h - 0.05 * h
        r = (2 + 30 * z**4) * w / 1080
        c.drawCircle(px, py, r, _paint(th.accent2 if i % 3 else th.accent, (0.5 - 0.4 * z) * (0.6 + 0.4 * math.sin(t + i))))


def _rays(c, w, h, t, th: Theme, rng):
    cx, cy, r = w * 0.5, h * 1.08, math.hypot(w, h) * 1.2
    for i in range(18):
        a0 = math.tau * i / 18 + t * 0.03
        path = skia.Path()
        path.moveTo(cx, cy)
        path.lineTo(cx + r * math.cos(a0), cy + r * math.sin(a0))
        path.lineTo(cx + r * math.cos(a0 + math.tau / 36), cy + r * math.sin(a0 + math.tau / 36))
        path.close()
        c.drawPath(path, _paint(th.accent, 0.055))


def _waves(c, w, h, t, th: Theme, rng):
    for i in range(16):
        path = skia.Path()
        base = h * (0.1 + 0.06 * i)
        for s in range(0, 41):
            x = w * s / 40
            y = base + h * 0.03 * math.sin(s * 0.22 + t * 0.5 + i * 0.5) + h * 0.018 * math.sin(s * 0.41 - t * 0.35 + i)
            if s:
                path.lineTo(x, y)
            else:
                path.moveTo(x, y)
        c.drawPath(path, skia.Paint(Color=color(th.accent2 if i % 4 else th.accent, 0.22), AntiAlias=True,
                                    Style=skia.Paint.kStroke_Style, StrokeWidth=1.8 * w / 1080))


BACKDROPS = {"speed": _speed, "grid": _grid, "particles": _particles, "rays": _rays, "waves": _waves}


def _backdrop(k: Ctx, small: skia.Surface, name: str, seed: int) -> None:
    """Drawn at half size and scaled up: it is soft by design, and this keeps rendering near real time."""
    c, w, h, th = small.getCanvas(), small.width(), small.height(), k.theme
    c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeLinear([skia.Point(0, 0), skia.Point(0, h)], [color(th.bg[0]), color(th.bg[1])])))
    gx, gy = w * (0.5 + 0.22 * math.sin(k.t * 0.35 + seed)), h * (0.4 + 0.1 * math.cos(k.t * 0.3))
    c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeRadial(skia.Point(gx, gy), max(w, h) * 0.6, [color(th.accent, 0.26), color(th.accent, 0)])))
    BACKDROPS.get(name, _particles)(c, w, h, k.t, th, random.Random(seed))
    # Quiet the area behind type so text always has contrast.
    c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeRadial(
        skia.Point(w / 2, h * 0.4), max(w, h) * 0.5, [color(th.bg[1], 0.66), color(th.bg[1], 0.4), color(th.bg[1], 0.0)], [0, 0.42, 0.9])))
    k.c.drawImageRect(small.makeImageSnapshot(), skia.Rect.MakeWH(k.w, k.h), skia.SamplingOptions(skia.FilterMode.kLinear))


# ---- templates --------------------------------------------------------------------------------------------------
def title(k: Ctx, s: dict):
    b = k.box
    if s.get("kicker"):
        _kicker(k, s["kicker"], b.left(), b.top() + b.height() * 0.2, 0.1)
    y = _block(k, _head(k, s.get("headline", "")), (190 if k.tall else 170) * k.u, b.left(), b.top() + b.height() * 0.25, b.width(), b.height() * 0.5, 0.2, emphasis=s.get("emphasis"))
    if s.get("sub"):
        _block(k, s["sub"], 46 * k.u, b.left(), y + 34 * k.u, b.width() * 0.92, 200 * k.u, 0.75, k.theme.muted, k.theme.body)


def statement(k: Ctx, s: dict):
    """The line builds word by word in time with the voice."""
    b, th = k.box, k.theme
    text = _head(k, s.get("headline", ""))
    f, lines, lh = fit(text, th.heading, (170 if k.tall else 150) * k.u, b.width(), b.height() * 0.86, 1.1)
    hot = {_norm(x) for x in (s.get("emphasis") or "").split()}
    y = b.top() + (b.height() - lh * len(lines)) / 2 + f.getSize() * 0.86
    n, i, last, prev = len(text.split()), 0, 0.0, 0.0
    span = min(k.dur * 0.5, 0.22 * n)
    for line in lines:
        x = b.left()
        for word in line.split(" "):
            at = k.cue(word, 0.15 + span * i / max(1, n), last)
            last = max(last, at) if at < k.dur - 0.8 else last
            at = prev = max(prev, min(at, 0.15 + span * i / max(1, n) + 1.2))  # never reveal words out of order
            p = out_expo((k.t - at) / 0.55)
            if p > 0:
                k.c.save()
                k.c.translate(x, y)
                k.c.scale(1 + 0.12 * (1 - p), 1 + 0.12 * (1 - p))
                k.c.drawString(word, 0, (1 - p) * 26 * k.u, f, _paint(th.accent if _norm(word) in hot else th.fg, p))
                k.c.restore()
            x += f.measureText(word + " ")
            i += 1
        y += lh


def stat(k: Ctx, s: dict):
    b, th = k.box, k.theme
    raw = str(s.get("value", ""))
    m = re.search(r"\d[\d,]*\.?\d*", raw)
    at = min(k.cue(raw, 0.25), k.dur * 0.45)
    shown = raw
    p = out_expo((k.t - at) / 1.3)
    if m:
        num = float(m[0].replace(",", ""))
        dec = len(m[0].partition(".")[2])
        # A year counts up over its last decades; everything else from zero.
        base = num - 40 if dec == 0 and "," not in m[0] and 1500 < num < 2100 else 0
        val = base + (num - base) * p
        shown = raw[: m.start()] + (f"{val:,.{dec}f}" if "," in m[0] else f"{val:.{dec}f}") + raw[m.end():]
    if s.get("kicker"):
        _kicker(k, s["kicker"], b.left(), b.top() + b.height() * 0.12, 0.05)
    unit = _head(k, s.get("unit", ""))
    size = (430 if k.tall else 330) * k.u
    f = font(th.heading, size)
    uf = font(th.heading, size * 0.26)
    full = f.measureText(raw) + (uf.measureText(" " + unit) if unit else 0)
    if full > b.width():
        size *= b.width() / full
        f, uf = font(th.heading, size), font(th.heading, size * 0.26)
    y = b.top() + b.height() * 0.2 + size * 0.86
    if k.t >= at - 0.05:
        a = out_cubic((k.t - at + 0.05) / 0.25)
        glow = _paint(th.accent, 0.5 * a)
        glow.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 26 * k.u))
        k.c.save()
        sc = 1 + 0.18 * (1 - out_expo((k.t - at) / 0.6))
        k.c.translate(b.left(), y)
        k.c.scale(sc, sc)
        k.c.drawString(shown, 0, 0, f, glow)
        k.c.drawString(shown, 0, 0, f, _paint(th.fg, a))
        if unit:
            k.c.drawString(unit, f.measureText(raw) + size * 0.06, 0, uf, _paint(th.accent, a))
        k.c.restore()
    bar = y + size * 0.16
    lead = min(at + 0.2, 0.3)  # the caption leads, so the frame is never empty while the figure waits for its word
    k.c.drawRect(skia.Rect.MakeXYWH(b.left(), bar, b.width() * out_expo((k.t - lead) / 1.1), 8 * k.u), _paint(th.accent))
    _block(k, s.get("label", ""), (62 if k.tall else 50) * k.u, b.left(), bar + 44 * k.u, b.width(), 260 * k.u, lead + 0.15, th.fg, th.body)


def timeline(k: Ctx, s: dict):
    b, th = k.box, k.theme
    ev = (s.get("items") or [])[:5]
    if s.get("headline"):
        _block(k, _head(k, s["headline"]), 92 * k.u, b.left(), b.top(), b.width(), 210 * k.u, 0.05)
    n, last, times = len(ev), 0.0, []
    for i, e in enumerate(ev):
        last = max(last + (0.25 if i else 0), min(k.cue(str(e.get("value") or e.get("label", "")), 0.4 + i * max(0.35, (k.dur - 1.6) / max(1, n)), last), k.dur * 0.85))
        times.append(last)
    grow = 0.0
    for i, at in enumerate(times):
        grow = max(grow, (i + out_cubic((k.t - at + 0.25) / 0.5)) / max(1, n - 1) if k.t > at - 0.25 else 0)
    track, hot = _paint(th.muted, 0.35), _paint(th.accent)
    if k.tall:
        top, bot, x = b.top() + b.height() * 0.3, b.bottom() - 40 * k.u, b.left() + 20 * k.u
        k.c.drawRect(skia.Rect.MakeLTRB(x - 3 * k.u, top, x + 3 * k.u, bot), track)
        k.c.drawRect(skia.Rect.MakeLTRB(x - 3 * k.u, top, x + 3 * k.u, top + (bot - top) * clamp(grow - 1 / max(1, n - 1) if n > 1 else 1)), hot)
    else:
        left, right, y0 = b.left() + 20 * k.u, b.right() - b.width() / max(1, n) + 20 * k.u, b.top() + b.height() * 0.56
        k.c.drawRect(skia.Rect.MakeLTRB(left, y0 - 3 * k.u, right, y0 + 3 * k.u), track)
        k.c.drawRect(skia.Rect.MakeLTRB(left, y0 - 3 * k.u, left + (right - left) * clamp(grow - 1 / max(1, n - 1) if n > 1 else 1), y0 + 3 * k.u), hot)
    for i, (e, at) in enumerate(zip(ev, times, strict=True)):
        p = out_expo((k.t - at) / 0.6)
        if p <= 0:
            continue
        frac = i / max(1, n - 1)
        if k.tall:
            px, py, tx, ty, tw = x, top + (bot - top) * frac, x + 56 * k.u, top + (bot - top) * frac + 20 * k.u, b.width() - 80 * k.u
        else:
            px, py, tw = left + (right - left) * frac, y0, b.width() / n - 26 * k.u
            tx, ty = px - 12 * k.u, y0 - 56 * k.u
        pulse = clamp(1 - (k.t - at) / 0.9)
        k.c.drawCircle(px, py, (16 + 60 * (1 - pulse)) * k.u, _paint(th.accent, 0.5 * pulse))
        k.c.drawCircle(px, py, 16 * k.u * p, hot)
        k.c.drawCircle(px, py, 7 * k.u * p, _paint(th.bg[1]))
        yf = font(th.heading, (84 if k.tall else 92) * k.u)
        _rise(k, str(e.get("value", "")), tx, ty + (8 * k.u if k.tall else 0), yf, _paint(th.accent), at)
        off = yf.measureText(str(e.get("value", ""))) + 26 * k.u if k.tall else 0
        _block(k, str(e.get("label", "")), 42 * k.u, tx + off, (ty - 38 * k.u) if k.tall else y0 + 40 * k.u, tw - off, 150 * k.u, at + 0.1, th.fg, th.body)


def compare(k: Ctx, s: dict):
    b, th = k.box, k.theme
    items = (s.get("items") or [])[:5]
    y = b.top()
    if s.get("headline"):
        y = _block(k, _head(k, s["headline"]), 88 * k.u, b.left(), y, b.width(), 220 * k.u, 0.05)
    y += 50 * k.u
    vals = [float((re.search(r"[\d.]+", str(i.get("value", "0")).replace(",", "")) or ["0"])[0] or 0) for i in items]
    top = max(vals, default=1) or 1
    gap = min(230 * k.u, (b.bottom() - y) / max(1, len(items)))
    lf, vf = font(th.body, 42 * k.u), font(th.heading, 62 * k.u)
    for i, (it, v) in enumerate(zip(items, vals, strict=True)):
        at = min(k.cue(str(it.get("label", "")), 0.35 + i * 0.4), k.dur * 0.6)
        p = out_expo((k.t - at) / 1.1)
        yy = y + i * gap
        txt = f"{it.get('value', '')}{s.get('unit', '') and ' ' + s['unit']}"
        _rise(k, str(it.get("label", "")), b.left(), yy + 38 * k.u, lf, _paint(th.fg), at)
        room = b.width() - vf.measureText(txt) - 28 * k.u
        bw = max(8 * k.u, room * v / top * p)
        r = skia.Rect.MakeXYWH(b.left(), yy + 62 * k.u, bw, min(66 * k.u, gap * 0.36))
        if k.t > at:
            lead = v == top
            k.c.drawRoundRect(r, 8 * k.u, 8 * k.u, _paint(th.accent if lead else th.muted, 1 if lead else 0.55))
            k.c.drawString(txt, r.right() + 22 * k.u, r.centerY() + 23 * k.u, vf, _paint(th.fg, clamp(p * 1.4 - 0.4)))


def bullets(k: Ctx, s: dict):
    b, th = k.box, k.theme
    y = b.top() + b.height() * 0.06
    if s.get("headline"):
        y = _block(k, _head(k, s["headline"]), 104 * k.u, b.left(), y, b.width(), 250 * k.u, 0.05) + 50 * k.u
    items = [i.get("label", "") if isinstance(i, dict) else str(i) for i in (s.get("items") or [])[:5]]
    gap = min(150 * k.u, (b.bottom() - y) / max(1, len(items)))
    last = 0.2
    for i, text in enumerate(items):
        last = at = max(last, min(k.cue(text, 0.5 + i * max(0.3, (k.dur - 1.4) / max(1, len(items))), last), k.dur * 0.85))
        p = out_expo((k.t - at) / 0.5)
        if p > 0:
            k.c.drawString(f"{i + 1:02d}", b.left(), y + i * gap + 46 * k.u, font(th.mono, 34 * k.u), _paint(th.accent, p))
            _block(k, text, 54 * k.u, b.left() + 84 * k.u, y + i * gap, b.width() - 84 * k.u, gap * 0.9, at, th.fg, th.body)


def quote(k: Ctx, s: dict):
    b, th = k.box, k.theme
    p = out_expo((k.t - 0.05) / 0.8)
    k.c.drawString("\u201c", b.left() - 8 * k.u, b.top() + 270 * k.u - 40 * k.u * (1 - p), font("DMSerifDisplay-Regular.ttf", 380 * k.u), _paint(th.accent, p))
    y = _block(k, s.get("headline", ""), 92 * k.u, b.left(), b.top() + 230 * k.u, b.width(), b.height() * 0.56, 0.2, name="DMSerifDisplay-Regular.ttf", stagger=0.14)
    if s.get("sub"):
        _kicker(k, s["sub"], b.left(), y + 80 * k.u, 0.9)


TEMPLATES: dict[str, Callable[[Ctx, dict], None]] = {
    "title": title, "statement": statement, "stat": stat, "timeline": timeline, "compare": compare, "list": bullets, "quote": quote}


def render_motion(spec: dict, theme: Theme, w: int, h: int, fps: int, dur: float, out: Path, words: list[dict] | None = None, seed: int = 0) -> Path:
    draw = TEMPLATES.get(spec.get("template", ""), statement)
    frames = max(1, round(dur * fps))
    surf = skia.Surface(w, h)
    small = skia.Surface(w // 2, h // 2)
    c = surf.getCanvas()
    with FrameWriter(out, w, h, fps) as fw:
        for i in range(frames):
            k = Ctx(c, w, h, i / fps, dur, theme, words or [])
            _backdrop(k, small, spec.get("backdrop") or theme.backdrop, seed)
            z = 1 + 0.035 * k.t / max(dur, 1)  # slow drift: nothing is ever frozen
            c.save()
            c.translate(k.box.centerX(), k.box.centerY())
            c.scale(z, z)
            c.translate(-k.box.centerX(), -k.box.centerY())
            draw(k, spec)
            c.restore()
            fw.write(surf.toarray(colorType=skia.kRGBA_8888_ColorType).tobytes())
    return out


def render_overlay(text: str, theme: Theme, w: int, h: int, fps: int, dur: float, out: Path) -> Path:
    """A lower-third label on transparency, for use over footage."""
    length = min(dur, 4.2)
    surf = skia.Surface(w, h)
    c = surf.getCanvas()
    main, _, sub = text.partition("|")
    main, sub = main.strip(), sub.strip()
    with FrameWriter(out, w, h, fps, alpha=True) as fw:
        for i in range(max(1, round(length * fps))):
            t = i / fps
            k = Ctx(c, w, h, t, length, theme)
            c.clear(0)
            leave = in_out((t - length + 0.45) / 0.45) if dur > length + 0.2 else 0
            x, y = w * 0.075, h * (0.17 if k.tall else 0.14)
            f = font(theme.heading, 74 * k.u)
            tw = f.measureText(_head(k, main))
            if tw > w * 0.8:
                f = font(theme.heading, 74 * k.u * w * 0.8 / tw)
                tw = w * 0.8
            c.save()
            c.translate(-leave * w * 0.5, 0)
            c.saveLayerAlpha(None, int(255 * (1 - leave)))
            p = out_expo((t - 0.15) / 0.7)
            c.drawRect(skia.Rect.MakeXYWH(x, y, (tw + 56 * k.u) * p, 104 * k.u), _paint("#0A0A0C", 0.78))
            c.drawRect(skia.Rect.MakeXYWH(x, y, 10 * k.u, 104 * k.u * out_expo((t - 0.05) / 0.4)), _paint(theme.accent))
            _rise(k, _head(k, main), x + 32 * k.u, y + 78 * k.u, f, _paint("#FFFFFF"), 0.3)
            if sub:
                _rise(k, sub.upper(), x + 32 * k.u, y + 148 * k.u, font(theme.mono, 30 * k.u), _paint("#FFFFFF", 0.92), 0.5)
            c.restore()
            c.restore()
            fw.write(surf.toarray(colorType=skia.kRGBA_8888_ColorType).tobytes())
    return out


# ---- stills -----------------------------------------------------------------------------------------------------
MOVES = ("push_in", "pull_out", "pan_left", "pan_right", "tilt_up", "tilt_down")


def render_still(image: Path, move: str, w: int, h: int, fps: int, dur: float, out: Path, seed: int = 0) -> Path:
    """A camera move over a photograph with sub-pixel sampling, so slow moves do not jitter."""
    img = skia.Image.open(str(image))
    if img is None:
        raise ValueError("Unreadable image")
    cover = max(w / img.width(), h / img.height())
    # Shrink very large pictures once; sampling a 40-megapixel source every frame is wasted work.
    if cover < 0.6:
        img = img.resize(int(img.width() * cover * 1.6), int(img.height() * cover * 1.6), skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear))
        cover = max(w / img.width(), h / img.height())
    sx, sy = img.width() * cover - w, img.height() * cover - h  # overflow available for pans
    a0, a1 = {"push_in": (1.04, 1.17), "pull_out": (1.17, 1.04)}.get(move, (1.12, 1.12))
    px = {"pan_left": (1, -1), "pan_right": (-1, 1)}.get(move, (0, 0))
    py = {"tilt_up": (-1, 1), "tilt_down": (1, -1)}.get(move, (0, 0))
    surf = skia.Surface(w, h)
    c = surf.getCanvas()
    rnd = random.Random(seed)
    ph = [rnd.uniform(0, 6) for _ in range(4)]
    n = max(1, round(dur * fps))
    samp = skia.SamplingOptions(skia.CubicResampler.Mitchell())
    with FrameWriter(out, w, h, fps) as fw:
        for i in range(n):
            t = i / fps
            p = 0.5 * (i / max(1, n - 1)) + 0.5 * in_out(i / max(1, n - 1))
            z = a0 + (a1 - a0) * p
            reach_x, reach_y = min(w * 0.12, (sx + w * (z - 1)) / 2), min(h * 0.12, (sy + h * (z - 1)) / 2)
            # A trace of hand-held movement keeps it from feeling mechanical.
            hx = w * 0.0022 * (math.sin(t * 0.9 + ph[0]) + math.sin(t * 1.7 + ph[1]))
            hy = h * 0.0018 * (math.sin(t * 1.1 + ph[2]) + math.sin(t * 1.9 + ph[3]))
            c.save()
            c.translate(w / 2 + reach_x * (px[0] + (px[1] - px[0]) * p) * 0.9 + hx, h / 2 + reach_y * (py[0] + (py[1] - py[0]) * p) * 0.9 + hy)
            c.scale(cover * z, cover * z)
            c.drawImage(img, -img.width() / 2, -img.height() / 2, samp)
            c.restore()
            fw.write(surf.toarray(colorType=skia.kRGBA_8888_ColorType).tobytes())
    return out
