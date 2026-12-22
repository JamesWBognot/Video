# Reelforge

Turn an idea into a finished, publishable video: research, script, storyboard, footage, narration, music, editing, quality checks and export, with a person approving anything that goes public.

"Reelforge" is a working name. Change it in `frontend/src/components/logo.tsx`, the page metadata in `frontend/src/app/layout.tsx` and the API title in `backend/app/main.py`.

## Start it

You need Docker, about 4 GB of memory and 6 GB of disk.

```bash
cp .env.example .env
# fill in POSTGRES_PASSWORD and RF_SECRET_KEY (the file says how to generate them)
docker compose up -d --build
```

Open <http://localhost>, create an account and press **New video**. The first start downloads the built-in voice (350 MB).

With no API keys you can already paste a script under **My script** and get a narrated, captioned, scored motion-graphics film. [`examples/formula-1.txt`](examples/formula-1.txt) is a complete one. Add keys in **Settings > Integrations** to start from just an idea and to use generated footage. [docs/SETUP.md](docs/SETUP.md) lists which keys to get, what each unlocks and what a film costs.

## What works, and how it was checked

| Area | State | Checked by |
|---|---|---|
| Script to finished film with built-in voice, score, motion graphics, captions | Working | Real films produced through the app, and again inside Docker |
| Editor: rewrite a line, change a graphic, reorder, pauses, themes, re-render only what changed | Working | Driven in Chrome |
| 9:16, 16:9, 1:1, 4:5; 720p to 4K; MP4, SRT, poster, project bundle | Working | 9:16, 16:9 and 1:1 at 720p and 1080p rendered. 4K and 4:5 use the same code and were not rendered |
| Accounts, isolation between workspaces, encrypted keys, budgets, credits | Working | Automated tests |
| Idea to film: sourced research, script, storyboard, take review, retries, budget pause | Working against stand-ins | Automated test of the whole pipeline with fake Claude and Gemini replies |
| Claude, Gemini, ElevenLabs, Kling, fal, Pexels, Wikimedia adapters | **Not yet run with live accounts** | Contract tests against each provider's published API |
| Stripe subscriptions and top-ups | **Not yet run with a live account** | Signature, replay and credit tests with constructed events |
| Channels: weekly schedule, topic ideas, approval queue | Working against stand-ins | Automated tests |
| YouTube upload | **Not yet run with a live account** | Contract test, including resuming an interrupted upload |
| S3 storage | Working against a local S3 server | Automated test |
| TikTok and Instagram publishing, email verification, password reset by email, team members | Not built | See the [roadmap](docs/ROADMAP.md) |

**Settings > Integrations > Test** makes one small real call for each key and shows the provider's own answer. Do that first for every key you add.

## Develop

```bash
# PostgreSQL 16+, ffmpeg 6+, libegl1 libgl1 libgles2, uv, Node 24, pnpm
createuser reelforge --pwprompt --createdb   # password: reelforge
createdb -O reelforge reelforge && createdb -O reelforge reelforge_test

cd backend
uv sync
uv run alembic upgrade head
uv run python -m app.cli setup-voice
uv run uvicorn app.main:app --reload       # terminal 1
uv run python -m app.worker                # terminal 2

cd frontend
pnpm install && pnpm dev                   # terminal 3, http://localhost:3000
```

```bash
cd backend && uv run pytest && uv run ruff check .
cd frontend && pnpm typecheck && pnpm build
```

## Documentation

- [Setup](docs/SETUP.md): keys, costs, billing, YouTube, running it in production
- [Architecture](docs/ARCHITECTURE.md): how it fits together and why
- [Providers](docs/PROVIDERS.md): comparison, prices, limits, licences, sources
- [Roadmap](docs/ROADMAP.md): known limits and what comes next
