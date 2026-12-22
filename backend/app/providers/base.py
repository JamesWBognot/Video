"""Provider contracts.

The pipeline only ever talks to the interfaces in this file. Adding or replacing a provider means writing
one adapter and registering it in `registry.py`; nothing in the pipeline changes.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Literal, Protocol, runtime_checkable

import httpx
from pydantic import BaseModel

Capability = Literal["reasoning", "video", "image", "voice", "music", "sfx", "stock_video", "stock_image", "transcribe"]


class ProviderError(Exception):
    """Base class. `retryable` tells the queue whether trying again can help."""

    retryable = False

    def __init__(self, message: str, *, provider: str = ""):
        super().__init__(message)
        self.provider = provider


class TransientError(ProviderError):
    """Rate limits, timeouts and server errors."""

    retryable = True

    def __init__(self, message: str, *, provider: str = "", retry_after: float | None = None):
        super().__init__(message, provider=provider)
        self.retry_after = retry_after


class AuthError(ProviderError):
    """The key is missing, wrong or lacks access to the model."""


class ContentRejected(ProviderError):
    """The provider's safety system refused this prompt. Another prompt or provider may work."""


class BadRequest(ProviderError):
    pass


@dataclass
class Cost:
    usd: float
    quantity: float
    unit: str


@dataclass
class MediaResult:
    path: Path
    mime: str
    cost: Cost
    model: str
    license: dict | None = None
    seconds: float | None = None


@dataclass
class VoiceResult(MediaResult):
    words: list[dict] = field(default_factory=list)  # [{w, s, e}] in seconds


@dataclass
class VideoTask:
    """A submitted generation. It is persisted, so a worker restart resumes polling instead of paying twice."""

    id: str
    state: Literal["pending", "done"]
    data: dict = field(default_factory=dict)


@dataclass
class VideoRequest:
    prompt: str
    seconds: float
    aspect: str
    resolution: str
    first_frame: Path | None = None
    references: list[Path] = field(default_factory=list)


@dataclass
class ReasoningResult[T]:
    value: T
    cost: Cost
    model: str
    meta: dict = field(default_factory=dict)


@dataclass(frozen=True)
class Voice:
    id: str
    name: str
    description: str
    gender: str = ""
    accent: str = ""


@dataclass(frozen=True)
class ProviderInfo:
    id: str
    name: str
    capabilities: tuple[Capability, ...]
    summary: str
    needs_key: bool = True
    key_field: str | None = None  # Settings attribute holding the platform key
    key_url: str = ""
    pricing: str = ""
    commercial: str = ""  # what the licence allows, in one line
    # live: exercised against the real service in development. contract: tested against recorded API shapes only.
    evidence: Literal["live", "contract"] = "contract"


@runtime_checkable
class Reasoning(Protocol):
    def structured[T: BaseModel](self, *, system: str, prompt: str, schema: type[T], images: list[Path] | None = None,
                                 effort: str = "medium") -> ReasoningResult[T]: ...

    def research(self, *, system: str, prompt: str, max_searches: int = 8) -> ReasoningResult[str]:
        """Web research. `meta["sources"]` is {url: title} for pages the search really returned."""
        ...


@runtime_checkable
class VideoGenerator(Protocol):
    min_seconds: float
    max_seconds: float

    def estimate(self, seconds: float, resolution: str) -> Cost: ...
    def submit(self, req: VideoRequest, workdir: Path) -> VideoTask: ...
    def poll(self, task: VideoTask) -> VideoTask: ...
    def fetch(self, task: VideoTask, req: VideoRequest, workdir: Path) -> MediaResult: ...


@runtime_checkable
class ImageGenerator(Protocol):
    def estimate_image(self) -> Cost: ...
    def image(self, *, prompt: str, aspect: str, references: list[Path], workdir: Path) -> MediaResult: ...


@runtime_checkable
class VoiceSynth(Protocol):
    def voices(self) -> list[Voice]: ...
    def estimate_voice(self, chars: int) -> Cost: ...
    def speak(self, *, text: str, voice: str, speed: float, before: str, after: str, workdir: Path) -> VoiceResult: ...


@runtime_checkable
class MusicMaker(Protocol):
    def estimate_music(self, seconds: float) -> Cost: ...
    def music(self, *, prompt: str, mood: str, seconds: float, seed: int, workdir: Path) -> MediaResult: ...


@runtime_checkable
class SoundEffects(Protocol):
    def estimate_sfx(self, seconds: float) -> Cost: ...
    def sfx(self, *, prompt: str, seconds: float, workdir: Path) -> MediaResult: ...


@runtime_checkable
class StockLibrary(Protocol):
    def find(self, *, query: str, kind: str, aspect: str, seconds: float, workdir: Path, skip: set[str]) -> MediaResult | None: ...


class HttpProvider:
    """Shared HTTP behaviour: one place that maps status codes to the error classes above."""

    id = ""

    def __init__(self, key: str = "", timeout: float = 120):
        self.key = key
        self.http = httpx.Client(timeout=httpx.Timeout(timeout, connect=15), follow_redirects=True)

    def headers(self) -> dict[str, str]:
        return {}

    def request(self, method: str, url: str, **kw: Any) -> httpx.Response:
        headers = {**self.headers(), **kw.pop("headers", {})}
        try:
            r = self.http.request(method, url, headers=headers, **kw)
        except httpx.TransportError as e:
            raise TransientError(f"Could not reach {self.id}: {type(e).__name__}", provider=self.id) from e
        return self.check(r)

    def check(self, r: httpx.Response) -> httpx.Response:
        if r.status_code < 400:
            return r
        r.read()
        detail = r.text[:400]
        if r.status_code in (401, 403):
            raise AuthError(f"{self.id} refused the API key or its access ({r.status_code}): {detail}", provider=self.id)
        if r.status_code in (408, 425, 429) or r.status_code >= 500:
            wait = r.headers.get("retry-after", "")
            raise TransientError(f"{self.id} is busy or unavailable ({r.status_code}): {detail}", provider=self.id,
                                 retry_after=float(wait) if wait.isdigit() else None)
        raise BadRequest(f"{self.id} rejected the request ({r.status_code}): {detail}", provider=self.id)

    def download(self, url: str, dst: Path, headers: dict | None = None, limit_mb: int = 600) -> Path:
        """Stream a result to disk. Auth headers are only sent when the caller passes them."""
        if not url.startswith("https://"):
            raise BadRequest(f"{self.id} returned a non-HTTPS result URL", provider=self.id)
        size = 0
        try:
            with self.http.stream("GET", url, headers=headers or {}) as r:
                HttpProvider.check(self, r)  # a file host, so not the API envelope a subclass may expect
                with dst.open("wb") as f:
                    for chunk in r.iter_bytes(1 << 20):
                        size += len(chunk)
                        if size > limit_mb << 20:
                            raise BadRequest(f"{self.id} result is larger than {limit_mb} MB", provider=self.id)
                        f.write(chunk)
        except httpx.TransportError as e:
            raise TransientError(f"Download from {self.id} was interrupted", provider=self.id) from e
        return dst
