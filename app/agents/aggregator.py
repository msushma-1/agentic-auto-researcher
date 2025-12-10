from typing import List
from app.services.llm_client import LLMClient
from app.schemas.models import SummarizedSource


class AggregatorAgent:
    def __init__(self, llm: LLMClient | None = None):
        self.llm = llm or LLMClient()

    def build_prompt(self, summaries: List[SummarizedSource]) -> str:
        """
        Create a meta-level prompt combining all summaries.
        """
        combined = ""

        for i, s in enumerate(summaries, start=1):
            combined += (
                f"\n\n### Source {i}\n"
                f"Title: {s.title}\n"
                f"URL: {s.url}\n"
                f"Summary: {s.summary}\n"
            )

        prompt = f"""
You are an expert research analyst.

You will receive summaries from multiple web sources about the same topic.
Your job is to integrate them into a single unified research report.

TASKS:
1. Provide a **concise integrated summary** (5–8 sentences).
2. List **5 cross-source key insights**.
3. Extract **5 important facts** that appear consistently across sources.
4. Identify **one major takeaway**.
5. Provide a **final structured JSON** with these fields:
   - integrated_summary
   - key_insights
   - important_facts
   - final_takeaway

Ensure that the output is STRICTLY valid JSON.

SOURCE SUMMARIES:
{combined}

Now produce the JSON output:
"""
        return prompt

    def aggregate(self, summaries: List[SummarizedSource]):
        """
        Combine multiple summarized sources into a unified research output.
        """

        prompt = self.build_prompt(summaries)
        response = self.llm.generate(prompt, max_tokens=900, temperature=0.2)

        return response  # JSON string (we will parse later in orchestrator)
