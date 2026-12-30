# Perplexity Sonar + Suprsonic Q1 2027 Search, Anti-Bot Scrape & Video Pipeline

Pair Perplexity Sonar synthesis with Suprsonic's deterministic web data APIs (`suprsonic>=0.3.27`) when you need raw Google SERP/Maps JSON, anti-bot JS Markdown scraping, speaker-labeled YouTube/TikTok transcripts, or B2B company/email enrichment on one prepaid key.

## Install

```bash
pip install "suprsonic>=0.3.27" openai
uvx suprsonic login   # 25 free credits, no card
```

## Drop-In Python Example (Google SERP + Anti-Bot Markdown + Sonar Synthesis)

```python
from suprsonic import GoogleSearch, FirecrawlApp, TavilyClient

# 1. Deterministic Google SERP ($3/1k from prepaid balance)
serp = GoogleSearch({"engine": "google", "q": "enterprise ai agent benchmarks 2027"}).get_dict()
top_url = serp["organic_results"][0]["link"]

# 2. Anti-bot JS Markdown scrape ($1/1k fast, $5/1k JS)
doc = FirecrawlApp().scrape_url(top_url, params={"formats": ["markdown"]})
markdown = (doc.get("data") or {}).get("markdown", "")

# 3. Pass clean ground-truth Markdown directly into Perplexity Sonar or any LLM
print(f"Fetched {len(markdown)} chars from {top_url}")
```

## Drop-In Switch Guides & Pricing

- Interactive drop-in tester: https://suprsonic.ai/switch
- Prepaid packs (valid 12 months, $0 on failed calls): $9 (500 cr), $29 (2,500 cr), $99 (9,000 cr) or $29/mo Pro (7-day trial): https://suprsonic.ai/plans
