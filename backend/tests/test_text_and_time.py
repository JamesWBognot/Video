import re
from datetime import UTC, datetime

import pytest

from app.models import Channel, Scene
from app.pipeline import shooting_script
from app.render import captions, timeline
from app.render.motion import Ctx, spoken
from app.services.channels import next_slot

WORDS = [{"w": w, "s": i * 0.4, "e": i * 0.4 + 0.35} for i, w in enumerate("In 1950 the first race began. Then everything changed, forever, for everyone.".split())]


def test_directed_script():
    s = shooting_script.parse("# Title: Speed\n\n@stat value=1.80 | unit=seconds | label=Pit stop | transition=zoom\nVery fast.\n\n@image a red car in rain | camera=pan_left\nLook.\n\n"
                              "@compare headline=Titles | items=Hamilton: 7; Fangio: 5\nMore.")
    assert s["title"] == "Speed"
    stat, image, compare = s["scenes"]
    assert stat["motion"]["value"] == "1.80" and stat["transition"] == "zoom"
    assert image["visual_kind"] == "image" and "red car" in image["visual_prompt"]
    assert [i["value"] for i in compare["motion"]["items"]] == ["7", "5"]


def test_unknown_direction_is_explained():
    with pytest.raises(shooting_script.ScriptError, match="@explode"):
        shooting_script.parse("@explode now\nHello.")


@pytest.mark.parametrize(("text", "template"), [
    ("In 1950 it began. In 1978 it flew.", "timeline"), ("In 1978 it won 6 races.", "stat"), ("In 1978 it won.", "statement"), ("Just words here.", "statement")])
def test_automatic_design(text, template):
    assert shooting_script.auto_motion(text, False)["template"] == template


def test_no_narration_is_lost():
    text = "One sentence here. " * 30
    got = " ".join(s["narration"] for s in shooting_script.parse(text)["scenes"])
    assert got.split() == text.split()


def test_captions_cover_every_word_without_overlap():
    srt = captions.srt(WORDS, 6)
    body = " ".join(x for x in srt.splitlines() if x and not x.isdigit() and "-->" not in x)
    assert body.split() == [w["w"] for w in WORDS]
    t = [int(h) * 3600 + int(m) * 60 + int(s) + int(ms) / 1000 for h, m, s, ms in re.findall(r"(\d+):(\d+):(\d+),(\d+)", srt)]
    assert t == sorted(t) and t[-1] <= 6


def test_caption_text_cannot_inject_style_tags():
    assert "\\pos" not in captions.ass([{"w": "{\\pos(0,0)}x", "s": 0, "e": 1}], 2, 1080, 1920, "#FF0000")


def test_timeline_is_contiguous():
    scenes = [Scene(id=str(i), idx=i, narration="x", voice_seconds=2.0 + i, words=[{"w": "x", "s": 0.1, "e": 1.0}], transition=t, lead=0.12, pause_after=0.3, clip_in=0) for i, t in enumerate(("fade", "cut", "zoom"))]
    cut = timeline.build(scenes)
    for a, b in zip(cut.shots, cut.shots[1:], strict=False):
        assert b.start == pytest.approx(a.start + a.seconds)
        assert b.voice_at >= b.start
    assert cut.total == pytest.approx(sum(s.seconds for s in cut.shots))


def test_figures_are_cued_to_the_spoken_word():
    assert spoken(67) == "sixtyseven"
    k = Ctx(None, 1080, 1920, 0, 5, None, [{"w": "takes", "s": 1.0, "e": 1.2}, {"w": "five", "s": 1.4, "e": 1.8}])
    assert k.cue("5", 0.25) == pytest.approx(1.28)
    assert k.cue("9", 0.25) == 0.25


@pytest.mark.parametrize(("after", "want"), [
    (datetime(2026, 12, 21, 12, tzinfo=UTC), datetime(2026, 12, 21, 17, tzinfo=UTC)),  # Monday, winter time
    (datetime(2026, 12, 21, 17, tzinfo=UTC), datetime(2026, 12, 23, 17, tzinfo=UTC)),  # strictly after
    (datetime(2026, 3, 27, 18, tzinfo=UTC), datetime(2026, 3, 30, 16, tzinfo=UTC)),  # the clocks went forward: 17:00 BST is 16:00 UTC
])
def test_schedule_follows_local_time(after, want):
    ch = Channel(weekdays=[0, 2, 4], publish_time="17:00", timezone="Europe/London")
    assert next_slot(ch, after) == want


@pytest.mark.parametrize("line", ["@title headline=A | transition=explode", "@image x | camera=spin", "@title headline=A | pause=soon", "@title headline=A | wat=1", "@title headline"])
def test_script_mistakes_are_caught_before_rendering(line):
    with pytest.raises(shooting_script.ScriptError):
        shooting_script.parse(f"{line}\nHello.")
