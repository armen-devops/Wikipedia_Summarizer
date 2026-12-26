"""main.py - Wikipedia Article Summarizer.

Usage:
    python3 main.py              # start at the prompt
    python3 main.py Python       # open an article straight away

Commands at the prompt:
    <title>          show an article summary
    search <text>    search Wikipedia
    <number>         open a result from the last list
    lang <code>      switch language (en, hy, de, ...)
    help / quit
"""

from __future__ import annotations

import re
import sys

from wikipedia_summarizer import api, display

LANG_RE = re.compile(r"^[a-z]{2,3}(-[a-z]+)?$")
QUIT_WORDS = {"q", "quit", "exit"}


class State:
    """What the prompt loop needs to remember between commands."""

    def __init__(self) -> None:
        self.lang = "en"
        self.results: list[dict] = []


def open_article(title: str, state: State) -> None:
    try:
        article = api.get_summary(title, state.lang)
    except api.NotFound:
        # No exact article: fall back to a search so the user can pick one.
        display.display_info(f'No article called "{title}". Closest matches:')
        run_search(title, state)
        return
    except api.WikiError as exc:
        display.display_error(str(exc))
        return

    try:
        results = api.search(title, state.lang)
    except api.WikiError:
        results = []

    state.results = results
    display.display_article(article, results)


def run_search(query: str, state: State) -> None:
    try:
        results = api.search(query, state.lang)
    except api.WikiError as exc:
        display.display_error(str(exc))
        return
    state.results = results
    display.display_results(results)


def handle(line: str, state: State) -> bool:
    """Run one command. Returns False when the user wants to quit."""
    command, _, argument = line.partition(" ")
    command = command.lower()
    argument = argument.strip()

    if line.lower() in QUIT_WORDS:
        return False

    if command == "help":
        display.display_help()

    elif command == "search":
        if argument:
            run_search(argument, state)
        else:
            display.display_error("Usage: search <text>")

    elif command == "lang":
        code = argument.lower()
        if LANG_RE.match(code):
            state.lang = code
            state.results = []
            display.display_info(f"Language set to '{code}'.")
        else:
            display.display_error("Usage: lang <code>   e.g. lang en")

    elif command in {"open", "show"} and argument:
        open_article(argument, state)

    elif line.isdigit():
        index = int(line) - 1
        if 0 <= index < len(state.results):
            open_article(state.results[index]["title"], state)
        else:
            display.display_error("No result with that number. Run a search first.")

    else:
        open_article(line, state)

    return True


def main() -> None:
    display.display_welcome()
    state = State()

    if len(sys.argv) > 1:
        open_article(" ".join(sys.argv[1:]), state)
    else:
        display.display_info("Type an article title, or 'help' for commands.")

    while True:
        display.display_separator()
        try:
            line = display.read_command(state.lang).strip()
        except (EOFError, KeyboardInterrupt):
            display.display_info("")
            break
        if not line:
            continue
        if not handle(line, state):
            break

    display.display_goodbye()


if __name__ == "__main__":
    main()