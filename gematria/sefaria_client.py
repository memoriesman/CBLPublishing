"""HTTP client for pulling the Masoretic Hebrew text from the Sefaria API.

Fetches one chapter at a time (e.g. GET /api/texts/Genesis.1) and extracts
the Hebrew ("he") verse array. Responses are cached to disk so repeated
runs/analyses don't re-hit the network.
"""

import json
import time
from pathlib import Path
from typing import List, Optional

import requests

DEFAULT_BASE_URL = "https://www.sefaria.org/api/texts"
DEFAULT_TIMEOUT = 20
DEFAULT_CACHE_DIR = Path(".cache/sefaria")


class SefariaError(RuntimeError):
    """Raised when the Sefaria API cannot be reached or returns bad data."""


class SefariaClient:
    def __init__(
        self,
        base_url: str = DEFAULT_BASE_URL,
        timeout: int = DEFAULT_TIMEOUT,
        cache_dir: Optional[Path] = DEFAULT_CACHE_DIR,
        session: Optional[requests.Session] = None,
    ) -> None:
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout
        self.cache_dir = Path(cache_dir) if cache_dir else None
        self.session = session or requests.Session()

    def _cache_path(self, book: str, chapter: int) -> Optional[Path]:
        if not self.cache_dir:
            return None
        return self.cache_dir / f"{book}.{chapter}.json"

    def get_chapter_verses(self, book: str, chapter: int, use_cache: bool = True) -> List[str]:
        """Return the list of Hebrew verse strings for one chapter."""
        cache_path = self._cache_path(book, chapter)
        if use_cache and cache_path and cache_path.exists():
            payload = json.loads(cache_path.read_text(encoding="utf-8"))
        else:
            payload = self._fetch(book, chapter)
            if cache_path:
                cache_path.parent.mkdir(parents=True, exist_ok=True)
                cache_path.write_text(json.dumps(payload, ensure_ascii=False), encoding="utf-8")

        verses = payload.get("he")
        if not isinstance(verses, list):
            raise SefariaError(
                f"Unexpected Sefaria response shape for {book}.{chapter}: missing 'he' array"
            )
        return [v for v in verses if isinstance(v, str)]

    def get_book_chapters(self, book: str, num_chapters: int, start: int = 1, use_cache: bool = True) -> List[List[str]]:
        """Fetch `num_chapters` consecutive chapters starting at `start`."""
        return [
            self.get_chapter_verses(book, chapter, use_cache=use_cache)
            for chapter in range(start, start + num_chapters)
        ]

    def _fetch(self, book: str, chapter: int, retries: int = 3, backoff: float = 1.5) -> dict:
        url = f"{self.base_url}/{book}.{chapter}"
        last_error: Optional[Exception] = None
        for attempt in range(retries):
            try:
                response = self.session.get(url, timeout=self.timeout)
                response.raise_for_status()
                return response.json()
            except (requests.RequestException, ValueError) as exc:
                last_error = exc
                if attempt < retries - 1:
                    time.sleep(backoff * (attempt + 1))
        raise SefariaError(f"Failed to fetch {url}: {last_error}") from last_error
