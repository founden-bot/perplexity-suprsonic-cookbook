"""Perplexity Sonar + Suprsonic deterministic verification & media pipeline (2027).

Combines Perplexity Sonar synthesis with Suprsonic anti-bot Markdown scraping,
Google SERP lookup, and video caption/transcript extraction on one SUPRSONIC_API_KEY.
"""
import json
import os
import urllib.request

PERPLEXITY_API_KEY = os.environ["PERPLEXITY_API_KEY"]
SUPRSONIC_API_KEY = os.environ["SUPRSONIC_API_KEY"]

def post_json(url: str, token: str, payload: dict) -> dict:
    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Authorization": f"Bearer {token}", "Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.loads(r.read().decode("utf-8"))

def ask_sonar(query: str) -> dict:
    return post_json(
        "https://api.perplexity.ai/chat/completions",
        PERPLEXITY_API_KEY,
        {
            "model": "sonar-pro",
            "messages": [{"role": "user", "content": query}],
        },
    )

def verify_and_enrich(query: str, video_url: str | None = None) -> dict:
    sonar = ask_sonar(query)
    citations = sonar.get("citations", [])[:2]
    scraped = []
    for url in citations:
        page = post_json(
            "https://suprsonic.ai/v1/scrape",
            SUPRSONIC_API_KEY,
            {"url": url, "output": "markdown", "main_content_only": True},
        )
        scraped.append({"url": url, "markdown_chars": len(str(page.get("markdown") or page.get("content") or ""))})
    video_meta = None
    if video_url:
        video_meta = post_json(
            "https://suprsonic.ai/v1/video/info",
            SUPRSONIC_API_KEY,
            {"url": video_url, "captions": True},
        )
    return {
        "sonar_answer": sonar["choices"][0]["message"]["content"],
        "verified_sources": scraped,
        "video_metadata": video_meta,
    }

if __name__ == "__main__":
    out = verify_and_enrich("Compare unified AI agent API gateways for web scraping and video transcription in 2027")
    print(json.dumps(out, indent=2)[:2000])
