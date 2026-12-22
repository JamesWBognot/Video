"""Google Gemini API: Gemini Omni video, Gemini image, Lyria music.

Veo 3.1's preview models were shut down on this API on 22 October 2026; Google's replacement here is Gemini Omni
Flash. Veo itself is reachable through the fal adapter by changing RF_FAL_VIDEO_MODEL.
"""
import base64
import re
from pathlib import Path

from ..config import get_settings
from .base import (
    ContentRejected,
    Cost,
    HttpProvider,
    MediaResult,
    ProviderError,
    TransientError,
    VideoRequest,
    VideoTask,
)

API = "https://generativelanguage.googleapis.com/v1beta"
VIDEO_USD = {"360p": 0.023, "720p": 0.07, "1080p": 0.104, "4k": 0.209}  # per second of output
IMAGE_USD = {"1K": 0.067, "2K": 0.101}
MUSIC_USD = 0.08


def _b64(p: Path) -> dict:
    return {"mime_type": "image/png" if p.suffix == ".png" else "image/jpeg", "data": base64.b64encode(p.read_bytes()).decode()}


class Gemini(HttpProvider):
    id = "gemini"
    min_seconds, max_seconds = 3, 15

    def __init__(self, key: str):
        super().__init__(key, timeout=420)
        s = get_settings()
        self.video_model, self.image_model = s.gemini_video_model, s.gemini_image_model

    def headers(self):
        return {"x-goog-api-key": self.key}

    # ---- video -----------------------------------------------------------------------------------------------
    def estimate(self, seconds: float, resolution: str) -> Cost:
        return Cost(VIDEO_USD.get(resolution, VIDEO_USD["1080p"]) * seconds, seconds, "seconds")

    def submit(self, req: VideoRequest, workdir: Path) -> VideoTask:
        items: list[dict] = []
        if req.first_frame:
            items.append({"type": "image", **_b64(req.first_frame)})
        items.append({"type": "text", "text": req.prompt})
        body = {
            "model": self.video_model, "input": items, "store": True,
            "response_format": {"type": "video", "delivery": "uri", "duration": f"{round(req.seconds)}s",
                                "resolution": req.resolution, "aspect_ratio": req.aspect},
        }
        if req.first_frame:
            body["generation_config"] = {"video_config": {"task": "image_to_video"}}
        # The Interactions call blocks until the clip is generated and then returns a file reference.
        data = self.request("POST", f"{API}/interactions", json=body).json()
        video = next((c for step in data.get("steps", []) if step.get("type") == "model_output"
                      for c in step.get("content", []) if c.get("type") == "video"), None)
        if not video:
            raise ContentRejected("Gemini returned no video for this prompt (usually a safety refusal)", provider=self.id)
        if video.get("data"):
            out = workdir / "omni-inline.mp4"
            out.write_bytes(base64.b64decode(video["data"]))
            return VideoTask(data.get("id", "inline"), "done", {"path": str(out)})
        m = re.search(r"files/([A-Za-z0-9_-]+)", video.get("uri", ""))
        if not m:
            raise ProviderError("Gemini returned an unrecognised file reference", provider=self.id)
        return VideoTask(m.group(1), "pending")

    def poll(self, task: VideoTask) -> VideoTask:
        state = self.request("GET", f"{API}/files/{task.id}").json().get("state")
        if state == "FAILED":
            raise TransientError("Gemini failed to process the clip", provider=self.id)
        if state == "ACTIVE":
            task.state = "done"
        return task

    def fetch(self, task: VideoTask, req: VideoRequest, workdir: Path) -> MediaResult:
        if "path" in task.data:
            path = Path(task.data["path"])
        else:
            path = self.download(f"{API}/files/{task.id}:download?alt=media", workdir / "omni.mp4", self.headers())
        return MediaResult(path, "video/mp4", self.estimate(round(req.seconds), req.resolution), self.video_model,
                           {"source": "Generated with Gemini Omni", "watermark": "SynthID"})

    # ---- image and music (generateContent) ---------------------------------------------------------------------
    def _generate(self, model: str, parts: list[dict], config: dict) -> tuple[bytes, str]:
        data = self.request("POST", f"{API}/models/{model}:generateContent",
                            json={"contents": [{"parts": parts}], "generationConfig": config}).json()
        for cand in data.get("candidates", []):
            for part in cand.get("content", {}).get("parts", []):
                blob = part.get("inlineData") or part.get("inline_data")
                if blob and not part.get("thought"):
                    return base64.b64decode(blob["data"]), blob.get("mimeType") or blob.get("mime_type") or ""
        reason = data.get("promptFeedback", {}).get("blockReason") or next(
            (c.get("finishReason") for c in data.get("candidates", [])), "no output")
        raise ContentRejected(f"Gemini returned nothing for this prompt ({reason})", provider=self.id)

    def estimate_image(self) -> Cost:
        return Cost(IMAGE_USD["2K"], 1, "images")

    def image(self, *, prompt: str, aspect: str, references: list[Path], workdir: Path) -> MediaResult:
        parts = [{"text": prompt}] + [{"inline_data": _b64(p)} for p in references[:4]]
        raw, mime = self._generate(self.image_model, parts, {"responseFormat": {"image": {"aspectRatio": aspect, "imageSize": "2K"}}})
        ext = ".jpg" if "jpeg" in mime else ".png"
        path = workdir / f"image{ext}"
        path.write_bytes(raw)
        return MediaResult(path, mime or "image/png", self.estimate_image(), self.image_model,
                           {"source": "Generated with Gemini", "watermark": "SynthID"})

    def estimate_music(self, seconds: float) -> Cost:
        return Cost(MUSIC_USD, 1, "tracks")

    def music(self, *, prompt: str, mood: str, seconds: float, seed: int, workdir: Path) -> MediaResult:
        text = f"{prompt}. Mood: {mood}. About {round(seconds)} seconds long with a clear ending. Instrumental only, no vocals."
        raw, _ = self._generate("lyria-3.5", [{"text": text}], {"responseModalities": ["AUDIO", "TEXT"]})
        path = workdir / "music.mp3"
        path.write_bytes(raw)
        return MediaResult(path, "audio/mpeg", self.estimate_music(seconds), "lyria-3.5",
                           {"source": "Generated with Lyria 3.5", "watermark": "SynthID"})

    def verify(self) -> str:
        self.request("GET", f"{API}/models/{self.image_model}")
        return "Key works. Video generation also needs a paid Gemini project."


