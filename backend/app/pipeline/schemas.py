"""Data shapes: what a user can ask for, and what the reasoning model must return."""
from typing import Literal

from pydantic import BaseModel, Field

Aspect = Literal["9:16", "16:9", "1:1"]
Resolution = Literal["720p", "1080p", "1440p", "2160p"]
Style = Literal["cinematic", "documentary", "educational", "explainer", "storytelling", "entertainment", "advert"]
Transition = Literal["cut", "fade", "dip_black", "flash", "slide_left", "slide_up", "zoom", "blur", "wipe", "circle"]
Mood = Literal["cinematic", "tense", "uplifting", "calm", "energetic"]
ThemeName = Literal["velocity", "midnight", "archive", "neon", "terra", "clean"]
Camera = Literal["push_in", "pull_out", "pan_left", "pan_right", "tilt_up", "tilt_down"]
Template = Literal["title", "statement", "stat", "timeline", "compare", "list", "quote"]


class ProjectSettings(BaseModel):
    source: Literal["idea", "script"] = "idea"
    platform: Literal["tiktok", "reels", "shorts", "youtube", "other"] = "shorts"
    aspect: Aspect = "9:16"
    resolution: Resolution = "1080p"
    seconds: int = Field(60, ge=10, le=600)
    style: Style = "cinematic"
    tone: str = Field("confident, vivid", max_length=120)
    audience: str = Field("curious general audience", max_length=200)
    look: str = Field("", max_length=600)  # free-text art direction
    theme: ThemeName | Literal["auto"] = "auto"
    voice_provider: str | None = Field(None, max_length=40)
    voice_id: str | None = Field(None, max_length=80)
    voice_speed: float = Field(1.0, ge=0.7, le=1.3)
    music: bool = True
    music_mood: Mood | Literal["auto"] = "auto"
    music_provider: str | None = Field(None, max_length=40)
    captions: bool = True
    caption_style: Literal["bold", "clean", "boxed"] = "bold"
    quality: Literal["draft", "standard", "cinema"] = "standard"
    # auto lets the storyboard decide; the others force one kind of picture.
    visual_mix: Literal["auto", "video", "stills", "stock", "motion"] = "auto"
    video_provider: str | None = Field(None, max_length=40)
    image_provider: str | None = Field(None, max_length=40)
    review_script: bool = False
    review_storyboard: bool = False


class EditSettings(BaseModel):
    music_db: float = Field(-17, ge=-40, le=0)
    sfx_db: float = Field(0, ge=-30, le=12)
    captions: bool = True
    caption_style: Literal["bold", "clean", "boxed"] = "bold"
    theme: ThemeName = "midnight"
    grade: Literal["none", "cinematic", "vintage", "vivid", "mono"] = "cinematic"
    grain: float = Field(4, ge=0, le=12)
    music: bool = True


# ---- model outputs ----------------------------------------------------------------------------------------------
class Fact(BaseModel):
    claim: str = Field(description="One specific, checkable statement")
    source_url: str = Field(description="URL of a page returned by the search that supports it, copied exactly")
    confidence: Literal["high", "medium", "low"]


class ResearchBrief(BaseModel):
    summary: str
    facts: list[Fact]
    angles: list[str] = Field(description="Three to five distinct story angles")
    hooks: list[str] = Field(description="Three to five opening lines that earn the next five seconds")
    cautions: list[str] = Field(description="Disputed points, common myths or anything to avoid claiming")


class ScriptBeat(BaseModel):
    narration: str = Field(description="Exactly what the narrator says in this beat, one to three sentences")
    purpose: Literal["hook", "setup", "development", "turn", "payoff", "close"]
    fact_numbers: list[int] = Field(description="Numbers of the research facts this beat relies on; empty if none")


class Script(BaseModel):
    title: str = Field(description="Publishable title, at most 70 characters")
    description: str = Field(description="Two or three sentences for the video description")
    tags: list[str]
    beats: list[ScriptBeat]


class ScriptReview(BaseModel):
    unsupported_claims: list[str] = Field(description="Factual statements in the narration that the numbered facts do not support")
    pacing_problems: list[str]
    hook_score: int = Field(description="1 to 10")
    revised: Script | None = Field(description="A corrected script if anything needs fixing, otherwise null")


class MotionItem(BaseModel):
    value: str = Field(description="Year or number, or an empty string")
    label: str


class MotionSpec(BaseModel):
    template: Template
    headline: str
    kicker: str
    sub: str
    emphasis: str = Field(description="One or two words of the headline to colour, or empty")
    value: str = Field(description="stat only: the figure, e.g. 1.80 or 120,000")
    unit: str
    label: str = Field(description="stat only: what the figure means")
    items: list[MotionItem] = Field(description="timeline, compare and list only: two to five entries")


class CastMember(BaseModel):
    id: str = Field(description="Short lowercase id, e.g. driver or red_car")
    description: str = Field(description="Fixed visual description, complete enough to redraw it identically")


class StyleBible(BaseModel):
    look: str = Field(description="One paragraph: medium, lens, light, colour, texture, era. Appended to every prompt.")
    theme: ThemeName
    music_mood: Mood
    music_prompt: str
    grade: Literal["none", "cinematic", "vintage", "vivid", "mono"]
    cast: list[CastMember] = Field(description="Recurring people, objects or places that must stay consistent. At most three.")


class BoardScene(BaseModel):
    narration: str = Field(description="The exact words spoken over this scene")
    visual_kind: Literal["video", "image", "stock", "motion"]
    visual_prompt: str = Field(description="video/image: subject, action, setting, framing, light. stock: 2-5 word search query. motion: empty.")
    cast_ids: list[str]
    camera: Camera
    motion: MotionSpec | None
    overlay: str = Field(description="Optional on-screen label over footage, 'MAIN | detail', at most 28 characters in MAIN; else empty")
    sfx: str = Field(description="Short sound description, or empty. Use on at most half the scenes.")
    transition: Transition
    pause_after: float = Field(description="Seconds of air after the line, 0.1 to 1.2")


class Storyboard(BaseModel):
    style: StyleBible
    scenes: list[BoardScene]


class TakeReview(BaseModel):
    score: int = Field(description="1 to 10 for how well this take would serve the finished film")
    matches_brief: bool
    severe_defects: list[str] = Field(description="Warped anatomy, garbled text, broken physics, wrong subject. Empty if none.")
    suggestion: str = Field(description="One sentence to add to the prompt to fix it, or empty")


class FilmNote(BaseModel):
    scene_number: int
    problem: str
    severity: Literal["regenerate", "minor"]
    direction: str = Field(description="What the replacement picture should show")


class FilmReview(BaseModel):
    overall_score: int = Field(description="1 to 10 against professional work for this platform")
    notes: list[FilmNote]
    summary: str


class TopicIdea(BaseModel):
    title: str
    angle: str


class TopicIdeas(BaseModel):
    topics: list[TopicIdea]
