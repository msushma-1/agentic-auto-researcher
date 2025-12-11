from typing import List
from ..services.llm_client import LLMClient
from ..schemas.models import SearchResult, SummarizedSource
from ..utils.html_cleaner import clean_html
import requests
import json
import re

class SummarizerAgent:
    def __init__(self, llm: LLMClient):
        self.llm = llm

    def fetch_page_text(self, url: str) -> str:
        try:
            headers = {"User-Agent": "agentic-auto-researcher/1.0"}
            resp = requests.get(url, timeout=8, headers=headers)
            resp.raise_for_status()
            return clean_html(resp.text)
        except Exception:
            return ""

    def build_prompt(self, result: SearchResult, page_text: str) -> str:
        return (
            f"You are an expert research assistant. Given the following metadata and page text, "
            f"produce a short JSON object with fields: summary (3 sentences max), "
            f"key_takeaway (one sentence), important_facts (array of up to 3 strings). "
            f"Ensure output is valid JSON.\n\n"
            f"Title: {result.title}\nURL: {result.url}\nSnippet: {result.snippet}\n\n"
            f"PageText:\n{page_text[:4000]}\n\nOutput JSON:"
        )

    def summarize(self, result: SearchResult) -> SummarizedSource:
        page_text = self.fetch_page_text(str(result.url))
        prompt = self.build_prompt(result, page_text)
        resp = self.llm.generate(prompt, max_tokens=512, temperature=0.0)

        text = resp.strip()

        # Extract JSON
        match = re.search(r"(\{.*\})", text, flags=re.DOTALL)
        if match:
            try:
                parsed = json.loads(match.group(1))
                summary = parsed.get("summary") or json.dumps(parsed)
            except Exception:
                summary = text
        else:
            summary = text

        citation = f"{result.title} — {result.url}"
        return SummarizedSource(
            title=result.title,
            url=result.url,
            summary=summary,
            citation=citation
        )

    def summarize_batch(self, results: List[SearchResult]):
        output = []
        for r in results:
            output.append(self.summarize(r))
        return output
