import unittest
from unittest.mock import patch, MagicMock

from wikipedia_summarizer.api import (
    WikipediaClient,
    ArticleNotFoundError,
)


class TestWikipediaClient(unittest.TestCase):

    def setUp(self):
        self.client = WikipediaClient()

    @patch("wikipedia_summarizer.api.urllib.request.urlopen")
    def test_get_summary(self, mock_urlopen):
        response = MagicMock()
        response.read.return_value = (
            b'{"title": "Python", "extract": "A programming language."}'
        )

        mock_urlopen.return_value.__enter__.return_value = response

        result = self.client.get_summary("Python")

        self.assertEqual(result["title"], "Python")
        self.assertIn("programming language", result["extract"])

    @patch("wikipedia_summarizer.api.urllib.request.urlopen")
    def test_article_not_found(self, mock_urlopen):
        import urllib.error

        mock_urlopen.side_effect = urllib.error.HTTPError(
            "https://en.wikipedia.org",
            404,
            "Not Found",
            {},
            None,
        )

        with self.assertRaises(ArticleNotFoundError):
            self.client.get_summary("UnknownTopic12345")

    def test_empty_topic(self):
        with self.assertRaises(ValueError):
            self.client.get_summary("")


if __name__ == "__main__":
    unittest.main()
