from ..schemas.models import SummarizedSource

class CitationGenerator:
    def format_apa(self, s: SummarizedSource) -> str:
        # Minimal APA-like citation: Title. Retrieved from URL
        return f"{s.title}. Retrieved from {s.url}"

    def enrich(self, s: SummarizedSource, style: str = "apa") -> SummarizedSource:
        if style == "apa":
            s.citation = self.format_apa(s)
        else:
            s.citation = f"{s.title} - {s.url}"
        return s
