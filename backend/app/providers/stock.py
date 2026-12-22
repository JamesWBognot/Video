"""Real footage and photographs: Pexels (key) and Wikimedia Commons (no key, filtered to reusable licences)."""
import html
import re
from pathlib import Path

from .base import Cost, HttpProvider, MediaResult

FREE = Cost(0, 1, "items")


def _portrait(aspect: str) -> bool:
    return aspect == "9:16"


class Pexels(HttpProvider):
    id = "pexels"

    def headers(self):
        return {"Authorization": self.key}

    def find(self, *, query: str, kind: str, aspect: str, seconds: float, workdir: Path, skip: set[str]) -> MediaResult | None:
        orient = {"9:16": "portrait", "1:1": "square"}.get(aspect, "landscape")
        if kind == "video":
            rows = self.request("GET", "https://api.pexels.com/videos/search",
                                params={"query": query, "orientation": orient, "per_page": 15, "size": "medium"}).json()["videos"]
            for v in rows:
                if f"pexels:{v['id']}" in skip or v["duration"] < seconds:
                    continue
                files = [f for f in v["video_files"] if f.get("file_type") == "video/mp4" and min(f["width"] or 0, f["height"] or 0) >= 720]
                if not files:
                    continue
                best = min(files, key=lambda f: abs(min(f["width"], f["height"]) - 1080))
                path = self.download(best["link"], workdir / "stock.mp4")
                return MediaResult(path, "video/mp4", FREE, "pexels-video", self._credit(v, v["user"]["name"]))
            return None
        rows = self.request("GET", "https://api.pexels.com/v1/search",
                            params={"query": query, "orientation": orient, "per_page": 15}).json()["photos"]
        for p in rows:
            if f"pexels:{p['id']}" not in skip:
                path = self.download(p["src"]["large2x"], workdir / "stock.jpg")
                return MediaResult(path, "image/jpeg", FREE, "pexels-photo", self._credit(p, p["photographer"]))
        return None

    def _credit(self, row: dict, author: str) -> dict:
        return {"ref": f"pexels:{row['id']}", "source": "Pexels", "author": author, "url": row["url"], "license": "Pexels License"}

    def verify(self) -> str:
        self.request("GET", "https://api.pexels.com/v1/search", params={"query": "road", "per_page": 1})
        return "Key works."


# Non-commercial, no-derivatives and share-alike licences are excluded: videos crop, grade and may be monetised.
_OK = re.compile(r"^(cc0|public domain|pd|cc by \d)", re.I)


class Wikimedia(HttpProvider):
    id = "wikimedia"

    def headers(self):
        return {"User-Agent": "Reelforge/0.1 (video production tool)"}

    def find(self, *, query: str, kind: str, aspect: str, seconds: float, workdir: Path, skip: set[str]) -> MediaResult | None:
        if kind != "image":
            return None
        pages = self.request("GET", "https://commons.wikimedia.org/w/api.php", params={
            "action": "query", "format": "json", "generator": "search", "gsrsearch": f"{query} filetype:bitmap", "gsrnamespace": 6,
            "gsrlimit": 20, "prop": "imageinfo", "iiprop": "url|size|mime|extmetadata", "iiurlwidth": 2560,
        }).json().get("query", {}).get("pages", {})
        for p in sorted(pages.values(), key=lambda p: p.get("index", 99)):
            info = (p.get("imageinfo") or [{}])[0]
            meta = info.get("extmetadata", {})
            lic = meta.get("LicenseShortName", {}).get("value", "")
            ref = f"wikimedia:{p['pageid']}"
            if ref in skip or not _OK.match(lic) or info.get("mime") not in ("image/jpeg", "image/png"):
                continue
            if min(info["width"], info["height"]) < 900:
                continue
            path = self.download(info.get("thumburl") or info["url"], workdir / ("stock.png" if info["mime"] == "image/png" else "stock.jpg"), self.headers())
            author = html.unescape(re.sub(r"<[^>]+>", "", meta.get("Artist", {}).get("value", ""))).strip() or "Unknown"
            return MediaResult(path, info["mime"], FREE, "commons", {
                "ref": ref, "source": "Wikimedia Commons", "author": author[:120], "url": info["descriptionurl"], "license": lic,
                "attribution_required": "cc by" in lic.lower()})
        return None

    def verify(self) -> str:
        self.request("GET", "https://commons.wikimedia.org/w/api.php", params={"action": "query", "meta": "siteinfo", "format": "json"})
        return "Reachable. No key needed."
