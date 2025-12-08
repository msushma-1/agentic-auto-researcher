import os
import requests
from typing import List
from ..schemas.models import SearchResult
from ..config import settings

class SearchTool:
    def __init__(self, api_key: str | None = None):
        # Use Brave API if default engine is brave, else use SerpAPI key
        if settings.DEFAULT_SEARCH_ENGINE == "brave":
            self.api_key = os.getenv("BRAVE_API_KEY")
        else:
            self.api_key = api_key or settings.SERPAPI_API_KEY
        
        self.engine = settings.DEFAULT_SEARCH_ENGINE

    # --------------------- SERPAPI SEARCH -------------------------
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

    # --------------------- BRAVE SEARCH -------------------------
    def brave_search(self, query: str, num: int = 5) -> List[SearchResult]:
        if not self.api_key:
            raise RuntimeError("BRAVE_API_KEY is not set in environment.")
        
        url = f"https://api.search.brave.com/res/v1/web/search?q={query}&count={num}"
        headers = {
            "Accept": "application/json",
            "X-Subscription-Token": self.api_key
        }
        resp = requests.get(url, headers=headers, timeout=settings.REQUEST_TIMEOUT)
        resp.raise_for_status()
        data = resp.json()

        results = []
        items = data.get("web", {}).get("results", [])
        for r in items[:num]:
            results.append(SearchResult(
                title=r.get("title", ""),
                snippet=r.get("description", ""),
                url=r.get("url", ""),
                source="brave"
            ))
        return results

    # --------------------- MAIN SEARCH SELECTOR -------------------------
    def search(self, query: str, num: int = 5) -> List[SearchResult]:
        if self.engine == "brave":
            return self.brave_search(query, num)
        return self.serpapi_search(query, num)
