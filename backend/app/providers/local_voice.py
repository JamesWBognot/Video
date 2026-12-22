"""Built-in narrator: the open Kokoro-82M model (Apache 2.0), run on the worker's CPU at no cost per minute.

The published ONNX file does not expose phoneme durations. `app.cli setup-voice` adds them as an output, which
is what gives this voice exact word timing for captions.
"""
import re
import threading
from functools import lru_cache
from pathlib import Path

import numpy as np
import soundfile as sf

from ..config import get_settings
from .base import Cost, ProviderError, Voice, VoiceResult

VOICES = [
    Voice("am_michael", "Michael", "Warm, measured documentary read", "male", "American"),
    Voice("bm_george", "George", "Composed, authoritative", "male", "British"),
    Voice("am_fenrir", "Fenrir", "Energetic, punchy", "male", "American"),
    Voice("am_onyx", "Onyx", "Deep, dramatic", "male", "American"),
    Voice("bm_fable", "Fable", "Storyteller", "male", "British"),
    Voice("af_heart", "Heart", "Natural, expressive", "female", "American"),
    Voice("af_bella", "Bella", "Bright, confident", "female", "American"),
    Voice("af_nicole", "Nicole", "Close and quiet", "female", "American"),
    Voice("bf_emma", "Emma", "Clear, polished", "female", "British"),
]
MODEL, STYLES = "kokoro-timed.onnx", "voices-v1.0.bin"
_lock = threading.Lock()


@lru_cache
def _engine():
    from kokoro_onnx import Kokoro

    d = get_settings().voice_model_dir
    if not (d / MODEL).exists():
        raise ProviderError("The built-in voice is not installed. Run: python -m app.cli setup-voice", provider="builtin")
    return Kokoro(str(d / MODEL), str(d / STYLES))


def installed() -> bool:
    d = get_settings().voice_model_dir
    return (d / MODEL).exists() and (d / STYLES).exists()


def _groups(timings) -> list[tuple[float, float]]:
    """Collapse phoneme timings into one (start, end) per spoken word."""
    out, cur = [], None
    for t in timings:
        ch, s, e = t.phoneme, t.start, t.end
        if ch.isspace():
            cur = None
        elif re.match(r"[^\w\sˈˌː]", ch) and not ch.isalpha():
            continue
        elif cur is None:
            cur = [s, e]
            out.append(cur)
        else:
            cur[1] = e
    return [tuple(g) for g in out]


def align(tokens: list[str], counts: list[int], groups: list[tuple[float, float]], total: float) -> list[dict]:
    """Give each written word the span of the spoken words it became ("1950" is spoken as two)."""
    if not tokens:
        return []
    if sum(counts) != len(groups):  # fall back to sharing the spoken words out in proportion
        n = len(groups)
        if n == 0:
            step = total / len(tokens)
            return [{"w": t, "s": round(i * step, 3), "e": round((i + 1) * step, 3)} for i, t in enumerate(tokens)]
        cum, whole, acc = [0], max(1, sum(counts)), 0
        for c in counts:
            acc += c
            cum.append(round(acc / whole * n))
    else:
        cum = [0]
        for c in counts:
            cum.append(cum[-1] + c)
    words, last = [], 0.0
    for i, t in enumerate(tokens):
        a, b = min(cum[i], len(groups) - 1), max(min(cum[i], len(groups) - 1), cum[i + 1] - 1)
        s, e = max(last, groups[a][0]), groups[b][1]
        words.append({"w": t, "s": round(s, 3), "e": round(max(e, s + 0.05), 3)})
        last = words[-1]["s"]
    return words


class BuiltinVoice:
    id = "builtin"

    def voices(self) -> list[Voice]:
        return VOICES

    def estimate_voice(self, chars: int) -> Cost:
        return Cost(0, chars, "characters")

    def speak(self, *, text: str, voice: str, speed: float, before: str, after: str, workdir: Path) -> VoiceResult:
        if voice not in {v.id for v in VOICES}:
            voice = VOICES[0].id
        lang = "en-gb" if voice[0] == "b" else "en-us"
        k = _engine()
        with _lock:  # one CPU-bound synthesis at a time per worker
            audio, sr, timings = k.create_timed(text, voice=voice, speed=max(0.7, min(1.3, speed)), lang=lang)
            tokens = text.split()
            counts = [len(k.tokenizer.phonemize(t, lang).split()) if re.search(r"\w", t) else 0 for t in tokens]
        audio = np.asarray(audio, dtype=np.float32)
        path = workdir / "voice.wav"
        sf.write(path, audio, sr)
        total = len(audio) / sr
        return VoiceResult(path, "audio/wav", self.estimate_voice(len(text)), "kokoro-82m",
                           {"source": "Kokoro-82M", "license": "Apache-2.0"}, total, words=align(tokens, counts, _groups(timings), total))
