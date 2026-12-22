"""ElevenLabs: narration with word timing, music, sound effects and transcription."""
import base64
from pathlib import Path

from .base import Cost, HttpProvider, MediaResult, Voice, VoiceResult

API = "https://api.elevenlabs.io/v1"
VOICE_MODEL = "eleven_multilingual_v2"  # the most stable model on long-form reads
MUSIC_MODEL = "music_v2_5"
SFX_MODEL = "eleven_text_to_sound_v3"


def words_from_characters(chars: list[str], starts: list[float], ends: list[float]) -> list[dict]:
    words, cur = [], None
    for c, s, e in zip(chars, starts, ends, strict=False):
        if c.isspace():
            cur = None
        elif cur is None:
            cur = {"w": c, "s": round(s, 3), "e": round(e, 3)}
            words.append(cur)
        else:
            cur["w"] += c
            cur["e"] = round(e, 3)
    return words


class ElevenLabs(HttpProvider):
    id = "elevenlabs"
    _voices: list[Voice] | None = None

    def __init__(self, key: str):
        super().__init__(key, timeout=300)

    def headers(self):
        return {"xi-api-key": self.key}

    def voices(self) -> list[Voice]:
        if self._voices is None:
            rows = self.request("GET", f"{API}/voices").json()["voices"]
            self._voices = [
                Voice(v["voice_id"], v["name"], (v.get("labels") or {}).get("description") or v.get("description") or "",
                      (v.get("labels") or {}).get("gender", ""), (v.get("labels") or {}).get("accent", "")) for v in rows]
        return self._voices

    def estimate_voice(self, chars: int) -> Cost:
        return Cost(chars / 1000 * 0.10, chars, "characters")

    def speak(self, *, text: str, voice: str, speed: float, before: str, after: str, workdir: Path) -> VoiceResult:
        data = self.request("POST", f"{API}/text-to-speech/{voice}/with-timestamps", params={"output_format": "mp3_44100_128"}, json={
            "text": text, "model_id": VOICE_MODEL, "previous_text": before or None, "next_text": after or None,
            "voice_settings": {"stability": 0.45, "similarity_boost": 0.8, "style": 0.15, "use_speaker_boost": True,
                               "speed": max(0.7, min(1.2, speed))},
        }).json()
        path = workdir / "voice.mp3"
        path.write_bytes(base64.b64decode(data["audio_base64"]))
        a = data.get("alignment") or {"characters": [], "character_start_times_seconds": [], "character_end_times_seconds": []}
        words = words_from_characters(a["characters"], a["character_start_times_seconds"], a["character_end_times_seconds"])
        return VoiceResult(path, "audio/mpeg", self.estimate_voice(len(text)), VOICE_MODEL, {"source": "ElevenLabs"}, words=words)

    def _audio(self, url: str, body: dict, out: Path) -> Path:
        out.write_bytes(self.request("POST", url, json=body).content)
        return out

    def estimate_music(self, seconds: float) -> Cost:
        return Cost(seconds / 60 * 0.15, seconds, "seconds")

    def music(self, *, prompt: str, mood: str, seconds: float, seed: int, workdir: Path) -> MediaResult:
        path = self._audio(f"{API}/music", {
            "prompt": f"{prompt}. Mood: {mood}. Background score under a voice-over, with a resolved ending."[:4100],
            "music_length_ms": int(max(3, min(600, seconds)) * 1000), "model_id": MUSIC_MODEL, "force_instrumental": True,
        }, workdir / "music.mp3")
        return MediaResult(path, "audio/mpeg", self.estimate_music(seconds), MUSIC_MODEL,
                           {"source": "Eleven Music", "terms": "https://elevenlabs.io/eleven-music-model-specific-terms"})

    def estimate_sfx(self, seconds: float) -> Cost:
        return Cost(seconds / 60 * 0.12, seconds, "seconds")

    def sfx(self, *, prompt: str, seconds: float, workdir: Path) -> MediaResult:
        seconds = max(0.5, min(30.0, seconds))
        path = self._audio(f"{API}/sound-generation", {
            "text": prompt, "duration_seconds": seconds, "prompt_influence": 0.4, "model_id": SFX_MODEL}, workdir / "sfx.mp3")
        return MediaResult(path, "audio/mpeg", self.estimate_sfx(seconds), SFX_MODEL, {"source": "ElevenLabs"})

    def transcribe(self, path: Path, seconds: float) -> tuple[str, Cost]:
        with path.open("rb") as f:
            data = self.request("POST", f"{API}/speech-to-text", data={"model_id": "scribe_v2"},
                                files={"file": (path.name, f)}).json()
        return data["text"], Cost(seconds / 3600 * 0.22, seconds, "seconds")

    def verify(self) -> str:
        self._voices = None
        return f"Key works. {len(self.voices())} voices available."
