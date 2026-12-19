"""api.py - thin wrapper around the public Wikipedia endpoints."""

from __future__ import annotations

import html
import re
from urllib.parse import quote

import requests

HEADERS = {"User-Agent": "WikipediaArticleSummarizer/1.0 (educational CLI)"}
TIMEOUT = 10
SNIPPET_LENGTH = 70


class WikiError(Exception):
    """Anything that went wrong talking to Wikipedia."""


class NotFound(WikiError):
    """The requested article does not exist."""


def get_summary(title: str, lang: str = "en") -> dict:
    """Return title, description, extract, url and thumbnail for an article."""
    slug = quote(title.strip().replace(" ", "_"), safe="")
    url = f"https://{lang}.wikipedia.org/api/rest_v1/page/summary/{slug}"
    try:
        resp = requests.get(url, headers=HEADERS, timeout=TIMEOUT)
    except requests.RequestException as exc:
        raise WikiError(f"Network problem: {exc}") from exc

    if resp.status_code == 404:
        raise NotFound(title)
    if not resp.ok:
        raise WikiError(f"Wikipedia returned HTTP {resp.status_code}")

    data = resp.json()
    return {
        "title": data.get("title", title),
        "description": data.get("description", ""),
        "extract": data.get("extract", ""),
        "url": data.get("content_urls", {}).get("desktop", {}).get("page", ""),
        "thumbnail": data.get("thumbnail", {}).get("source"),
    }


def search(query: str, lang: str = "en", limit: int = 3) -> list[dict]:
    """Return up to `limit` results as {title, snippet} dicts."""
    params = {
        "action": "query",
        "list": "search",
        "srsearch": query,
        "srlimit": limit,
        "format": "json",
    }
    try:
        resp = requests.get(
            f"https://{lang}.wikipedia.org/w/api.php",
            params=params,
            headers=HEADERS,
            timeout=TIMEOUT,
        )
        resp.raise_for_status()
    except requests.RequestException as exc:
        raise WikiError(f"Network problem: {exc}") from exc

    results = []
    for item in resp.json().get("query", {}).get("search", []):
        snippet = html.unescape(re.sub(r"<[^>]+>", "", item.get("snippet", "")))
        snippet = snippet.strip()[:SNIPPET_LENGTH].rstrip(" ,;:") + "..."
        results.append({"title": item["title"], "snippet": snippet})
    return results