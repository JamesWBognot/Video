# Architecture

```mermaid
flowchart LR
  B[Browser] --> C[Caddy]
  C -->|/| W[Next.js]
  C -->|/api| A[FastAPI]
  A --> P[(PostgreSQL: data and job queue)]
  K[Workers] --> P
  A --> S[(Files: disk or S3)]
  K --> S
  K --> X[AI providers]
  K --> F[FFmpeg and Skia]
  T[Stripe] -->|webhooks| A
```

| Folder | Holds |
|---|---|
| `backend/app/api` | HTTP routes. Every row is looked up through the signed-in workspace |
| `backend/app/pipeline` | The eight stages. `director.py` alone decides what happens next |
| `backend/app/providers` | One file per provider, behind the interfaces in `base.py`. `registry.py` sets the order they are tried |
| `backend/app/render` | Motion graphics, captions, timeline maths, FFmpeg, measurement of finished files |
| `backend/app/services` | Projects and estimates, credits, channels |
| `backend/app/queue.py`, `worker.py` | Background jobs |
| `frontend/src/components/workspace` | Player, timeline, inspector and panels |

## The stages

| Stage | What happens | When something goes wrong |
|---|---|---|
| Research | Claude searches the web. A fact is kept only if its address is among the pages the search really returned | A fact without a source is dropped |
| Script | Written from the kept facts, then reviewed for unsupported claims and pacing | One rewrite. Optional stop for your review |
| Storyboard | Each line gets a picture type, camera move, style and recurring subjects | Kinds of picture you have no provider for become motion graphics |
| Audio | Narration, then score and effects | Retried with growing delays |
| Assets | A still for each scene, then clips animated from it. Claude looks at each take | A poor take is regenerated with the reviewer's note. Refused clips fall back to the still, then to motion graphics |
| Edit | Cut, transitions, captions, grade, mix to -14 LUFS | Only changed shots are drawn again |
| QA | Size, frame rate, sync, loudness, black or frozen parts, captions against script, narration as heard, editorial review | Faulty scenes are regenerated once. Checks that need a missing provider are shown as "not run", never as passed |
| Export | MP4, SRT, poster, credits for licensed pictures | |

Narration comes before pictures so that every scene is cut to the real voice, and no generated second is paid for and thrown away.

## Decisions

**PostgreSQL as the queue, not Redis and Celery.** A job is added in the same transaction as the change that caused it, so a crash cannot lose one or run it for a change that never happened. It is also one service fewer. Workers claim rows with `SKIP LOCKED` and renew a lease. If a worker dies, the lease ends and another continues. Jobs here take seconds to minutes, far below the rate where this would be a limit. There are two lanes: `generate` mostly waits on providers and runs six at once, while `render` uses the CPU and runs one at a time per worker.

**Provider tasks survive restarts.** The provider's task id is saved as soon as a clip is submitted, so a restarted worker collects the clip rather than paying for it twice.

**Money is reserved first.** Before a paid call its cost is checked against the film's budget and the month's limit. Credits are held at the start and settled to actual use at the end. Usage rows record provider, model, units and cost.

**Motion graphics are drawn here**, with Skia, frame by frame. Text stays sharp and correct, costs nothing, and gives every film a fallback when footage is unavailable.

**The timeline has one source of truth.** `render/timeline.py` computes scene times for the player, the captions and the final file, so they cannot disagree.

## Security

- Passwords use Argon2id. Sessions are random tokens stored hashed, in HttpOnly, SameSite cookies. Sign-in is throttled.
- Requests that change anything must come from the site's own origin.
- Provider keys and YouTube tokens are encrypted with a key derived from `RF_SECRET_KEY`. The API never returns them, and they are removed from logs and errors.
- Credits are granted only by Stripe webhooks with a valid signature, once per event.
- Nothing is published without approval unless a channel's owner turns approval off, and never after a failed check.
- Text from the web is passed to Claude as material, not instructions, and is escaped wherever it reaches FFmpeg or the page.

## Adding a provider

Write a class with the methods of the matching interface in `providers/base.py`, add it to `INFO`, `CLASSES` and `ORDER` in `registry.py`, add its key to `config.py`, and add a contract test. The pipeline and the settings page need no change.
