"""YouTube publishing through the official Data API: OAuth connection and resumable upload.

Google locks uploads to private until the API project passes its compliance audit, so a new installation can upload
but not make videos public. See docs/SETUP.md.
"""
import time
from pathlib import Path
from urllib.parse import urlencode

import httpx

from ..config import get_settings
from ..providers.base import AuthError, BadRequest, TransientError

SCOPES = "https://www.googleapis.com/auth/youtube.upload https://www.googleapis.com/auth/youtube.readonly"
TOKEN = "https://oauth2.googleapis.com/token"
CHUNK = 8 * 1024 * 1024
ENTERTAINMENT = "24"  # YouTube category id


def configured() -> bool:
    s = get_settings()
    return bool(s.youtube_client_id and s.youtube_client_secret)


def redirect_uri() -> str:
    return f"{get_settings().public_url.rstrip('/')}/api/publishing/youtube/callback"


def auth_url(state: str) -> str:
    return "https://accounts.google.com/o/oauth2/v2/auth?" + urlencode({
        "client_id": get_settings().youtube_client_id, "redirect_uri": redirect_uri(), "response_type": "code", "scope": SCOPES,
        "access_type": "offline", "prompt": "consent", "state": state})


def _check(r: httpx.Response) -> httpx.Response:
    if r.status_code < 400:
        return r
    text = r.text[:300]
    if r.status_code == 401 or "invalid_grant" in text:
        raise AuthError("YouTube access has expired or was revoked. Reconnect the channel.", provider="youtube")
    if r.status_code == 403 and ("quota" in text.lower() or "rateLimit" in text):
        raise TransientError("The YouTube upload quota for today is used up", provider="youtube", retry_after=3600)
    if r.status_code == 429 or r.status_code >= 500:
        raise TransientError(f"YouTube is unavailable ({r.status_code})", provider="youtube")
    raise BadRequest(f"YouTube rejected the request ({r.status_code}): {text}", provider="youtube")


def _token(data: dict) -> dict:
    s = get_settings()
    r = _check(httpx.post(TOKEN, data={**data, "client_id": s.youtube_client_id, "client_secret": s.youtube_client_secret}, timeout=30)).json()
    return {"access_token": r["access_token"], "expires_at": time.time() + r["expires_in"] - 60, **({"refresh_token": r["refresh_token"]} if "refresh_token" in r else {})}


def exchange(code: str) -> dict:
    return _token({"code": code, "grant_type": "authorization_code", "redirect_uri": redirect_uri()})


def fresh(bundle: dict) -> dict:
    if bundle["expires_at"] > time.time():
        return bundle
    return {**bundle, **_token({"refresh_token": bundle["refresh_token"], "grant_type": "refresh_token"})}


def my_channel(bundle: dict) -> tuple[str, str]:
    items = _check(httpx.get("https://www.googleapis.com/youtube/v3/channels", params={"part": "snippet", "mine": "true"},
                             headers={"Authorization": f"Bearer {bundle['access_token']}"}, timeout=30)).json().get("items")
    if not items:
        raise BadRequest("This Google account has no YouTube channel", provider="youtube")
    return items[0]["id"], items[0]["snippet"]["title"]


def upload(bundle: dict, film: Path, *, title: str, description: str, tags: list[str], privacy: str, state: dict | None, save) -> str:
    """Upload and return the video id. `save(state)` persists the upload session, so a retry continues instead of duplicating."""
    size = film.stat().st_size
    auth = {"Authorization": f"Bearer {bundle['access_token']}"}
    with httpx.Client(timeout=300) as http:
        url = (state or {}).get("url")
        offset = 0
        if url:
            r = http.put(url, headers={**auth, "Content-Range": f"bytes */{size}"})
            if r.status_code in (200, 201):
                return r.json()["id"]
            if r.status_code == 308:
                offset = int(r.headers["range"].split("-")[1]) + 1 if "range" in r.headers else 0
            else:
                url = None
        if not url:
            r = _check(http.post(
                "https://www.googleapis.com/upload/youtube/v3/videos", params={"uploadType": "resumable", "part": "snippet,status"},
                headers={**auth, "X-Upload-Content-Length": str(size), "X-Upload-Content-Type": "video/mp4"},
                json={"snippet": {"title": title.replace("<", "").replace(">", "")[:100], "description": description.replace("<", "").replace(">", "")[:5000],
                                  "tags": tags, "categoryId": ENTERTAINMENT},
                      "status": {"privacyStatus": privacy, "selfDeclaredMadeForKids": False, "containsSyntheticMedia": True}}))
            url = r.headers["location"]
            save({"url": url})
        with film.open("rb") as f:
            while True:
                f.seek(offset)
                data = f.read(CHUNK)
                try:
                    r = http.put(url, content=data, headers={**auth, "Content-Range": f"bytes {offset}-{offset + len(data) - 1}/{size}"})
                except httpx.TransportError as e:
                    raise TransientError("The upload was interrupted", provider="youtube") from e
                if r.status_code in (200, 201):
                    return r.json()["id"]
                if r.status_code != 308:
                    _check(r)
                offset = int(r.headers["range"].split("-")[1]) + 1 if "range" in r.headers else 0
