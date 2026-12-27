"""Raw Google SERP + anti-bot Markdown scrape (Suprsonic) -> strictly source-grounded synthesis (Perplexity Sonar)."""

from __future__ import annotations

import os
import sys
from openai import OpenAI
from suprsonic import Suprsonic


def run(query: str) -> str:
    sup = Suprsonic(api_key=os.environ["SUPRSONIC_API_KEY"])
    pplx = OpenAI(api_key=os.environ["PERPLEXITY_API_KEY"], base_url="https://api.perplexity.ai")

    serp = sup.search(query=query, mode="serp", num_results=5)
    hits = (serp.get("data") or {}).get("results") or []

    sources = []
    for hit in hits[:3]:
        url = hit.get("url") or hit.get("link")
        if not url:
            continue
        page = sup.scrape(url=url, output="markdown")
        md = ((page.get("data") or {}).get("markdown") or "")[:3500]
        sources.append(f"URL: {url}\nTITLE: {hit.get('title', '')}\nCONTENT:\n{md}")

    completion = pplx.chat.completions.create(
        model="sonar",
        messages=[
            {"role": "system", "content": "Answer concisely using ONLY the primary scraped sources and cite exact URLs."},
            {"role": "user", "content": f"Query: {query}\n\nSources:\n" + "\n\n---\n\n".join(sources)},
        ],
    )
    return completion.choices[0].message.content or ""


if __name__ == "__main__":
    print(run(" ".join(sys.argv[1:]).strip() or "best unified web scraping api"))
