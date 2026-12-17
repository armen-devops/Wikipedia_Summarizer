import json
import urllib.error
import urllib.parse
import urllib.request


class WikipediaError(Exception):
    """Base exception for Wikipedia API errors."""


class ArticleNotFoundError(WikipediaError):
    """Raised when an article cannot be found."""


class WikipediaClient:
    def __init__(self, language="en", timeout=10):
        self.language = language
        self.timeout = timeout
        self.base_url = f"https://{language}.wikipedia.org"
        self.user_agent = (
            "WikipediaArticleSummarizer/3.0 "
            "(Educational Python Project)"
        )

    def _request(self, url):
        request = urllib.request.Request(
            url,
            headers={
                "User-Agent": self.user_agent,
                "Accept": "application/json",
            },
        )

        try:
            with urllib.request.urlopen(
                request, timeout=self.timeout
            ) as response:
                return json.loads(
                    response.read().decode("utf-8")
                )

        except urllib.error.HTTPError as error:
            if error.code == 404:
                raise ArticleNotFoundError(
                    "The requested article was not found."
                ) from error

            raise WikipediaError(
                f"Wikipedia returned HTTP {error.code}."
            ) from error

        except urllib.error.URLError as error:
            raise WikipediaError(
                f"Network error: {error.reason}"
            ) from error

        except (json.JSONDecodeError, UnicodeDecodeError) as error:
            raise WikipediaError(
                "Wikipedia returned an invalid response."
            ) from error

    def get_summary(self, topic):
        topic = topic.strip()

        if not topic:
            raise ValueError("Topic cannot be empty.")

        encoded_topic = urllib.parse.quote(
            topic.replace(" ", "_"), safe=""
        )

        url = (
            f"{self.base_url}/api/rest_v1/page/summary/"
            f"{encoded_topic}"
        )

        data = self._request(url)

        if not isinstance(data, dict):
            raise WikipediaError("Unexpected API response.")

        if data.get("type") == "https://mediawiki.org/wiki/HyperSwitch/errors/not_found":
            raise ArticleNotFoundError(
                f"No article found for '{topic}'."
            )

        return data

    def search_articles(self, query, limit=5):
        if not query.strip():
            raise ValueError("Search query cannot be empty.")

        params = urllib.parse.urlencode({
            "action": "query",
            "list": "search",
            "srsearch": query,
            "srlimit": limit,
            "format": "json",
        })

        url = f"{self.base_url}/w/api.php?{params}"
        data = self._request(url)

        results = data.get("query", {}).get("search", [])

        return [
            {
                "title": item.get("title", ""),
                "snippet": item.get("snippet", ""),
            }
            for item in results
        ]
    