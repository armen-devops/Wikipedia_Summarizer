"""display.py - terminal rendering for the Wikipedia Article Summarizer.

Everything the user sees is drawn here with `rich`, so main.py stays free of
styling code.

Optional extra: `pip install rich-pixels pillow` shows the article's
thumbnail in a box on the right, like the Python logo in the reference
screenshot. Without them the article is simply shown full width.
"""

from __future__ import annotations

import io
import re

import requests
from rich import box
from rich.console import Console, Group
from rich.panel import Panel
from rich.rule import Rule
from rich.style import Style
from rich.table import Table
from rich.text import Text

try:
    from PIL import Image
    from rich_pixels import Pixels

    HAS_IMAGES = True
except ImportError:  # thumbnail support is optional
    HAS_IMAGES = False

console = Console()

# ---- look & feel ---------------------------------------------------------
BANNER_WIDTH = 48
IMAGE_PIXELS = 30            # thumbnail is shrunk to at most 30x30 "pixels"
IMAGE_BG = (10, 14, 26)      # transparent PNGs are blended onto this colour
MIN_WIDTH_FOR_IMAGE = 80     # narrower terminals skip the side image

CYAN = "bold bright_cyan"
GREEN = "bold bright_green"
BLUE = "bold dodger_blue1"
YELLOW = "bold bright_yellow"
RESULT_TITLE = "bold sky_blue1"
SEPARATOR = "steel_blue"

HEADERS = {"User-Agent": "WikipediaArticleSummarizer/1.0 (educational CLI)"}


# ---- small helpers -------------------------------------------------------
def _split_extract(extract: str) -> tuple[str, str]:
    """First sentence -> description line, next two sentences -> body."""
    sentences = re.split(r"(?<=[.!?])\s+", extract.strip())
    first = sentences[0] if sentences else ""
    body = " ".join(sentences[1:3])
    return first, body


def _load_image(url: str | None):
    """Download a thumbnail -> (rich renderable, width in cells) or None."""
    if not (HAS_IMAGES and url):
        return None
    try:
        resp = requests.get(url, headers=HEADERS, timeout=8)
        resp.raise_for_status()
        img = Image.open(io.BytesIO(resp.content)).convert("RGBA")
        img.thumbnail((IMAGE_PIXELS, IMAGE_PIXELS))
        background = Image.new("RGBA", img.size, IMAGE_BG + (255,))
        img = Image.alpha_composite(background, img).convert("RGB")
        return Pixels.from_image(img), img.size[0]
    except Exception:
        return None


# ---- public API ----------------------------------------------------------
def display_welcome() -> None:
    """Cyan '=' banner with the app title."""
    bar = Text("=" * BANNER_WIDTH, style=CYAN)
    title = Text("WIKIPEDIA ARTICLE SUMMARIZER".center(BANNER_WIDTH), style=CYAN)
    console.print(bar)
    console.print(title)
    console.print(bar)


def display_article(article: dict, results: list[dict] | None = None) -> None:
    """Title + rule, description, summary, 'Read more' link, thumbnail box."""
    extract = article.get("extract") or ""
    description, body = _split_extract(extract)
    if not description:
        description = article.get("description") or "No description available."

    left = [
        Text(article["title"], style=CYAN),
        Rule(style="bright_cyan"),
        Text.assemble(("Description: ", GREEN), description),
    ]
    if body:
        left += [Text(""), Text(body)]
    if article.get("url"):
        link = Style(color="dodger_blue2", underline=True, link=article["url"])
        left += [
            Text(""),
            Text.assemble(("Read more: ", BLUE), (article["url"], link)),
        ]
    left_group = Group(*left)

    loaded = None
    if console.width >= MIN_WIDTH_FOR_IMAGE:
        loaded = _load_image(article.get("thumbnail"))

    if loaded is not None:
        pixels, image_width = loaded
        panel_width = image_width + 6          # 2 border + 2*2 padding
        box_panel = Panel(
            pixels,
            box=box.ROUNDED,
            border_style="grey50",
            padding=(1, 2),
            width=panel_width,
        )
        grid = Table.grid(padding=(0, 3), expand=True)
        grid.add_column(ratio=1)
        grid.add_column(width=panel_width)
        grid.add_row(left_group, box_panel)
        console.print(grid)
    else:
        console.print(left_group)

    if results:
        console.print()
        display_results(results)


def display_results(results: list[dict]) -> None:
    """'Search results:' heading + numbered list with a one-line snippet."""
    console.print(Text("Search results:", style=YELLOW))
    if not results:
        console.print(Text("  (nothing found)", style="dim"))
        return
    grid = Table.grid(padding=(0, 1))
    grid.add_column(width=4, style=CYAN)
    grid.add_column()
    for i, item in enumerate(results, 1):
        entry = Group(
            Text(item["title"], style=RESULT_TITLE),
            Text(item.get("snippet", "")),
        )
        grid.add_row(f"{i}.", entry)
    console.print(grid)


def display_help() -> None:
    table = Table.grid(padding=(0, 2))
    table.add_column(style=CYAN, no_wrap=True)
    table.add_column()
    table.add_row("<title>", "Show the summary of an article")
    table.add_row("search <text>", "Search Wikipedia")
    table.add_row("<number>", "Open a result from the last list")
    table.add_row("lang <code>", "Switch language (en, hy, de, fr, ...)")
    table.add_row("help", "Show this help")
    table.add_row("quit", "Exit")
    console.print(Text("Commands:", style=YELLOW))
    console.print(table)


def display_info(message: str) -> None:
    console.print(Text(message, style="dim"))


def display_error(message: str) -> None:
    console.print(Text.assemble(("Error: ", "bold red"), message))


def display_goodbye() -> None:
    console.print(Text("Goodbye!", style=CYAN))


def display_separator() -> None:
    """Thin rule drawn between commands."""
    console.print(Rule(style=SEPARATOR))


def read_command(lang: str) -> str:
    """Cyan 'en>' prompt."""
    return console.input(Text.assemble((f"{lang}>", CYAN), " "))