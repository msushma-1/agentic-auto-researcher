import requests
from typing import List
from ..schemas.models import SearchResult
from ..config import settings

class SearchTool:
    def __init__(self, api_key: str | None = None):
        self.api_key = api_key or settings.SERPAPI_API_KEY
        self.engine = settings.DEFAULT_SEARCH_ENGINE

    def serpapi_search(self, query: str, num: int = 5) -> List[SearchResult]:
        if not self.api_key:
            raise RuntimeError("SERPAPI_API_KEY is not set in environment.")
        params = {
            "q": query,
            "api_key": self.api_key,
            "num": num,
        }
        resp = requests.get("https://serpapi.com/search", params=params, timeout=settings.REQUEST_TIMEOUT)
        resp.raise_for_status()
        data = resp.json()
        results = []
        for r in data.get("organic_results", [])[:num]:
            link = r.get("link") or r.get("url")
            if not link:
                continue
            results.append(SearchResult(
                title=r.get("title", ""),
                snippet=r.get("snippet", ""),
                url=link,
                source=r.get("displayed_link") or r.get("source")
            ))
        return results

    def search(self, query: str, num: int = 5) -> List[SearchResult]:
        if self.engine == "serpapi":
            return self.serpapi_search(query, num)
        else:
            # Placeholder for other engines (Bing/Google CSE)
            return self.serpapi_search(query, num)
