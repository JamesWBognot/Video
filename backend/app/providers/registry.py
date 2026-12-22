"""Which providers exist, which are usable for a workspace, and in what order each job tries them."""
import os
import threading
from collections import OrderedDict
from hashlib import sha256

from sqlalchemy import select
from sqlalchemy.orm import Session

from ..config import get_settings
from ..models import ProviderCredential
from ..security import decrypt
from . import local_voice
from .base import Capability, ProviderInfo
from .claude import Claude
from .elevenlabs import ElevenLabs
from .fal import Fal
from .gemini import Gemini
from .kling import Kling
from .local_audio import BuiltinAudio
from .stock import Pexels, Wikimedia


class Builtin(local_voice.BuiltinVoice, BuiltinAudio):
    """Voice, score and sound effects that need no account."""

    def __init__(self, key: str = ""):
        pass


INFO: dict[str, ProviderInfo] = {i.id: i for i in (
    ProviderInfo("claude", "Claude", ("reasoning",),
                 "Research with cited sources, scripts, storyboards and visual review of every shot.",
                 key_field="anthropic_api_key", key_url="https://platform.claude.com/settings/keys",
                 pricing="$4 in / $20 out per million tokens (Opus 5.6), $0.01 per web search",
                 commercial="Commercial use allowed. Opus 5.6 needs 30-day data retention."),
    ProviderInfo("gemini", "Google Gemini", ("image", "video", "music"),
                 "Gemini Omni Flash clips (3-15 s), Nano Banana 2 stills with reference images, Lyria 3.5 music.",
                 key_field="gemini_api_key", key_url="https://aistudio.google.com/apikey",
                 pricing="Video $0.07/s at 720p, $0.104/s at 1080p. Image $0.101 at 2K. Track $0.08.",
                 commercial="Commercial use allowed on paid projects. Outputs carry an invisible SynthID watermark."),
    ProviderInfo("kling", "Kling AI", ("video",), "Kling 4.0 clips up to 30 s with strong camera control.",
                 key_field="kling_api_key", key_url="https://kling.ai/dev",
                 pricing="$0.157/s at 720p, $0.235/s at 1080p",
                 commercial="Your own commercial videos are fine. Reselling access to customers needs Kling's written consent."),
    ProviderInfo("fal", "fal.ai", ("video", "image"),
                 "One key for hosted Kling 4.0, Seedance 2.5, Veo 3.1 Fast and Nano Banana 2.",
                 key_field="fal_api_key", key_url="https://fal.ai/dashboard/keys",
                 pricing="Kling 4.0 $0.157-0.235/s, Veo 3.1 Fast $0.10/s without audio, image $0.12 at 2K",
                 commercial="Commercial use depends on the model; see each model's page."),
    ProviderInfo("elevenlabs", "ElevenLabs", ("voice", "music", "sfx", "transcribe"),
                 "The most natural narration here, with character-level timing, plus music, effects and transcription.",
                 key_field="elevenlabs_api_key", key_url="https://elevenlabs.io/app/settings/api-keys",
                 pricing="Voice $0.10 per 1,000 characters, music $0.15/min, effects $0.12/min",
                 commercial="Paid plans only. Music terms limit company size by plan and bar offering tracks to end users without an Enterprise agreement."),
    ProviderInfo("pexels", "Pexels", ("stock_video", "stock_image"), "Free stock footage and photographs.",
                 key_field="pexels_api_key", key_url="https://www.pexels.com/api/", pricing="Free",
                 commercial="Free commercial use under the Pexels License."),
    ProviderInfo("wikimedia", "Wikimedia Commons", ("stock_image",),
                 "Historical and documentary photographs, limited to public-domain and CC BY files.", needs_key=False,
                 pricing="Free", commercial="Commercial use allowed. Credits are added to the export automatically."),
    ProviderInfo("builtin", "Built-in", ("voice", "music", "sfx"),
                 "Kokoro narration with word timing, a synthesised score and transition sounds. Runs on your own server.",
                 needs_key=False, pricing="Free", commercial="Apache 2.0 voice model; synthesised audio has no third-party rights.",
                 evidence="live"),
)}

CLASSES = {"claude": Claude, "gemini": Gemini, "kling": Kling, "fal": Fal, "elevenlabs": ElevenLabs,
           "pexels": Pexels, "wikimedia": Wikimedia, "builtin": Builtin}

# Default order per capability. Rationale and prices: docs/PROVIDERS.md.
ORDER: dict[Capability, tuple[str, ...]] = {
    "reasoning": ("claude",),
    "video": ("gemini", "kling", "fal"),
    "image": ("gemini", "fal"),
    "voice": ("elevenlabs", "builtin"),
    "music": ("elevenlabs", "gemini", "builtin"),
    "sfx": ("elevenlabs", "builtin"),
    "stock_video": ("pexels",),
    "stock_image": ("wikimedia", "pexels"),
    "transcribe": ("elevenlabs",),
}

_clients: OrderedDict[tuple[str, str], object] = OrderedDict()
_lock = threading.Lock()


def _client(provider: str, key: str):
    ck = (provider, sha256(key.encode()).hexdigest())
    with _lock:
        if ck not in _clients:
            _clients[ck] = CLASSES[provider](key)
            if len(_clients) > 200:
                _clients.popitem(last=False)
        _clients.move_to_end(ck)
        return _clients[ck]


class Toolbox:
    """The providers one workspace can use right now. Its own keys win over the platform's."""

    def __init__(self, own_keys: dict[str, str]):
        self.own = own_keys

    @classmethod
    def load(cls, db: Session, workspace_id: str) -> "Toolbox":
        rows = db.scalars(select(ProviderCredential).where(ProviderCredential.workspace_id == workspace_id))
        return cls({r.provider: decrypt(r.secret) for r in rows})

    def key(self, provider: str) -> str:
        info = INFO[provider]
        return self.own.get(provider) or (getattr(get_settings(), info.key_field) if info.key_field else "")

    def available(self, provider: str) -> bool:
        if provider == "wikimedia":
            return os.environ.get("RF_DISABLE_WIKIMEDIA") != "1"
        return not INFO[provider].needs_key or bool(self.key(provider))

    def uses_own_key(self, provider: str) -> bool:
        return provider in self.own

    def client(self, provider: str):
        return _client(provider, self.key(provider))

    def order(self, cap: Capability, prefer: str | None = None) -> list[str]:
        """Usable providers for a capability, preferred one first. The rest are fallbacks."""
        ids = [p for p in ORDER[cap] if self.available(p)]
        if cap == "voice" and "builtin" in ids and not local_voice.installed():
            ids.remove("builtin")
        if prefer in ids:
            ids.remove(prefer)
            ids.insert(0, prefer)
        return ids

    def has(self, cap: Capability) -> bool:
        return bool(self.order(cap))


