# Perplexity Sonar + Suprsonic Cookbook

Pair **Perplexity Sonar** (`sonar`, `sonar-pro`, `sonar-reasoning-pro`) with **Suprsonic** deterministic live web data, raw Google SERP/Maps JSON, anti-bot Markdown scraping, YouTube/TikTok transcripts and downloads, website screenshots, and B2B enrichment behind one API key.

- **Perplexity developer brief:** https://suprsonic.ai/briefs/perplexity
- **Try 14 APIs live with zero login:**
  - Google SERP Search: https://suprsonic.ai/apis/search
  - Anti-Bot Scrape to Markdown: https://suprsonic.ai/apis/scrape
  - Website Screenshot: https://suprsonic.ai/apis/screenshot
  - Video Download & Captions: https://suprsonic.ai/apis/video-download | https://suprsonic.ai/apis/video-info | https://suprsonic.ai/apis/subtitle
  - Text-to-Speech: https://suprsonic.ai/apis/tts
  - B2B Company & Email/Phone Verification: https://suprsonic.ai/apis/companies | https://suprsonic.ai/apis/email-verify | https://suprsonic.ai/apis/phone-verify
- **Pricing:** 25 free credits on signup (no card), $9 Starter Pack (500 credits, valid for 12 months), $29/mo Pro (7-day free trial), or $290 Pro Annual Pass (24,000 credits). Failed calls cost 0 credits.

## Why Pair Perplexity Sonar with Suprsonic?

Perplexity Sonar excels at fast cited synthesis, but does not return raw Google SERP rankings, full JS-rendered page Markdown, YouTube/TikTok captions, website screenshots, or verified SMTP work emails. Suprsonic provides that deterministic data layer in one key (or keyless via HTTP 402 x402 / Stripe MPP).

## Examples Included

1. `python/serp_scrape_sonar.py`: Pull raw Google SERP + anti-bot page Markdown via Suprsonic, then synthesize a strictly source-grounded brief with Perplexity Sonar.
2. `python/video_transcript_sonar.py`: Pull YouTube/TikTok captions or Instagram Reels transcripts via Suprsonic, then run structured analysis with Perplexity Sonar.
3. `typescript/enrich_and_research.ts`: Enrich a company domain and tech stack via Suprsonic, then generate an account brief with Perplexity Sonar.

## Quickstart (Python)

```bash
pip install suprsonic openai
export SUPRSONIC_API_KEY="omk_..."
export PERPLEXITY_API_KEY="pplx-..."
python python/serp_scrape_sonar.py "best unified scraping apis 2027"
```

## Quickstart (TypeScript)

```bash
npm install suprsonic openai
export SUPRSONIC_API_KEY="omk_..."
export PERPLEXITY_API_KEY="pplx-..."
npx tsx typescript/enrich_and_research.ts stripe.com
```

## Q1 2027 Live Production Benchmark (Search, Scrape, Enrichment, Speech, Image)

Measured across 100,000+ live production calls (`2026-12-02` to `2027-01-01 UTC`, verifiable live via `curl -s https://suprsonic.ai/api/v1/reliability`; `5,257` failed calls in the last 7 days billed **`$0` / 0 credits**):

| Capability | Endpoint | 30-Day Success | p50 Latency | Credits / Call | Volume Balance Rate |
|---|---|---:|---:|---:|---|
| Google SERP Search | `POST /v1/search` (`serp`) | 99.9% | 1,236 ms | 1 | $3 / 1,000 calls |
| Web Scrape (Markdown) | `POST /v1/scrape` (`fast` / `standard`) | 86.5% / 85.2% | 1,975 ms / 2,047 ms | 1 / 2 | $1 / 1k or $5 / 1k |
| Company Enrichment | `POST /v1/companies/find` | 98.8% | 6,354 ms | 2 | $10 / 1,000 calls |
| Speech (TTS / STT) | `POST /v1/speech/synthesize` / `transcribe` | 97.4% / 96.9% | 3,179 ms / 606 ms | 2 | Credit packs / plans |
| AI Image Generation | `POST /v1/images/generate` | 100.0% | 8,004 ms | 1 to 5 | Credit packs / plans |

- **Copy-paste 5-API starter pipeline (Python & TypeScript):** [suprsonic-mcp-cookbook/starters/q1-2027-five-api-pipeline](https://github.com/founden-bot/suprsonic-mcp-cookbook/tree/main/starters/q1-2027-five-api-pipeline)
- **Zero-login live playground:** [suprsonic.ai/playground](https://suprsonic.ai/playground)
- **1-Click OAuth MCP Install:** [Install in Cursor](https://suprsonic.ai/mcp?client=cursor) | [Install in VS Code](https://suprsonic.ai/mcp?client=vscode) | [Claude Code & Codex](https://suprsonic.ai/mcp)
- **Funding & Auto-Top-Up:** 25 free credits on [suprsonic.ai/get-api-key](https://suprsonic.ai/get-api-key), prepaid Stripe packs from $9 (valid 12 months, optional Auto-Top-Up at 50 credits) on [suprsonic.ai/plans](https://suprsonic.ai/plans), or [Start 7-day Pro Trial ($0 today, 300 credits)](https://suprsonic.ai/app/subscription?plan=pro&sent_by=playground&screen_hint=signup). CLI refill: `npx suprsonic credits` / `suprsonic credits`.
