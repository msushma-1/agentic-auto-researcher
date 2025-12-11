import json
from app.schemas.models import SummarizedSource


class ReportFormatter:
    """
    Converts final aggregated JSON into a clean ChatGPT/Perplexity-style report.
    """

    @staticmethod
    def format_pretty(query: str, final_json: str, summaries: list[SummarizedSource]) -> str:
        try:
            data = json.loads(final_json)
        except:
            return final_json  # fallback

        report = []

        # Title
        report.append(f"# Research Report: {query}\n")

        # Integrated Summary
        report.append("## Integrated Summary")
        report.append(data.get("integrated_summary", "No summary available."))
        report.append("")

        # Key Insights
        insights = data.get("key_insights", [])
        if insights:
            report.append("## Key Insights")
            for i, ins in enumerate(insights, start=1):
                report.append(f"**{i}. {ins}**")
            report.append("")

        # Important Facts
        facts = data.get("important_facts", [])
        if facts:
            report.append("## Important Facts")
            for f in facts:
                report.append(f"- {f}")
            report.append("")

        # Final takeaway
        takeaway = data.get("final_takeaway")
        if takeaway:
            report.append("## Final Takeaway")
            report.append(takeaway)
            report.append("")

        # Sources
        report.append("## Sources Used")
        for s in summaries:
            report.append(f"- **{s.title}** — {s.url}")

        return "\n".join(report)
