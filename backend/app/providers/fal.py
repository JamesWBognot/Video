"""fal.ai: one key for many hosted models, through its queue API.

RF_FAL_VIDEO_MODEL picks the video model. Each supported model has an entry in VIDEO_MODELS that maps our request
to its input fields.
"""
import base64
from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path

from ..config import get_settings
from .base import ContentRejected, Cost, HttpProvider, MediaResult, TransientError, VideoRequest, VideoTask

QUEUE = "https://queue.fal.run"
IMAGE_MODEL = "fal-ai/nano-banana-2"


def _uri(p: Path) -> str:
    mime = "image/png" if p.suffix == ".png" else "image/jpeg"
    return f"data:{mime};base64,{base64.b64encode(p.read_bytes()).decode()}"


@dataclass(frozen=True)
class FalVideo:
    usd: dict[str, float]  # per second
    lengths: tuple[int, int]
    build: Callable[[VideoRequest], dict]
    allowed: tuple[int, ...] = ()  # when only some lengths exist

    def seconds(self, wanted: float) -> int:
        if self.allowed:
            return next((a for a in self.allowed if a >= wanted - 0.05), self.allowed[-1])
        return max(self.lengths[0], min(self.lengths[1], round(wanted)))


VIDEO_MODELS = {
    "kling/v4/image-to-video": FalVideo(
        {"720p": 0.157, "1080p": 0.235}, (3, 30),
        lambda r: {"start_image_url": _uri(r.first_frame), "prompt": r.prompt, "duration": round(r.seconds), "resolution": r.resolution}),
    "bytedance/seedance-2.5/us/image-to-video": FalVideo(
        {"720p": 0.473, "1080p": 1.164}, (4, 30),
        lambda r: {"image_url": _uri(r.first_frame), "prompt": r.prompt, "duration": str(round(r.seconds)),
                   "resolution": r.resolution, "generate_audio": False}),
    "fal-ai/veo3.1/fast/image-to-video": FalVideo(
        {"720p": 0.10, "1080p": 0.10}, (4, 8),
        lambda r: {"image_url": _uri(r.first_frame), "prompt": r.prompt, "duration": f"{round(r.seconds)}s",
                   "resolution": r.resolution, "aspect_ratio": r.aspect, "generate_audio": False}, (4, 6, 8)),
}


class Fal(HttpProvider):
    id = "fal"

    def __init__(self, key: str):
        super().__init__(key, timeout=90)
        self.model = get_settings().fal_video_model
        if self.model not in VIDEO_MODELS:
            raise ValueError(f"RF_FAL_VIDEO_MODEL must be one of {', '.join(VIDEO_MODELS)}")
        self.spec = VIDEO_MODELS[self.model]
        self.min_seconds, self.max_seconds = self.spec.lengths

    def headers(self):
        return {"Authorization": f"Key {self.key}"}

    def _submit(self, model: str, body: dict) -> dict:
        data = self.request("POST", f"{QUEUE}/{model}", json=body).json()
        # Use the returned URLs: status paths drop the model's sub-path, so they cannot be built from its id.
        return {"status_url": data["status_url"], "response_url": data["response_url"], "id": data["request_id"]}

    def _status(self, data: dict) -> bool:
        s = self.request("GET", data["status_url"]).json()
        if s.get("error"):
            raise ContentRejected(f"fal could not run this: {s.get('error_type', '')} {s['error']}"[:300], provider=self.id)
        return s["status"] == "COMPLETED"

    def estimate(self, seconds: float, resolution: str) -> Cost:
        n = self.spec.seconds(seconds)
        return Cost(self.spec.usd.get(resolution, max(self.spec.usd.values())) * n, n, "seconds")

    def submit(self, req: VideoRequest, workdir: Path) -> VideoTask:
        if not req.first_frame:
            raise ContentRejected("The fal video models here start from an image, and none was made", provider=self.id)
        req.seconds = self.spec.seconds(req.seconds)
        data = self._submit(self.model, self.spec.build(req))
        return VideoTask(data["id"], "pending", data)

    def poll(self, task: VideoTask) -> VideoTask:
        if self._status(task.data):
            task.state = "done"
        return task

    def fetch(self, task: VideoTask, req: VideoRequest, workdir: Path) -> MediaResult:
        out = self.request("GET", task.data["response_url"]).json()
        if "video" not in out:
            raise TransientError("fal finished without a video", provider=self.id)
        path = self.download(out["video"]["url"], workdir / "fal.mp4")
        return MediaResult(path, "video/mp4", self.estimate(req.seconds, req.resolution), self.model, {"source": f"Generated with {self.model} on fal"})

    def estimate_image(self) -> Cost:
        return Cost(0.12, 1, "images")

    def image(self, *, prompt: str, aspect: str, references: list[Path], workdir: Path) -> MediaResult:
        import time

        body: dict = {"prompt": prompt, "aspect_ratio": aspect, "resolution": "2K", "output_format": "png"}
        model = IMAGE_MODEL
        if references:
            model, body["image_urls"] = f"{IMAGE_MODEL}/edit", [_uri(p) for p in references[:4]]
        data = self._submit(model, body)
        for _ in range(90):
            if self._status(data):
                break
            time.sleep(2)
        else:
            raise TransientError("fal image generation timed out", provider=self.id)
        out = self.request("GET", data["response_url"]).json()
        path = self.download(out["images"][0]["url"], workdir / "image.png")
        return MediaResult(path, "image/png", self.estimate_image(), model, {"source": "Generated with Nano Banana 2 on fal"})

    def verify(self) -> str:
        # A made-up request id: a valid key gets 404/405/422 here, a bad one 401. No generation is started.
        r = self.http.get(f"{QUEUE}/{IMAGE_MODEL}/requests/00000000-0000-0000-0000-000000000000/status", headers=self.headers())
        if r.status_code in (401, 403) or r.status_code >= 500:
            self.check(r)
        return "Key accepted."
