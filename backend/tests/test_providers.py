"""Contract tests: each adapter against the request and response shapes in the provider's published API reference.

They prove the adapter sends what the documentation asks for and understands what it returns. They do not prove that
an account, a quota or a model is available; Settings > Integrations > Test does that with a real call.
"""
import base64
import json

import anthropic
import httpx
import httpx2
import pytest
import respx
from PIL import Image
from pydantic import BaseModel

from app.providers.base import AuthError, BadRequest, ContentRejected, TransientError, VideoRequest
from app.providers.claude import Claude
from app.providers.elevenlabs import ElevenLabs
from app.providers.fal import Fal
from app.providers.gemini import Gemini
from app.providers.kling import Kling
from app.providers.stock import Pexels, Wikimedia

MP4 = b"\0\0\0\x18ftypmp42" + b"0" * 100
B64 = base64.b64encode(MP4).decode()


@pytest.fixture
def web():
    with respx.mock(assert_all_called=False) as m:
        yield m


@pytest.fixture
def frame(tmp_path):
    p = tmp_path / "frame.png"
    Image.new("RGB", (64, 64), "red").save(p)
    return p


def sent(route, i=-1) -> dict:
    return json.loads(route.calls[i].request.content)


# ---- Claude -----------------------------------------------------------------------------------------------------------
def sse(content: list[dict], stop="end_turn", usage=None) -> httpx2.Response:
    ev = [("message_start", {"message": {"id": "msg_1", "type": "message", "role": "assistant", "model": "claude-opus-5-6", "content": [], "stop_reason": None, "stop_sequence": None,
                                         "usage": {"input_tokens": 1000, "output_tokens": 1, **(usage or {})}}})]
    for i, b in enumerate(content):
        if b["type"] == "text":
            ev.append(("content_block_start", {"index": i, "content_block": {"type": "text", "text": ""}}))
            ev.append(("content_block_delta", {"index": i, "delta": {"type": "text_delta", "text": b["text"]}}))
            ev += [("content_block_delta", {"index": i, "delta": {"type": "citations_delta", "citation": c}}) for c in b.get("citations", [])]
        else:
            ev.append(("content_block_start", {"index": i, "content_block": b}))
        ev.append(("content_block_stop", {"index": i}))
    ev += [("message_delta", {"delta": {"stop_reason": stop, "stop_sequence": None}, "usage": {"output_tokens": 500, **(usage or {})}}), ("message_stop", {})]
    body = "".join(f"event: {t}\ndata: {json.dumps({'type': t, **d})}\n\n" for t, d in ev)
    return httpx2.Response(200, headers={"content-type": "text/event-stream"}, text=body)


class Answer(BaseModel):
    word: str


def claude(*replies: httpx2.Response) -> tuple[Claude, list]:
    """The adapter on a fake transport (the SDK does not use the httpx that respx patches), and the requests it made."""
    queue, seen = list(replies), []

    def handle(request):
        seen.append(request)
        return queue.pop(0)
    c = Claude("k")
    c.client = anthropic.Anthropic(api_key="k", max_retries=0, http_client=anthropic.DefaultHttpxClient(transport=httpx2.MockTransport(handle)))
    return c, seen


def test_claude_structured_output(frame):
    c, seen = claude(sse([{"type": "text", "text": '{"wo'}], "max_tokens"), sse([{"type": "text", "text": '{"word": "hi"}'}]))
    out = c.structured(system="s", prompt="p", schema=Answer, images=[frame])
    assert out.value.word == "hi"
    assert out.cost.usd == pytest.approx(2 * (1000 * 4 + 500 * 20) / 1e6)  # the discarded answer was billed too
    body = json.loads(seen[-1].content)
    assert body["model"] == "claude-opus-5-6" and body["fallbacks"] == "default"
    assert body["output_config"]["format"]["schema"]["additionalProperties"] is False
    assert "temperature" not in body and body["messages"][0]["content"][0]["type"] == "image"
    assert "server-side-fallback-2026-07-01" in seen[-1].headers["anthropic-beta"]


def test_claude_research_keeps_only_real_sources():
    hit = {"type": "web_search_result", "url": "https://formula1.com/a", "title": "F1", "encrypted_content": "x", "page_age": None}
    cite = {"type": "web_search_result_location", "url": "https://formula1.com/a", "title": "F1", "encrypted_index": "i", "cited_text": "t"}
    c, seen = claude(
        sse([{"type": "server_tool_use", "id": "srvtoolu_1", "name": "web_search", "input": {}}, {"type": "web_search_tool_result", "tool_use_id": "srvtoolu_1", "content": [hit]}], "pause_turn"),
        sse([{"type": "text", "text": "Farina won.", "citations": [cite]}], usage={"server_tool_use": {"web_search_requests": 2, "web_fetch_requests": 0}}))
    out = c.research(system="s", prompt="p")
    assert out.meta["sources"] == {"https://formula1.com/a": "F1"}
    assert "Farina won." in out.value and "formula1.com" in out.value
    assert out.cost.usd > 0.02


@pytest.mark.parametrize(("status", "error"), [(401, AuthError), (400, BadRequest), (529, TransientError), (429, TransientError)])
def test_claude_errors(status, error):
    c, _ = claude(httpx2.Response(status, json={"type": "error", "error": {"type": "x", "message": "m"}}))
    with pytest.raises(error):
        c.structured(system="s", prompt="p", schema=Answer)


def test_claude_refusal():
    c, _ = claude(sse([], "refusal"))
    with pytest.raises(ContentRejected):
        c.structured(system="s", prompt="p", schema=Answer)


# ---- Gemini -----------------------------------------------------------------------------------------------------------
G = "https://generativelanguage.googleapis.com/v1beta"


def test_gemini_video(web, frame, tmp_path):
    r = web.post(f"{G}/interactions").respond(json={"id": "i1", "steps": [{"type": "model_output", "content": [{"type": "video", "uri": f"{G}/files/abc-1:download?alt=media"}]}]})
    web.get(f"{G}/files/abc-1").mock(side_effect=[httpx.Response(200, json={"state": "PROCESSING"}), httpx.Response(200, json={"state": "ACTIVE"})])
    web.get(f"{G}/files/abc-1:download").respond(content=MP4)
    c, req = Gemini("key"), VideoRequest("a car", 5, "9:16", "720p", frame)
    t = c.submit(req, tmp_path)
    assert c.poll(t).state == "pending" and c.poll(t).state == "done"
    out = c.fetch(t, req, tmp_path)
    assert out.path.read_bytes() == MP4 and out.cost.usd == pytest.approx(0.35)
    body = sent(r)
    assert [x["type"] for x in body["input"]] == ["image", "text"]
    assert body["response_format"] == {"type": "video", "delivery": "uri", "duration": "5s", "resolution": "720p", "aspect_ratio": "9:16"}
    assert r.calls[0].request.headers["x-goog-api-key"] == "key"


def test_gemini_image_and_refusal(web, frame, tmp_path):
    ok = {"candidates": [{"content": {"parts": [{"text": "here"}, {"inlineData": {"mimeType": "image/png", "data": base64.b64encode(frame.read_bytes()).decode()}}]}}]}
    r = web.post(url__regex=r".*gemini-3\.1-flash-image:generateContent").mock(side_effect=[httpx.Response(200, json=ok), httpx.Response(200, json={"promptFeedback": {"blockReason": "SAFETY"}})])
    out = Gemini("k").image(prompt="p", aspect="9:16", references=[frame], workdir=tmp_path)
    assert Image.open(out.path).size == (64, 64)
    assert sent(r)["generationConfig"]["responseFormat"]["image"] == {"aspectRatio": "9:16", "imageSize": "2K"}
    with pytest.raises(ContentRejected, match="SAFETY"):
        Gemini("k").image(prompt="p", aspect="9:16", references=[], workdir=tmp_path)


def test_gemini_music(web, tmp_path):
    web.post(url__regex=r".*lyria-3\.5:generateContent").respond(json={"candidates": [{"content": {"parts": [{"inlineData": {"mimeType": "audio/mpeg", "data": B64}}]}}]})
    assert Gemini("k").music(prompt="p", mood="tense", seconds=60, seed=1, workdir=tmp_path).path.read_bytes() == MP4


# ---- Kling ------------------------------------------------------------------------------------------------------------
K = "https://api-singapore.klingai.com"


def test_kling_video(web, frame, tmp_path):
    r = web.post(f"{K}/image-to-video/kling-4.0").respond(json={"code": 0, "data": {"id": "t1", "status": "submitted"}})
    done = {"id": "t1", "status": "succeeded", "outputs": [{"type": "video", "url": "https://cdn.kling.test/v.mp4"}]}
    web.get(f"{K}/tasks", params={"task_ids": "t1"}).mock(side_effect=[httpx.Response(200, json={"code": 0, "data": [{"id": "t1", "status": "processing"}]}), httpx.Response(200, json={"code": 0, "data": [done]})])
    dl = web.get("https://cdn.kling.test/v.mp4").respond(content=MP4)
    c, req = Kling("k"), VideoRequest("p", 5.0, "9:16", "1080p", frame)
    t = c.submit(req, tmp_path)
    assert c.poll(t).state == "pending" and c.poll(t).state == "done"
    assert c.fetch(t, req, tmp_path).cost.usd == pytest.approx(5 * 0.235)
    assert sent(r)["settings"] == {"resolution": "1080p", "duration": 5}
    assert "authorization" not in dl.calls[0].request.headers  # the key is not sent to the file host


@pytest.mark.parametrize(("code", "error"), [(1002, AuthError), (1301, ContentRejected), (1303, TransientError), (1201, BadRequest)])
def test_kling_error_codes(web, tmp_path, code, error):
    web.post(url__startswith=K).respond(json={"code": code, "message": "m"})
    with pytest.raises(error):
        Kling("k").submit(VideoRequest("p", 5, "9:16", "720p"), tmp_path)


# ---- fal --------------------------------------------------------------------------------------------------------------
Q = "https://queue.fal.run"


def test_fal_video_uses_returned_urls(web, frame, tmp_path):
    r = web.post(f"{Q}/kling/v4/image-to-video").respond(json={"request_id": "r1", "status_url": f"{Q}/kling/requests/r1/status", "response_url": f"{Q}/kling/requests/r1"})
    web.get(f"{Q}/kling/requests/r1/status").mock(side_effect=[httpx.Response(202, json={"status": "IN_QUEUE"}), httpx.Response(200, json={"status": "COMPLETED"})])
    web.get(f"{Q}/kling/requests/r1").respond(json={"video": {"url": "https://fal.media/v.mp4"}})
    web.get("https://fal.media/v.mp4").respond(content=MP4)
    c, req = Fal("k"), VideoRequest("p", 6, "9:16", "720p", frame)
    t = c.submit(req, tmp_path)
    assert c.poll(t).state == "pending" and c.poll(t).state == "done"
    assert c.fetch(t, req, tmp_path).cost.usd == pytest.approx(6 * 0.157)
    assert r.calls[0].request.headers["authorization"] == "Key k"
    assert sent(r)["start_image_url"].startswith("data:image/png;base64,")


def test_fal_veo_rounds_up_to_an_allowed_length(web, frame, tmp_path, settings):
    settings(fal_video_model="fal-ai/veo3.1/fast/image-to-video")
    r = web.post(f"{Q}/fal-ai/veo3.1/fast/image-to-video").respond(json={"request_id": "r", "status_url": "s", "response_url": "u"})
    Fal("k").submit(VideoRequest("p", 5, "9:16", "720p", frame), tmp_path)
    assert sent(r)["duration"] == "6s" and sent(r)["generate_audio"] is False


# ---- ElevenLabs -------------------------------------------------------------------------------------------------------
E = "https://api.elevenlabs.io/v1"


def test_elevenlabs_word_timing(web, tmp_path):
    chars = list("Go now.")
    r = web.post(url__startswith=f"{E}/text-to-speech/v1/with-timestamps").respond(json={"audio_base64": B64, "alignment": {
        "characters": chars, "character_start_times_seconds": [i / 10 for i in range(7)], "character_end_times_seconds": [(i + 1) / 10 for i in range(7)]}})
    out = ElevenLabs("k").speak(text="Go now.", voice="v1", speed=1, before="Ready.", after="", workdir=tmp_path)
    assert out.words == [{"w": "Go", "s": 0.0, "e": 0.2}, {"w": "now.", "s": 0.3, "e": 0.7}]
    assert out.cost.usd == pytest.approx(0.0007) and sent(r)["previous_text"] == "Ready."


def test_elevenlabs_music_sfx_transcript(web, tmp_path):
    m = web.post(f"{E}/music").respond(content=MP4)
    s = web.post(f"{E}/sound-generation").respond(content=MP4)
    web.post(f"{E}/speech-to-text").respond(json={"text": "hello"})
    c = ElevenLabs("k")
    c.music(prompt="p", mood="calm", seconds=60, seed=1, workdir=tmp_path)
    f = c.sfx(prompt="whoosh", seconds=1.6, workdir=tmp_path)
    assert (sent(m)["music_length_ms"], sent(m)["model_id"], sent(s)["model_id"]) == (60000, "music_v2_5", "eleven_text_to_sound_v3")
    assert c.transcribe(f.path, 60)[0] == "hello"


# ---- stock ------------------------------------------------------------------------------------------------------------
def test_wikimedia_takes_only_safe_licences(web, tmp_path):
    def page(i, lic, w=3000):
        return {"pageid": i, "index": i, "imageinfo": [{"width": w, "height": 2000, "mime": "image/jpeg", "url": f"https://upload.wikimedia.org/{i}.jpg", "thumburl": f"https://upload.wikimedia.org/t{i}.jpg",
                "descriptionurl": f"https://commons.wikimedia.org/{i}", "extmetadata": {"LicenseShortName": {"value": lic}, "Artist": {"value": "<a>Ann &amp; Bo</a>"}}}]}
    web.get(url__startswith="https://commons.wikimedia.org").respond(json={"query": {"pages": {str(i): page(i, lic) for i, lic in enumerate(("CC BY-SA 4.0", "CC BY-NC 2.0", "GFDL", "CC BY 2.0"), 1)}}})
    web.get(url__startswith="https://upload.wikimedia.org").respond(content=b"jpg")
    out = Wikimedia().find(query="lotus 79", kind="image", aspect="9:16", seconds=3, workdir=tmp_path, skip=set())
    assert out.license["ref"] == "wikimedia:4" and out.license["author"] == "Ann & Bo" and out.license["attribution_required"]
    assert Wikimedia().find(query="q", kind="image", aspect="9:16", seconds=3, workdir=tmp_path, skip={"wikimedia:4"}) is None


def test_pexels_skips_short_clips(web, tmp_path):
    def v(i, d):
        return {"id": i, "duration": d, "url": "u", "user": {"name": "n"}, "video_files": [{"file_type": "video/mp4", "width": 1080, "height": 1920, "link": f"https://v.pexels.test/{i}.mp4"}]}
    web.get("https://api.pexels.com/videos/search").respond(json={"videos": [v(1, 2), v(2, 9)]})
    web.get("https://v.pexels.test/2.mp4").respond(content=MP4)
    assert Pexels("k").find(query="q", kind="video", aspect="9:16", seconds=4, workdir=tmp_path, skip=set()).license["ref"] == "pexels:2"
