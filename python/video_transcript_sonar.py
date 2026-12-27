"""Extract YouTube/TikTok captions via Suprsonic and summarize key takeaways with Perplexity Sonar."""

from __future__ import annotations

import os
import sys
from openai import OpenAI
from suprsonic import Suprsonic


def summarize_video(video_url: str) -> str:
    sup = Suprsonic(api_key=os.environ["SUPRSONIC_API_KEY"])
    pplx = OpenAI(api_key=os.environ["PERPLEXITY_API_KEY"], base_url="https://api.perplexity.ai")

    info = sup.agent(capability="video-info", params={"url": video_url, "captions": "en"})
    data = info.get("data") or {}
    captions = data.get("captions")
    transcript = captions if isinstance(captions, str) else (captions or {}).get("text") or data.get("transcript") or ""

    completion = pplx.chat.completions.create(
        model="sonar",
        messages=[
            {"role": "system", "content": "Extract the 5 most concrete insights and any product/pricing facts from this transcript."},
            {"role": "user", "content": f"Video: {data.get('title') or video_url}\n\nTranscript:\n{transcript[:10000]}"},
        ],
    )
    return completion.choices[0].message.content or ""


if __name__ == "__main__":
    print(summarize_video(sys.argv[1] if len(sys.argv) > 1 else "https://www.youtube.com/watch?v=jNQXAC9IVRw"))
