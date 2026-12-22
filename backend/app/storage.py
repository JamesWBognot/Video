"""File storage behind one small interface: local disk for development, any S3-compatible store in production."""
import shutil
import tempfile
import time
from functools import lru_cache
from pathlib import Path

from .config import get_settings


class LocalStorage:
    def __init__(self, root: Path):
        self.root = root.resolve()

    def _path(self, key: str) -> Path:
        p = (self.root / key).resolve()
        if not p.is_relative_to(self.root):
            raise ValueError("Invalid storage key")
        return p

    def put(self, key: str, src: Path, mime: str) -> None:
        dst = self._path(key)
        dst.parent.mkdir(parents=True, exist_ok=True)
        tmp = dst.with_name(dst.name + ".part")
        shutil.copyfile(src, tmp)
        tmp.replace(dst)

    def local(self, key: str) -> Path:
        """A readable local path for processing."""
        return self._path(key)

    def url(self, key: str, filename: str | None = None) -> str | None:
        return None  # served by the API itself

    def delete(self, key: str) -> None:
        self._path(key).unlink(missing_ok=True)


class S3Storage:
    def __init__(self):
        import boto3
        from botocore.config import Config

        s = get_settings()
        self.bucket = s.s3_bucket
        self.client = boto3.client(
            "s3", endpoint_url=s.s3_endpoint or None, region_name=s.s3_region,
            aws_access_key_id=s.s3_access_key or None, aws_secret_access_key=s.s3_secret_key or None,
            config=Config(signature_version="s3v4", retries={"max_attempts": 5, "mode": "standard"}),
        )
        self.cache = Path(tempfile.gettempdir()) / "reelforge-s3-cache"
        self.cache_bytes = int(s.s3_cache_gb * 1e9)

    def put(self, key: str, src: Path, mime: str) -> None:
        self.client.upload_file(str(src), self.bucket, key, ExtraArgs={"ContentType": mime})

    def local(self, key: str) -> Path:
        dst = self.cache / key
        if dst.exists():
            dst.touch()  # recently used files are kept
        else:
            dst.parent.mkdir(parents=True, exist_ok=True)
            fd = tempfile.NamedTemporaryFile(dir=dst.parent, delete=False)
            fd.close()
            self.client.download_file(self.bucket, key, fd.name)
            self._trim()
            Path(fd.name).replace(dst)
        return dst

    def _trim(self) -> None:
        """Keep the working copies under the limit, oldest first, never one that a running job may be reading."""
        files = sorted((f.stat().st_mtime, f.stat().st_size, f) for f in self.cache.rglob("*") if f.is_file())
        extra = sum(size for _, size, _ in files) - self.cache_bytes
        for mtime, size, f in files:
            if extra <= 0 or time.time() - mtime < 7200:
                return
            f.unlink(missing_ok=True)
            extra -= size

    def url(self, key: str, filename: str | None = None) -> str | None:
        params = {"Bucket": self.bucket, "Key": key}
        if filename:
            params["ResponseContentDisposition"] = f'attachment; filename="{filename}"'
        return self.client.generate_presigned_url("get_object", Params=params, ExpiresIn=3600)

    def delete(self, key: str) -> None:
        self.client.delete_object(Bucket=self.bucket, Key=key)
        (self.cache / key).unlink(missing_ok=True)


@lru_cache
def storage() -> LocalStorage | S3Storage:
    s = get_settings()
    return S3Storage() if s.storage == "s3" else LocalStorage(s.data_dir / "files")
