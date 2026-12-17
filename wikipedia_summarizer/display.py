import os
import re


class Colors:
    RESET = "\033[0m"
    BOLD = "\033[1m"
    CYAN = "\033[96m"
    GREEN = "\033[92m"
    YELLOW = "\033[93m"
    RED = "\033[91m"
    BLUE = "\033[94m"


def enable_colors(enabled=True):
    global Colors

    if not enabled:
        for attribute in vars(Colors):
            if attribute.isupper():
                setattr(Colors, attribute, "")

    elif os.name == "nt":
        os.system("")


def clean_html(text):
    """Remove HTML tags from Wikipedia search snippets."""
    return re.sub(r"<[^>]+>", "", text or "")


def print_header():
    print()
    print(f"{Colors.CYAN}{Colors.BOLD}")
    print("==========================================")
    print("       WIKIPEDIA ARTICLE SUMMARIZER")
    print("==========================================")
    print(f"{Colors.RESET}")


def display_summary(topic, data):
    title = data.get("title", topic)
    extract = data.get("extract", "")
    description = data.get("description", "")
    article_type = data.get("type", "")
    page_url = (
        data.get("content_urls", {})
        .get("desktop", {})
        .get("page")
    )

    print()
    print(f"{Colors.BOLD}{Colors.CYAN}{title}{Colors.RESET}")
    print("-" * max(len(title), 30))

    if article_type == "disambiguation":
        print(
            f"{Colors.YELLOW}"
            "This topic has multiple meanings."
            f"{Colors.RESET}"
        )

    if description:
        print(
            f"\n{Colors.GREEN}Description:{Colors.RESET} "
            f"{description}"
        )

    if extract:
        print(f"\n{extract}")
    else:
        print("No summary is currently available.")

    if page_url:
        print(
            f"\n{Colors.BLUE}Read more:{Colors.RESET} "
            f"{page_url}"
        )

    print()


def display_search_results(results):
    if not results:
        print(
            f"{Colors.YELLOW}No matching articles found."
            f"{Colors.RESET}"
        )
        return

    print(f"\n{Colors.BOLD}Search results:{Colors.RESET}\n")

    for index, result in enumerate(results, start=1):
        title = result["title"]
        snippet = clean_html(result["snippet"])

        print(f"{Colors.CYAN}{index}. {title}{Colors.RESET}")

        if snippet:
            print(f"   {snippet}")

        print()


def display_error(message):
    print(f"\n{Colors.RED}Error: {message}{Colors.RESET}\n")
