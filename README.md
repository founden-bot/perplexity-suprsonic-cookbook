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
