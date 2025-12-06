from typing import List
from ..services.llm_client import LLMClient
from ..schemas.models import SearchResult, SummarizedSource
from ..utils.html_cleaner import clean_html
import requests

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
        # Keep prompt concise and ask for structured output
        return (
            f"You are an expert research assistant. Given the following metadata and page text, "
            f"produce a short JSON object with fields: summary (3 sentences max), key_takeaway (one sentence), "
            f"important_facts (array of up to 3 strings). Ensure output is valid JSON.\n\n"
            f"Title: {result.title}\nURL: {result.url}\nSnippet: {result.snippet}\n\nPageText:\n{page_text[:4000]}\n\n"
            f"Output JSON:"
        )

    def summarize(self, result: SearchResult) -> SummarizedSource:
        page_text = self.fetch_page_text(str(result.url))
        prompt = self.build_prompt(result, page_text)
        resp = self.llm.generate(prompt, max_tokens=512, temperature=0.0)
        # Attempt to extract JSON from response; if not possible, keep raw text as summary
        summary_text = resp.strip()
        import re, json
        m = re.search(r"(\{.*\})", summary_text, flags=re.DOTALL)
        if m:
            try:
                parsed = json.loads(m.group(1))
                summary = parsed.get("summary") or parsed.get("summary_text") or json.dumps(parsed)
            except Exception:
                summary = summary_text
        else:
            summary = summary_text

        citation = f"{result.title} — {result.url}"
        return SummarizedSource(title=result.title, url=result.url, summary=summary, citation=citation)

    def summarize_batch(self, results: List[SearchResult]):
        out = []
        for r in results:
            out.append(self.summarize(r))
        return out
