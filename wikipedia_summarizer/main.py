import argparse
import json
from pathlib import Path

from .api import (
    WikipediaClient,
    WikipediaError,
    ArticleNotFoundError,
)
from .display import (
    print_header,
    display_summary,
    display_search_results,
    display_error,
    enable_colors,
)


def export_json(data, filename):
    export_path = Path(filename)

    export_path.parent.mkdir(
        parents=True, exist_ok=True
    )

    with export_path.open("w", encoding="utf-8") as file:
        json.dump(
            data,
            file,
            indent=4,
            ensure_ascii=False,
        )

    print(f"\nExported successfully: {export_path}")


def process_topic(client, topic, export=None):
    try:
        data = client.get_summary(topic)

        display_summary(topic, data)

        if export:
            export_json(data, export)

    except ArticleNotFoundError:
        display_error(f"Article '{topic}' was not found.")

        try:
            results = client.search_articles(topic)
            display_search_results(results)

        except WikipediaError as error:
            display_error(str(error))

    except (WikipediaError, ValueError) as error:
        display_error(str(error))


def interactive_mode(client):
    print_header()

    print("Search Wikipedia articles.")
    print("Commands: exit, quit, search, help\n")

    while True:
        try:
            topic = input(
                f"{client.language}> "
            ).strip()

            if not topic:
                continue

            command = topic.lower()

            if command in ("exit", "quit", "q"):
                print("\nGoodbye!")
                break

            if command == "help":
                print(
                    "\nEnter an article title to retrieve "
                    "its summary."
                )
                print("Use 'search TOPIC' to find articles.")
                print("Use 'exit' to quit.\n")
                continue

            if command.startswith("search "):
                query = topic[7:].strip()

                results = client.search_articles(query)
                display_search_results(results)
                continue

            process_topic(client, topic)

        except KeyboardInterrupt:
            print("\n\nGoodbye!")
            break

        except EOFError:
            print("\nGoodbye!")
            break

        except WikipediaError as error:
            display_error(str(error))


def main():
    parser = argparse.ArgumentParser(
        description=(
            "A professional command-line "
            "Wikipedia Article Summarizer."
        )
    )

    parser.add_argument(
        "topic",
        nargs="?",
        help="Article title to summarize.",
    )

    parser.add_argument(
        "-l", "--language",
        default="en",
        help="Wikipedia language code (default: en).",
    )

    parser.add_argument(
        "-e", "--export",
        help="Export the article summary to a JSON file.",
    )

    parser.add_argument(
        "-t", "--timeout",
        type=int,
        default=10,
        help="Network timeout in seconds (default: 10).",
    )

    parser.add_argument(
        "--search",
        action="store_true",
        help="Search Wikipedia instead of direct lookup.",
    )

    parser.add_argument(
        "--no-color",
        action="store_true",
        help="Disable terminal colors.",
    )

    args = parser.parse_args()

    if args.timeout <= 0:
        parser.error("Timeout must be greater than zero.")

    if not args.language.isalpha() or len(args.language) > 12:
        parser.error("Invalid language code.")

    enable_colors(not args.no_color)

    client = WikipediaClient(
        language=args.language,
        timeout=args.timeout,
    )

    if not args.topic:
        interactive_mode(client)
        return

    if args.search:
        try:
            results = client.search_articles(args.topic)
            display_search_results(results)

        except WikipediaError as error:
            display_error(str(error))
        return

    process_topic(
        client,
        args.topic,
        export=args.export,
    )


if __name__ == "__main__":
    main()
