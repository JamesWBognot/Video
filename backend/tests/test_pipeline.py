"""The whole pipeline, from an idea to a finished file. The two paid providers are replaced by fakes; everything
else (queue, narration timing, rendering, mixing, checks, exports) is real."""
import os
import subprocess
import tempfile
import time
import zipfile
from io import BytesIO

import numpy as np
import pytest
import soundfile as sf
from PIL import Image

from app import queue
from app.db import session_scope
from app.models import Job, Project, Publication, Scene, now
from app.pipeline import director, finishing, schemas
from app.providers import registry
from app.providers.base import ContentRejected, Cost, MediaResult, ReasoningResult, VideoTask, VoiceResult
from app.providers.local_audio import BuiltinAudio
from app.providers.local_voice import VOICES
from app.render.ffmpeg import probe

LINES = ["Racing began in 1950.", "The Lotus 79 changed the air.", "And it never slowed down."]
MOTION = dict(template="statement", headline="Racing began", kicker="", sub="", emphasis="", value="", unit="", label="", items=[])


class FakeClaude:
    reviews: list

    def structured(self, *, system, prompt, schema, images=None, effort="medium"):
        make = {
            "ResearchBrief": lambda: dict(summary="s", angles=[], hooks=[], cautions=[], facts=[
                dict(claim="First race 1950", source_url="https://real.example/a", confidence="high"), dict(claim="Invented", source_url="https://made-up.example", confidence="high")]),
            "Script": self._script,
            "ScriptReview": lambda: dict(unsupported_claims=[], pacing_problems=[], hook_score=8, revised=None),
            "Storyboard": lambda: dict(
                style=dict(look="film", theme="velocity", music_mood="tense", music_prompt="p", grade="cinematic", cast=[dict(id="car", description="black car")]),
                scenes=[dict(narration=t, visual_kind=k, visual_prompt="a black car", cast_ids=["car"], camera="push_in", motion=MOTION if k == "motion" else None, overlay="LOTUS | 1978" if k == "image" else "",
                             sfx="whoosh" if k == "motion" else "", transition="fade", pause_after=0.2) for t, k in zip(LINES, ("motion", "image", "video"), strict=True)]),
            "TakeReview": lambda: dict(score=self.reviews.pop(0) if self.reviews else 9, matches_brief=True, severe_defects=[], suggestion="closer"),
            "FilmReview": lambda: dict(overall_score=8, notes=[], summary="Solid"),
            "TopicIdeas": lambda: dict(topics=[dict(title="The halo", angle="safety")]),
        }[schema.__name__]
        return ReasoningResult(getattr(schemas, schema.__name__)(**make()), Cost(0.02, 100, "tokens"), "fake")

    def _script(self):
        return dict(title="Seventy Five Years", description="d", tags=["f1"], beats=[dict(narration=t, purpose="development", fact_numbers=[1]) for t in LINES])

    def research(self, *, system, prompt, max_searches=8):
        return ReasoningResult("notes", Cost(0.05, 100, "tokens"), "fake", {"sources": {"https://real.example/a": "A"}})


class FakeGemini:
    id, min_seconds, max_seconds = "gemini", 3, 15
    fail_video = False

    def estimate_image(self):
        return Cost(0.1, 1, "images")

    def image(self, *, prompt, aspect, references, workdir):
        p = workdir / "i.png"
        Image.fromarray(np.random.default_rng(1).integers(0, 255, (96, 54, 3), np.uint8)).resize((1080, 1920)).save(p)
        return MediaResult(p, "image/png", self.estimate_image(), "fake-image")

    def estimate_music(self, seconds):
        return Cost(0.08, 1, "songs")

    def music(self, **kw):
        out = BuiltinAudio().music(**kw)
        out.cost = self.estimate_music(0)
        return out

    def estimate(self, seconds, resolution):
        return Cost(0.07 * seconds, seconds, "s")

    def submit(self, req, workdir):
        if self.fail_video:
            raise ContentRejected("refused")
        return VideoTask("t1", "pending")

    def poll(self, task):
        task.state = "done"
        return task

    def fetch(self, task, req, workdir):
        p = workdir / "v.mp4"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", f"testsrc2=s=720x1280:r=24:d={req.seconds}", "-pix_fmt", "yuv420p", str(p)], check=True)
        return MediaResult(p, "video/mp4", self.estimate(req.seconds, req.resolution), "fake-video")


class FakeVoice(BuiltinAudio):
    def voices(self):
        return VOICES

    def estimate_voice(self, chars):
        return Cost(0, chars, "c")

    def speak(self, *, text, voice, speed, before, after, workdir):
        words = text.split()
        n = len(words) * 0.3
        t = np.arange(int(n * 24000)) / 24000
        sf.write(workdir / "v.wav", 0.3 * np.sin(2 * np.pi * 180 * t) * (np.sin(2 * np.pi * 3 * t) > -0.6), 24000)
        return VoiceResult(workdir / "v.wav", "audio/wav", Cost(0, 1, "c"), "tone", words=[{"w": w, "s": i * 0.3, "e": i * 0.3 + 0.25} for i, w in enumerate(words)])


@pytest.fixture
def studio(client, monkeypatch):
    fakes = {"claude": FakeClaude(), "gemini": FakeGemini(), "builtin": FakeVoice()}
    fakes["claude"].reviews = []
    monkeypatch.setattr(tempfile, "tempdir", "/dev/shm")  # another disk than the data folder, as in Docker
    monkeypatch.setattr(registry, "_client", lambda provider, key: fakes[provider])
    monkeypatch.setattr("app.providers.local_voice.installed", lambda: True)
    monkeypatch.setattr(director.finishing, "assemble", _fast(director.finishing.assemble))
    for p in ("claude", "gemini"):
        client.put(f"/api/integrations/{p}", json={"key": "fake-key-123"})
    client.fakes = fakes
    return client


def _fast(real):
    def run(*a, **k):
        return real(*a, **{**k, "workers": 2})
    return run


def work(limit=60):
    """Run queued jobs here until none are left, as the worker would."""
    for _ in range(limit):
        with session_scope() as db:
            db.query(Job).filter(Job.status == "queued").update({"run_at": now()})
        with session_scope() as db:
            job = queue.claim(db, "generate", "t") or queue.claim(db, "render", "t")
        if not job:
            return
        director.execute(job)
    raise AssertionError("jobs never ran out")


SETTINGS = {"source": "idea", "seconds": 10, "resolution": "720p", "quality": "standard"}


def start(c, **settings):
    r = c.post("/api/projects", json={"prompt": "History of racing", "settings": {**SETTINGS, **settings}})
    assert r.status_code == 201, r.text
    work()
    return r.json()["id"]


def test_idea_to_finished_film(studio, tmp_path):
    studio.fakes["claude"].reviews = [3, 9]  # the first still is judged poor and must be replaced
    pid = start(studio)
    p = studio.get(f"/api/projects/{pid}").json()
    assert (p["status"], p["title"]) == ("complete", "Seventy Five Years"), p["error"]
    assert [f["claim"] for f in p["research"]["facts"]] == ["First race 1950"]  # the fact without a real source is gone
    assert [s["visual_kind"] for s in p["scenes"]] == ["motion", "image", "video"]
    assert sum(1 for a in p["assets"] if a["rejected"]) == 1
    assert p["qa"]["passed"], p["qa"]["findings"]
    master = p["exports"][0]
    film = tmp_path / "f.mp4"
    film.write_bytes(studio.get(f"/api/assets/{master['video_asset_id']}/file").content)
    info = probe(film)
    assert (info.width, info.height) == (720, 1280) and info.seconds == pytest.approx(p["total_seconds"], abs=0.1)
    usage = studio.get("/api/usage").json()
    assert p["spent_usd"] == pytest.approx(sum(x["usd"] for x in usage["providers"]), abs=0.01) and p["spent_usd"] > 0.5
    with session_scope() as db:
        assert float(db.get(Project, pid).reserved_usd) == 0
    # Edit, add a version, take everything home.
    sid = p["scenes"][1]["id"]
    assert studio.patch(f"/api/projects/{pid}/scenes/{sid}", json={"narration": "The Lotus 79 changed everything."}).status_code == 200
    assert studio.post(f"/api/projects/{pid}/publications").status_code == 201
    pub = studio.get("/api/publications").json()["items"][0]
    assert pub["status"] == "awaiting_approval" and pub["stale"]
    work()
    assert studio.post(f"/api/projects/{pid}/rerun", json={"stage": "edit"}).status_code == 200
    work()
    assert studio.post(f"/api/projects/{pid}/exports", json={"aspect": "16:9", "resolution": "720p"}).status_code == 201
    work()
    p = studio.get(f"/api/projects/{pid}").json()
    assert not p["needs_render"] and [e["status"] for e in p["exports"]] == ["ready", "ready"]
    names = zipfile.ZipFile(BytesIO(studio.get(f"/api/projects/{pid}/bundle").content)).namelist()
    assert sum(n.endswith(".mp4") for n in names) == 3 and any(n.endswith("project.json") for n in names)


def test_extra_version_is_marked_when_the_film_changes(studio):
    pid = start(studio, visual_mix="motion")
    studio.post(f"/api/projects/{pid}/exports", json={"aspect": "1:1", "resolution": "720p"})
    work()

    def flags():
        return [e["outdated"] for e in studio.get(f"/api/projects/{pid}").json()["exports"]]
    assert flags() == [False, False]
    studio.post(f"/api/projects/{pid}/rerun", json={"stage": "edit"})
    work()
    assert flags() == [False, True]
    names = zipfile.ZipFile(BytesIO(studio.get(f"/api/projects/{pid}/bundle").content)).namelist()
    assert not any("1x1" in n for n in names)


def test_old_rendered_shots_are_removed(settings, tmp_path):
    settings(data_dir=tmp_path)
    for name, age in (("old", 4 * 86400), ("new", 60)):
        d = tmp_path / "shots" / name
        d.mkdir(parents=True)
        (d / "a.mp4").touch()
        os.utime(d, (time.time() - age,) * 2)
    finishing.drop_old_shots()
    assert [d.name for d in (tmp_path / "shots").iterdir()] == ["new"]


def test_refused_footage_falls_back_to_the_still(studio):
    studio.fakes["gemini"].fail_video = True
    pid = start(studio)
    p = studio.get(f"/api/projects/{pid}").json()
    last = p["scenes"][2]
    assert p["status"] == "complete"
    assert next(a for a in p["assets"] if a["id"] == last["visual_asset_id"])["kind"] == "image"


def test_review_pauses_then_continues(studio):
    pid = start(studio, review_script=True, visual_mix="motion")
    p = studio.get(f"/api/projects/{pid}").json()
    assert (p["status"], p["stage"]) == ("review", "script") and not p["scenes"]
    studio.post(f"/api/projects/{pid}/resume")
    work()
    assert studio.get(f"/api/projects/{pid}").json()["status"] == "complete"


def test_budget_pauses_and_resumes_without_losing_work(studio):
    r = studio.post("/api/projects", json={"prompt": "History of racing", "settings": SETTINGS, "budget_usd": 0.6})
    pid = r.json()["id"]
    work()
    p = studio.get(f"/api/projects/{pid}").json()
    assert p["status"] == "paused" and "budget" in p["error"] and p["spent_usd"] <= 0.6
    assert studio.post(f"/api/projects/{pid}/resume", json={"budget_usd": 5}).status_code == 200
    work()
    assert studio.get(f"/api/projects/{pid}").json()["status"] == "complete"


@pytest.mark.parametrize(("approval", "status"), [(True, "awaiting_approval"), (False, "awaiting_approval")])
def test_channel_makes_a_video_and_asks_first(studio, approval, status):
    """Without a connected account nothing can be auto-approved, whatever the setting."""
    ch = studio.post("/api/channels", json={"name": "Pit Wall", "niche": "Formula 1", "require_approval": approval, "settings": {**SETTINGS, "visual_mix": "motion"}}).json()
    assert studio.post(f"/api/channels/{ch['id']}/produce").status_code == 200
    work()
    c = studio.get(f"/api/channels/{ch['id']}").json()
    assert c["last_error"] is None and c["topics"][0]["title"] == "The halo" and c["topics"][0]["project_id"]
    with session_scope() as db:
        assert db.query(Publication).one().status == status


def test_cancelled_project_stops(studio):
    pid = studio.post("/api/projects", json={"prompt": "History of racing", "settings": SETTINGS}).json()["id"]
    studio.post(f"/api/projects/{pid}/cancel")
    work()
    with session_scope() as db:
        assert db.get(Project, pid).status == "cancelled" and not db.query(Scene).count()
