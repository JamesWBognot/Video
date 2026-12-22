import json

import httpx
import respx

from app.publish import youtube


def test_interrupted_upload_continues_instead_of_duplicating(tmp_path, monkeypatch):
    monkeypatch.setattr(youtube, "CHUNK", 10)
    film = tmp_path / "f.mp4"
    film.write_bytes(b"0123456789abcdefghijKLMNO")
    saved = {}
    up = "https://www.googleapis.com/upload/session-1"
    with respx.mock as m:
        create = m.post(url__startswith="https://www.googleapis.com/upload/youtube/v3/videos").respond(200, headers={"location": up})
        put = m.put(up).mock(side_effect=[httpx.Response(308, headers={"range": "bytes=0-9"}), httpx.Response(503)])
        args = dict(title="A <b>", description="d", tags=["f1"], privacy="private", save=saved.update)
        try:
            youtube.upload({"access_token": "t"}, film, state=None, **args)
        except Exception as e:
            assert getattr(e, "retryable", False)
        assert saved == {"url": up}
        put.mock(side_effect=[httpx.Response(308, headers={"range": "bytes=0-9"}), httpx.Response(308, headers={"range": "bytes=0-19"}), httpx.Response(200, json={"id": "vid"})])
        assert youtube.upload({"access_token": "t"}, film, state=saved, **args) == "vid"
        assert create.call_count == 1
        assert [c.request.headers["content-range"] for c in put.calls][-3:] == ["bytes */25", "bytes 10-19/25", "bytes 20-24/25"]
        body = json.loads(create.calls[0].request.content)
        assert body["status"]["containsSyntheticMedia"] is True and body["snippet"]["title"] == "A b"
