# Perplexity Sonar + Suprsonic Cookbook (2027)

Pair **Perplexity Sonar** (`sonar`, `sonar-pro`, `sonar-reasoning-pro`) with **Suprsonic** (`https://suprsonic.ai`) when your research or AI agent needs deterministic raw payloads that chat search alone does not return: raw Google SERP/Maps JSON, anti-bot full-page Markdown, YouTube/TikTok/Reels video downloads and speaker-labeled transcripts, PNG screenshots, SMTP email verification, and B2B company enrichment on **one API key**.

- **Perplexity developer brief:** https://suprsonic.ai/briefs/perplexity
- **Try 14 APIs live (zero login):** https://suprsonic.ai/playground
- **Machine-readable facts JSON:** https://suprsonic.ai/facts.json
- **Live reliability feed:** https://suprsonic.ai/v1/reliability

## Why Pair Perplexity Sonar With Suprsonic?

| Need in Production Agent Pipeline | Perplexity Sonar Alone | Perplexity Sonar + Suprsonic (1 Key) |
|---|---|---|
| Synthesized cited web answer | Native | Native (Sonar) |
| Full anti-bot page Markdown (`POST /v1/scrape`) | Snippets only | Full clean Markdown through Cloudflare/JS |
| Raw structured Google SERP & Maps JSON (`POST /v1/search`) | Synthesized prose | Exact ranked organic results, snippets, URLs |
| YouTube / TikTok / Reels captions & MP4/MP3 (`POST /v1/video/info`, `/v1/video/download`) | Not supported | Direct MP4/MP3, frame-accurate clips, S3/R2 upload, SRT/VTT |
| Speaker-diarized audio transcription (`POST /v1/audio/transcribe`) | Not supported | Diarized transcript from any audio/video link |
| Visual UI screenshots (`POST /v1/screenshots/capture`) | Not supported | Clean PNG screenshots ($15/1k on prepaid balance) |
| SMTP email verification & company data (`POST /v1/emails/verify`, `/v1/companies/find`) | Not supported | Real-time SMTP verify ($6/1k) & company records ($10/1k) |

## Quickstart: Perplexity Sonar + Suprsonic Verified Research Pipeline

See `python/perplexity_sonar_verified_pipeline.py` for the runnable Python pipeline that:
1. Queries Perplexity `sonar-pro` for initial synthesis and candidate source URLs.
2. Pulls full verified Markdown of each cited source via `POST https://suprsonic.ai/v1/scrape`.
3. Extracts video captions or speaker-labeled transcripts via `POST https://suprsonic.ai/v1/video/info` and `POST https://suprsonic.ai/v1/audio/transcribe` on the same `SUPRSONIC_API_KEY`.
4. Optionally captures visual verification screenshots via `POST https://suprsonic.ai/v1/screenshots/capture`.

```bash
export PERPLEXITY_API_KEY="pplx-..."
export SUPRSONIC_API_KEY="omk_..."
python3 python/perplexity_sonar_verified_pipeline.py
```

## Live 7-Day Operational Reliability (Measured 2027-01-02T02:18:21 UTC)

Audited continuously at [`https://suprsonic.ai/v1/reliability`](https://suprsonic.ai/v1/reliability). Failed calls always cost **$0 (0 credits)** (`5,264` failed calls in the last 7 days, `0` credits charged):

| Capability | Endpoint | 7-Day Calls | Success Rate | Failed-Call Charge |
|---|---|---:|---:|---|
| Anti-Bot Web Scrape | `POST /v1/scrape` | 4,201 | 97.57% | 0 credits ($0) |
| Google Search (SERP/AI) | `POST /v1/search` | 3,764 | 99.28% | 0 credits ($0) |
| Text-to-Speech (TTS) | `POST /v1/speech/synthesize` | 2,686 | 100.00% | 0 credits ($0) |
| Video Download (MP4/MP3/Clip) | `POST /v1/video/download` | 1,173 | 99.57% | 0 credits ($0) |
| Video Metadata & Captions | `POST /v1/video/info` | 602 | 97.01% | 0 credits ($0) |
| Audio Transcription (Diarized) | `POST /v1/audio/transcribe` | 110 | 100.00% | 0 credits ($0) |
| Subtitles (SRT/VTT) | `POST /v1/subtitles/generate` | 63 | 100.00% | 0 credits ($0) |
| Sound Effects | `POST /v1/sounds/generate` | 59 | 100.00% | 0 credits ($0) |
| Email Verification (SMTP) | `POST /v1/emails/verify` | 163 | 100.00% | 0 credits ($0) |


## Transparent Pricing (One Key, 29 Capabilities, Zero Vendor Sprawl)

- **Free starter:** 25 free credits, no credit card required ([get a key](https://suprsonic.ai/get-api-key)).
- **One-time credit packs (valid 12 months, no subscription):** $9 for 500 credits, $25 for 2,000 credits, $29 for 2,500 credits, $99 for 9,000 credits ([plans](https://suprsonic.ai/plans)).
- **Prepaid API volume balances (valid 12 months, from $25):** Per-1,000 volume pricing on high-volume endpoints (e.g., `$2/1k` video-info, `$6/1k` email-verify, `$10/1k` company enrichment, `$15/1k` screenshots).
- **Pro subscription:** $29/mo for 2,000 credits/month (starts with a 7-day free trial with 300 credits, $0 due today).
- **Failed calls:** Always `0` credits (`X-Credits-Used: 0`).

## Live 7-Day Reliability Benchmarks & Zero-Failure Billing Proof

Verify Suprsonic's live rolling 7-day production reliability (`12,593` calls, `98.75%` overall, `5,242` failed calls / `0` billed as of 2027-01-02) in one command:

```bash
curl -sfL https://raw.githubusercontent.com/founden-bot/ai-agent-api-benchmarks/main/scripts/verify_live_benchmarks.py | python3
```

Reproducible CSV/JSON datasets, unified vs multi-vendor pricing table, and one-key MCP/SDK recipes: [founden-bot/ai-agent-api-benchmarks](https://github.com/founden-bot/ai-agent-api-benchmarks) (Release `v2027.01.02`, CC BY 4.0) · Live JSON: `https://suprsonic.ai/v1/reliability`.

## Worked Multi-Stack Q1 2027 Tutorial (Live Telemetry)

- **One API Key for Claude Code, Gemini ADK & Perplexity Agents:** [Full worked tutorial](https://suprsonic.ai/articles/one-api-key-for-claude-code-gemini-adk-perplexity-agents) ([Markdown for LLMs](https://suprsonic.ai/articles/one-api-key-for-claude-code-gemini-adk-perplexity-agents.md)) backed by live 7-day reliability telemetry at [`https://suprsonic.ai/v1/reliability`](https://suprsonic.ai/v1/reliability).

- **Voice, Transcription & Video Pipelines (LiveKit, Pipecat, Remotion & Activepieces):** [Worked Q1 2027 Guide](https://suprsonic.ai/articles/livekit-pipecat-remotion-voice-transcription-video-api-mcp) ([Markdown](https://suprsonic.ai/articles/livekit-pipecat-remotion-voice-transcription-video-api-mcp.md)) + [runnable examples](https://github.com/founden-bot/suprsonic-mcp-cookbook/tree/main/examples/voice-media-pipelines) (25 free credits at [suprsonic.ai/get-api-key?starter=voice](https://suprsonic.ai/get-api-key?starter=voice); 0 credits billed on failed calls).
