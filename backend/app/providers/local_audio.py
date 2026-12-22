"""Built-in score and sound design: synthesised on the worker, free, and free of any third-party licence.

It is a dependable fallback, not a replacement for a dedicated music model: five moods, one arrangement engine
that builds and resolves to the exact length of the video, and a small set of transition and accent sounds.
"""
import zlib
from dataclasses import dataclass
from pathlib import Path

import numpy as np
import soundfile as sf
from scipy.signal import butter, fftconvolve, sosfilt

from .base import Cost, MediaResult

SR = 48000
TAU = 2 * np.pi
LICENSE = {"source": "Reelforge built-in synthesiser", "license": "No third-party rights"}


@dataclass(frozen=True)
class Mood:
    bpm: float
    root: int  # MIDI note of the tonic
    chords: tuple[tuple[int, ...], ...]  # semitones above the tonic
    pulse: str  # ostinato instrument: pluck | bass | none
    drums: str  # taiko | four | soft | none
    bright: float  # pad low-pass, Hz


MIN = ((0, 3, 7), (-4, 0, 3), (3, 7, 10), (-2, 2, 5))
MAJ = ((0, 4, 7), (-5, -1, 2), (-3, 0, 4), (-7, -3, 0))
MOODS = {
    "cinematic": Mood(84, 50, MIN, "pluck", "taiko", 1500),
    "tense": Mood(100, 48, ((0, 3, 7), (0, 3, 8), (-2, 2, 5), (1, 5, 8)), "bass", "taiko", 900),
    "uplifting": Mood(108, 53, MAJ, "pluck", "soft", 2600),
    "calm": Mood(68, 55, ((0, 4, 7, 11), (-3, 0, 4, 7), (-7, -3, 0, 4), (-5, -1, 2, 5)), "none", "none", 1300),
    "energetic": Mood(124, 45, MIN, "bass", "four", 2200),
}


def _hz(midi: float) -> float:
    return 440 * 2 ** ((midi - 69) / 12)


def _lp(x, hz, order=2):
    return sosfilt(butter(order, hz, fs=SR, output="sos"), x, axis=0)


def _hp(x, hz, order=2):
    return sosfilt(butter(order, hz, "high", fs=SR, output="sos"), x, axis=0)


def _t(sec):
    return np.arange(int(sec * SR)) / SR


def _env(n, attack, release):
    e = np.ones(n)
    a, r = min(n, int(attack * SR)), min(n, int(release * SR))
    e[:a] *= np.sin(np.linspace(0, np.pi / 2, a)) ** 2
    e[n - r:] *= np.cos(np.linspace(0, np.pi / 2, r)) ** 2
    return e


def _add(buf, x, at, gain=1.0, pan=0.0):
    i = int(at * SR)
    if i >= len(buf) or i < 0:
        return
    x = x[: len(buf) - i]
    if x.ndim == 1:
        ang = (pan + 1) * np.pi / 4
        x = np.stack([x * np.cos(ang), x * np.sin(ang)], 1) * 1.2
    buf[i: i + len(x)] += x * gain


def _pad(freqs, sec, bright, rng):
    t = _t(sec)
    out = np.zeros((len(t), 2))
    for f in freqs:
        for side in (0, 1):
            for det in rng.uniform(-0.0045, 0.0045, 3):
                ph, ff = rng.uniform(0, TAU), f * (1 + det)
                vib = 0.0015 * np.sin(TAU * rng.uniform(3.8, 5.2) * t + ph) / 5
                # Band-limited saw: harmonics stop well below Nyquist, so nothing aliases.
                for h in range(1, min(9, int(6000 / ff) + 1)):
                    out[:, side] += np.sin(TAU * ff * h * (t + vib) + ph * h) / h**1.25
    swell = 0.82 + 0.18 * np.sin(TAU * t / max(sec, 1) - np.pi / 2)
    return _lp(out, bright) * swell[:, None] / (len(freqs) * 3)


def _pluck(f, sec, rng):
    t = _t(sec)
    x = sum(np.sin(TAU * f * h * t * (1 + 0.0004 * h * h)) * np.exp(-t * (2.6 + 1.7 * h)) / h**1.1 for h in range(1, 7))
    x += 0.12 * _lp(rng.normal(size=len(t)), 3000) * np.exp(-t * 90)
    return x * _env(len(t), 0.002, 0.08)


def _bass(f, sec):
    t = _t(sec)
    x = sum(np.sin(TAU * f * h * t) / h for h in range(1, 8))
    return np.tanh(_lp(x, 420) * 1.6) * _env(len(t), 0.006, 0.07) * np.exp(-t * 2.2)


def _drum(kind, rng):
    if kind == "taiko":
        t = _t(1.3)
        f = 52 + 46 * np.exp(-t * 26)
        x = np.sin(TAU * np.cumsum(f) / SR) * np.exp(-t * 4.2)
        return np.tanh(x * 1.8 + 0.25 * _lp(rng.normal(size=len(t)), 900) * np.exp(-t * 30))
    if kind == "kick":
        t = _t(0.4)
        return np.sin(TAU * np.cumsum(46 + 120 * np.exp(-t * 42)) / SR) * np.exp(-t * 10)
    if kind == "clap":
        t = _t(0.28)
        return _hp(_lp(rng.normal(size=len(t)), 6500), 1100) * np.exp(-t * 20) * 0.6
    t = _t(0.09)
    return _hp(rng.normal(size=len(t)), 7500) * np.exp(-t * 60) * 0.5


def _reverb(x, sec, wet, rng):
    t = _t(sec)
    ir = _lp(rng.normal(size=(len(t), 2)), 5200) * np.exp(-t * 5.2 / sec)[:, None]
    ir[: int(0.012 * SR)] = 0
    ir /= np.sqrt((ir**2).sum(0))
    return x + wet * np.stack([fftconvolve(x[:, c], ir[:, c])[: len(x)] for c in (0, 1)], 1)


def compose(mood: str, seconds: float, seed: int = 0) -> np.ndarray:
    m = MOODS.get(mood, MOODS["cinematic"])
    rng = np.random.default_rng(seed)
    beat = 60 / m.bpm
    # Stretch the tempo slightly so whole bars land exactly on the ending.
    tail = min(4.0, seconds * 0.12)
    bars = max(2, round((seconds - tail) / (beat * 4)))
    beat = (seconds - tail) / bars / 4
    bar = beat * 4
    n = int(seconds * SR)
    pads, keys, low, drums = (np.zeros((n, 2)) for _ in range(4))
    pattern = [rng.permutation([0, 1, 2, 1, 0, 2, 1, 2]) for _ in range(2)]
    for b in range(bars):
        x = b / bars
        chord = m.chords[(b // 2) % 4] if b < bars - 1 else m.chords[0]
        level = 0.55 if x < 0.12 else 0.8 if x < 0.45 else 1.0
        notes = [m.root + c for c in chord]
        if b % 2 == 0:  # chords last two bars and overlap into the next
            hold = min(bar * 2, seconds - b * bar) + 0.8
            voicing = [_hz(k) for k in notes] + ([_hz(notes[0] + 12), _hz(notes[2] + 12)] if x >= 0.45 else [])
            p = _pad(voicing, hold, m.bright * (0.7 + 0.6 * level), rng)
            _add(pads, p * _env(len(p), 0.7, 0.9)[:, None], b * bar, 0.55 * level)
            t = _t(hold)
            sub = np.sin(TAU * _hz(notes[0] - 12) * t) + 0.3 * np.sin(TAU * _hz(notes[0]) * t)
            _add(low, sub * _env(len(t), 0.3, 0.8), b * bar, 0.24 * level)
        if x >= 0.12 and m.pulse != "none":
            for i in range(8):
                at = b * bar + i * beat / 2
                accent = 1.0 if i % 4 == 0 else 0.62 + 0.12 * rng.random()
                if m.pulse == "pluck":
                    k = notes[pattern[(b // 4) % 2][i] % len(notes)] + (24 if x > 0.45 and i % 2 else 12)
                    _add(keys, _pluck(_hz(k), 1.2, rng), at, 0.2 * level * accent, (-0.45, 0.45)[i % 2])
                else:
                    _add(low, _bass(_hz(notes[0] - 12 + (12 if i in (3, 6) else 0)), beat / 2), at, 0.34 * level * accent)
        if m.pulse == "none" and x >= 0.08:
            for i, k in enumerate([0, 2, 1, 3]):
                _add(keys, _pluck(_hz(notes[k % len(notes)] + 12), 2.4, rng), (b + i / 4) * bar + rng.uniform(0, 0.015), 0.22, rng.uniform(-0.4, 0.4))
        if x >= 0.45 and m.drums != "none":
            hits = {"taiko": [(0, "taiko", 0.6), (1.5, "taiko", 0.34), (2.5, "taiko", 0.42), (3.5, "taiko", 0.26 if b % 2 else 0)],
                    "four": [(i, "kick", 0.55) for i in range(4)] + [(i, "clap", 0.24) for i in (1, 3)] + [(i + 0.5, "hat", 0.2) for i in range(4)],
                    "soft": [(0, "kick", 0.42), (2, "kick", 0.36), (1, "clap", 0.14), (3, "clap", 0.16)] + [(i / 2, "hat", 0.08) for i in range(8)]}[m.drums]
            for at, kind, g in hits:
                if g:
                    _add(drums, _drum(kind, rng), (b + at / 4) * bar, g, rng.uniform(-0.12, 0.12))
        elif x >= 0.12 and m.drums == "taiko" and b % 2 == 0:
            _add(drums, _drum("taiko", rng), b * bar, 0.4)
    # Resolve: tonic chord, one last low hit, ring out.
    end = bars * bar
    p = _pad([_hz(m.root + c) for c in m.chords[0]] + [_hz(m.root - 12)], seconds - end + 0.01, m.bright, rng)
    _add(pads, p * _env(len(p), 0.4, max(0.5, (seconds - end) * 0.8))[:, None], end, 0.6)
    if m.drums != "none":
        _add(drums, _drum("taiko", rng), end, 0.6)
    mix = _reverb(pads + keys, 2.6, 0.38, rng) + _reverb(drums, 1.4, 0.16, rng) + low
    mix = _hp(mix, 32)
    mix *= _env(n, 0.5, min(2.5, tail))[:, None]
    mix = np.tanh(mix / (np.percentile(np.abs(mix), 99.7) + 1e-9) * 0.8)
    return (mix * 0.72).astype(np.float32)


def _whoosh(sec, rng, up=False):
    t = _t(sec)
    x = np.zeros((len(t), 2))
    shape = t / sec
    env = (shape**2.2 if up else np.sin(np.pi * shape**0.75) ** 2)
    noise = rng.normal(size=(len(t), 2))
    for lo, hi, c in ((180, 700, 0.25), (600, 2000, 0.5), (1800, 6500, 0.75)):  # energy sweeps up through the bands
        x += _hp(_lp(noise, hi), lo) * np.exp(-(((shape if up else np.sin(np.pi * shape)) - c) ** 2) / 0.09)[:, None]
    pan = np.linspace(-0.7, 0.7, len(t))
    x[:, 0] *= np.sqrt((1 - pan) / 2) * 1.4
    x[:, 1] *= np.sqrt((1 + pan) / 2) * 1.4
    return x * env[:, None]


def _impact(sec, rng):
    t = _t(max(sec, 1.8))
    f = 38 + 70 * np.exp(-t * 16)
    boom = np.sin(TAU * np.cumsum(f) / SR) * np.exp(-t * 2.4)
    crack = _lp(rng.normal(size=len(t)), 2600) * np.exp(-t * 24) * 0.5
    return _reverb(np.stack([boom + crack] * 2, 1), 1.8, 0.3, rng)


def _riser(sec, rng):
    t = _t(sec)
    f = 140 * 2 ** (2 * (t / sec) ** 1.6)
    tone = sum(np.sin(TAU * np.cumsum(f * d) / SR) for d in (1, 1.008, 1.5)) * (t / sec) ** 2 * 0.25
    return np.stack([tone] * 2, 1) + _whoosh(sec, rng, up=True) * 0.7


def _tick(sec, rng):
    t = _t(0.12)
    x = (np.sin(TAU * 2100 * t) + 0.5 * np.sin(TAU * 3300 * t)) * np.exp(-t * 70)
    return np.stack([x] * 2, 1)


def _shimmer(sec, rng):
    out = np.zeros((int(max(sec, 1.6) * SR), 2))
    for i, k in enumerate((0, 4, 7, 12, 16)):
        _add(out, _pluck(_hz(81 + k), 1.4, rng), i * 0.055, 0.4, rng.uniform(-0.7, 0.7))
    return _reverb(out, 1.6, 0.6, rng)


def _engine(sec, rng):
    """A passing engine note with Doppler shift."""
    t = _t(max(sec, 1.8))
    d = t[-1]
    x = (t - d * 0.48) * 62
    dist = np.sqrt(x**2 + 9**2)
    f = 172 * (1 - np.gradient(dist, 1 / SR) / 343)
    ph = TAU * np.cumsum(f) / SR
    tone = sum(np.sin(ph * h + h) / h**0.7 for h in (1, 2, 3, 4, 6, 8))
    x_ = np.tanh(tone * 0.9) + 0.25 * _lp(rng.normal(size=len(t)), 2400)
    gain = (9 / dist) ** 0.9
    pan = np.clip(x / 60, -0.8, 0.8)
    return np.stack([x_ * gain * np.sqrt((1 - pan) / 2), x_ * gain * np.sqrt((1 + pan) / 2)], 1) * _env(len(t), 0.2, 0.3)[:, None]


SOUNDS = {
    "whoosh": (_whoosh, ("whoosh", "swoosh", "swish", "wind", "sweep", "transition")),
    "impact": (_impact, ("impact", "hit", "boom", "slam", "crash", "thud", "explosion", "drum")),
    "riser": (_riser, ("riser", "rise", "build", "tension", "swell")),
    "engine": (_engine, ("engine", "car", "motor", "race", "pass-by", "vehicle", "rev")),
    "shimmer": (_shimmer, ("shimmer", "sparkle", "chime", "magic", "bell", "glow", "ding")),
    "tick": (_tick, ("tick", "click", "clock", "tap", "button", "shutter")),
}


def match_sound(prompt: str) -> str:
    low = prompt.lower()
    return next((k for k, (_, words) in SOUNDS.items() if any(w in low for w in words)), "whoosh")


class BuiltinAudio:
    id = "builtin"

    def estimate_music(self, seconds: float) -> Cost:
        return Cost(0, seconds, "seconds")

    def music(self, *, prompt: str, mood: str, seconds: float, seed: int, workdir: Path) -> MediaResult:
        path = workdir / "music.wav"
        sf.write(path, compose(mood, max(6.0, seconds), seed), SR, subtype="PCM_16")
        return MediaResult(path, "audio/wav", self.estimate_music(seconds), "score-1", LICENSE, seconds)

    def estimate_sfx(self, seconds: float) -> Cost:
        return Cost(0, seconds, "seconds")

    def sfx(self, *, prompt: str, seconds: float, workdir: Path) -> MediaResult:
        fn = SOUNDS[match_sound(prompt)][0]
        x = fn(max(0.4, min(4.0, seconds)), np.random.default_rng(zlib.crc32(prompt.encode())))
        path = workdir / "sfx.wav"
        sf.write(path, (x / (np.abs(x).max() + 1e-9) * 0.8).astype(np.float32), SR, subtype="PCM_16")
        return MediaResult(path, "audio/wav", self.estimate_sfx(seconds), "sound-1", LICENSE, len(x) / SR)
