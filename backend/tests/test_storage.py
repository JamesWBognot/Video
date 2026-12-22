import os
import time

import boto3
import httpx
import pytest
from moto.server import ThreadedMotoServer

from app import storage


@pytest.fixture
def s3(settings, tmp_path, monkeypatch):
    server = ThreadedMotoServer(port=0)
    server.start()
    host, port = server.get_host_and_port()
    url = f"http://127.0.0.1:{port}"
    boto3.client("s3", endpoint_url=url, region_name="us-east-1", aws_access_key_id="a", aws_secret_access_key="b").create_bucket(Bucket="films")
    settings(storage="s3", s3_bucket="films", s3_endpoint=url, s3_access_key="a", s3_secret_key="b", s3_cache_gb=0)
    s = storage.S3Storage()
    s.cache = tmp_path / "cache"
    yield s
    server.stop()


def test_s3_round_trip_and_cache_limit(s3, tmp_path):
    src = tmp_path / "a.txt"
    src.write_text("film")
    for k in ("w/a", "w/b"):
        s3.put(k, src, "text/plain")
    first = s3.local("w/a")
    assert first.read_text() == "film"
    old = time.time() - 9000
    os.utime(first, (old, old))
    s3.local("w/b")
    assert not first.exists()  # over the limit and unused for hours
    r = httpx.get(s3.url("w/a", "My film.mp4"), trust_env=False)
    assert r.text == "film" and "My film.mp4" in r.headers["content-disposition"]
    s3.delete("w/a")
    assert httpx.get(s3.url("w/a"), trust_env=False).status_code == 404


def test_local_storage_stays_in_its_folder(tmp_path):
    with pytest.raises(ValueError):
        storage.LocalStorage(tmp_path / "files").local("../secret")
