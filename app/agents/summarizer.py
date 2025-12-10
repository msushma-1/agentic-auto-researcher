from typing import List
from ..services.llm_client import LLMClient
from ..schemas.models import SearchResult, SummarizedSource
from ..utils.html_cleaner import clean_html
import requests
import json
import re


class SummarizerAgent:
    def __init__(self, llm: LLMClient | None = None):
        """
        Allows user to pass a custom LLMClient, but defaults to your project's LLMClient.
        """
        self.llm = llm or LLMClient()

    def fetch_page_text(self, url: str) -> str:
        """
        Fetch the webpage and clean the HTML so the LLM receives readable content.
        """
        try:
            headers = {"User-Agent": "agentic-auto-researcher/1.0"}
            resp = requests.get(url, timeout=8, headers=headers)
            resp.raise_for_status()
            return clean_html(resp.text)
        except Exception:
            return ""

    def build_prompt(self, result: SearchResult, page_text: str) -> str:
        """
        Create a structured prompt that forces the LLM to output valid JSON.
        """
        return (
            "You are an expert research assistant.\n"
            "Analyze the webpage content and metadata and return a JSON object with fields:\n"
            "- summary: A concise 2–3 sentence summary.\n"
            "- key_takeaway: A single most important insight.\n"
            "- important_facts: An array of up to 3 key points.\n\n"
            "Ensure the output is STRICTLY valid JSON.\n\n"
            f"TITLE: {result.title}\n"
            f"URL: {result.url}\n"
            f"SNIPPET: {result.snippet}\n\n"
            f"PAGE CONTENT (first 4000 chars):\n{page_text[:4000]}\n\n"
            "Respond ONLY with JSON:\n"
        )

    def summarize(self, result: SearchResult) -> SummarizedSource:
        """
        Run summarization for a single search result.
        """
        page_text = self.fetch_page_text(str(result.url))
        pro
