"""Kling's own API (the 2026 bearer-key API, not the older signed-JWT one)."""
import base64
from pathlib import Path

from ..config import get_settings
from .base import (
    AuthError,
    BadRequest,
    ContentRejected,
    Cost,
    HttpProvider,
    MediaResult,
    TransientError,
    VideoRequest,
    VideoTask,
)

API = "https://api-singapore.klingai.com"
USD = {"720p": 0.157, "1080p": 0.235}


class Kling(HttpProvider):
    id = "kling"
    min_seconds, max_seconds = 3, 30

    def __init__(self, key: str):
        super().__init__(key, timeout=60)
        self.model = get_settings().kling_video_model

    def headers(self):
        return {"Authorization": f"Bearer {self.key}"}

    def check(self, r):
        r = super().check(r)
        body = r.json()
        code = body.get("code", 0)
        if code == 0:
            return r
        msg = f"Kling error {code}: {body.get('message', '')}"
        if code in (1300, 1301):
            raise ContentRejected(msg, provider=self.id)
        if code in (1302, 1303) or 5000 <= code < 6000:
            raise TransientError(msg, provider=self.id, retry_after=30)
        if 1000 <= code <= 1004 or 1100 <= code <= 1103:
            raise AuthError(msg, provider=self.id)
        raise BadRequest(msg, provider=self.id)

    def estimate(self, seconds: float, resolution: str) -> Cost:
        return Cost(USD.get(resolution, USD["1080p"]) * seconds, seconds, "seconds")

    def submit(self, req: VideoRequest, workdir: Path) -> VideoTask:
        contents = [{"type": "prompt", "text": req.prompt}]
        settings: dict = {"resolution": req.resolution, "duration": round(req.seconds)}
        if req.first_frame:
            contents.append({"type": "first_frame", "url": base64.b64encode(req.first_frame.read_bytes()).decode()})
            url, body = f"{API}/image-to-video/{self.model}", {"contents": contents, "settings": settings}
        else:
            settings["aspect_ratio"] = req.aspect
            url, body = f"{API}/text-to-video/{self.model}", {"contents": contents, "settings": settings}
        return VideoTask(self.request("POST", url, json=body).json()["data"]["id"], "pending")

    def poll(self, task: VideoTask) -> VideoTask:
        rows = self.request("GET", f"{API}/tasks", params={"task_ids": task.id}).json().get("data") or []
        row = next((x for x in rows if x.get("id") == task.id), None)
        if row and row["status"] == "failed":
            raise ContentRejected(f"Kling could not make this clip: {row.get('message', 'no reason given')}", provider=self.id)
        if row and row["status"] == "succeeded":
            video = next((o for o in row.get("outputs", []) if o.get("type") == "video"), None)
            if not video:
                raise TransientError("Kling finished without a video", provider=self.id)
            task.state, task.data = "done", {"url": video["url"]}
        return task

    def fetch(self, task: VideoTask, req: VideoRequest, workdir: Path) -> MediaResult:
        path = self.download(task.data["url"], workdir / "kling.mp4")
        return MediaResult(path, "video/mp4", self.estimate(round(req.seconds), req.resolution), self.model,
                           {"source": "Generated with Kling"})

    def verify(self) -> str:
        self.request("POST", f"{API}/tasks", json={"limit": 1})
        return "Key works. Kling 4.0 also needs a Flagship resource pack or balance."
