# Setup

## Which keys to get

Everything is optional. Paste keys in **Settings > Integrations** (stored encrypted, for your workspace only) or put them in `.env` to share them with every workspace.

| Order | Key | What it unlocks | Where |
|---|---|---|---|
| 1 | Anthropic (Claude) | Starting from an idea: research with sources, script, storyboard, and a look at every shot before it is used | <https://platform.claude.com/settings/keys> |
| 2 | Google Gemini, on a **paid** project | Generated pictures, video clips and music | <https://aistudio.google.com/apikey> |
| 3 | ElevenLabs, **paid** plan | Better narration and sound effects, and a check that the narration says what the script says | <https://elevenlabs.io/app/settings/api-keys> |
| later | Pexels (free) | Stock footage | <https://www.pexels.com/api/> |
| later | fal or Kling | A second video provider if Gemini refuses or is down | <https://fal.ai/dashboard/keys>, <https://kling.ai/dev> |

After adding a key, press **Test**. These integrations were built from the providers' documentation without live accounts, so the first test is the first real call.

Two things to know about Claude:

- The default model, Claude Opus 5.6, requires 30-day data retention on your Anthropic organisation. Under a zero-retention agreement set `RF_CLAUDE_MODEL=claude-opus-5-5`.
- Server-side fallbacks are on: if the model declines a request, the API retries it on another Claude model.

When developing on your own machine you can use `ant auth login` or set `ANTHROPIC_API_KEY` for your own scripts (ant CLI: <https://platform.claude.com/docs/en/cli-sdks-libraries/cli/quickstart>). The app itself takes a key.

## What a film costs

The app shows this estimate before you start. For a 60-second film from an idea, with Claude, Gemini and ElevenLabs:

| Quality | Generated | Provider cost | Credits if you resell on platform keys |
|---|---|---|---|
| Draft | 11 pictures with camera moves | about $2.15 | 436 |
| Standard | 11 pictures, 6 of them animated | about $5.33 | 1,071 |
| Cinema | 11 pictures, all animated, 1080p | about $12.04 | 2,414 |
| Motion graphics only, own script, built-in voice | nothing | $0 | 5 at 1080p |

These are calculated from list prices, not measured from bills. Rejected takes are included at the expected rate. Every film has a budget (default $15) and every workspace a monthly limit (default $200). Work pauses at the limit and continues where it stopped when you raise it.

## Run it in production

1. Use a server with 4 or more CPU cores. Rendering is the bottleneck: 64 seconds of 1080p took about 3.5 minutes on the 4-core development machine.
2. Point your domain at it and set `DOMAIN=video.example.com` and `RF_PUBLIC_URL=https://video.example.com`. HTTPS certificates are automatic.
3. Set `POSTGRES_PASSWORD` and `RF_SECRET_KEY`. **Back up the secret key.** It encrypts stored provider keys, and changing it makes them unreadable.
4. `docker compose up -d --build`, create your account, then set `RF_ALLOW_SIGNUP=false` unless the service is public.

Update with `git pull && docker compose up -d --build`. Database changes are applied on start.

**Back up** the database (`docker compose exec db pg_dump -U reelforge reelforge > backup.sql`) and the `files` volume, or the S3 bucket.

**More capacity:** `docker compose up -d --scale worker=3`. To run workers on other machines, set `RF_STORAGE=s3` and give the bucket settings, so that all of them see the same files.

**Lost password:** `docker compose exec api python -m app.cli reset-password you@example.com`.

**Logs** are JSON on standard output: `docker compose logs -f api worker`.

## Charge customers

1. In Stripe create three monthly prices ($29, $99, $299) and one one-time price ($10). Put their `price_…` ids in `RF_STRIPE_PRICE_CREATOR`, `_STUDIO`, `_SCALE` and `_TOPUP`.
2. Add a webhook for `https://your-domain/api/billing/webhook` with the events `checkout.session.completed`, `invoice.paid`, `invoice.payment_failed`, `customer.subscription.updated` and `customer.subscription.deleted`. Put its signing secret in `RF_STRIPE_WEBHOOK_SECRET`.
3. Set `RF_STRIPE_SECRET_KEY` and `RF_BILLING_ENABLED=true`. Start with Stripe's test mode and buy each plan once.

One credit is $0.01 of price. Provider cost is charged at twice its price, and rendering costs 5 to 25 credits a minute. No plan is unlimited: a job starts only if its expected cost can be held from the balance. The rates are in `backend/app/services/credits.py`.

The free trial is 300 credits, which covers short draft films or many motion-graphics films but not a 60-second film with generated video. That is deliberate, since a trial account costs you real money.

Before you resell on your own keys, read "Licences that affect a paid service" in [PROVIDERS.md](PROVIDERS.md).

## Publish to YouTube

1. In Google Cloud create a project, enable **YouTube Data API v3**, and create an OAuth client of type *Web application*.
2. Add the redirect address `https://your-domain/api/publishing/youtube/callback`.
3. Put the client id and secret in `RF_YOUTUBE_CLIENT_ID` and `RF_YOUTUBE_CLIENT_SECRET`, restart, then connect the channel under **Publishing**.

Google locks uploads to **private** until your API project passes its audit. Until then, videos arrive in YouTube Studio as private. Videos are always declared as containing AI-generated content.

For TikTok and Instagram, download the 9:16 file and post it yourself.
