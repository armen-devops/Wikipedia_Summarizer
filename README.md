# 🌍 Wikipedia Article Summarizer

A Python command-line application that shows Wikipedia article summaries in a colorful terminal interface, with search results and an optional thumbnail image next to the text.

## 📸 Screenshot

### Wikipedia Article Summarizer
![Wikipedia Article Summarizer](screenshot/Wikipedia-Article-Summarizer-CLI.png)

## ✨ Features

- 📖 Article view with title, description, short summary and a clickable "Read more" link
- 🔎 Numbered search results with a one-line snippet for each
- 🖼️ Optional thumbnail box (for example the Python logo) shown next to the article
- 🌍 Switch Wikipedia language at any time with `lang <code>`
- 🎨 Colored terminal interface built with [rich](https://github.com/Textualize/rich)
- 💻 Interactive prompt (`en>`) with a separator line between commands
- 🔢 Open a search result by typing its number
- 💡 "Closest matches" fallback when an article title does not exist
- ⚠️ Friendly error messages for missing articles and network problems

## 📁 Project Structure

```text
Wikipedia-Article-Summarizer/
├── wikipedia_summarizer/
│   ├── __init__.py
│   ├── api.py        # Wikipedia REST + search requests
│   ├── display.py    # rich-based terminal rendering
│   └── main.py       # command loop
├── screenshot/
│   └── Wikipedia-Article-Summarizer-CLI.png
├── .gitignore
├── README.md
├── requirements.txt
└── run.py
```

## 🚀 Installation

Clone the repository:

```bash
git clone https://github.com/armen-devops/Wikipedia_Summarizer
cd Wikipedia_Summarizer
```

Create a virtual environment and install the dependencies:

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

Python 3.9 or newer is recommended.

### Dependencies

| Package | Needed for |
|---|---|
| `requests` | Talking to the Wikipedia APIs |
| `rich` | Colors, rules, tables and layout |
| `rich-pixels` + `pillow` | *Optional.* Thumbnail box next to the article |

Without the two optional packages everything works the same, the article is just shown at full width. The thumbnail is also skipped on terminals narrower than 80 columns.

## 💡 Usage

Start the interactive prompt:

```bash
python3 run.py
```

Or open an article straight away:

```bash
python3 run.py Python
python3 run.py "machine learning"
```

### Commands

At the `en>` prompt:

| Command | What it does |
|---|---|
| `<title>` | Show the summary of an article, plus related search results |
| `search <text>` | Search Wikipedia and list the top 3 results |
| `<number>` | Open a result from the last list, for example `1` |
| `lang <code>` | Switch language, for example `lang hy` for Armenian Wikipedia |
| `help` | Show the command list |
| `quit` | Exit (`exit` and `q` also work) |

The prompt shows the current language code, so after `lang de` it becomes `de>`.

### Example session

```text
en> Python
en> search programming language
en> 2
en> lang hy
hy> Python
```

## 🔌 API

This project uses the public Wikipedia APIs:

- [Wikipedia REST API](https://en.wikipedia.org/api/rest_v1/) for article summaries and thumbnails
- [MediaWiki Action API](https://www.mediawiki.org/wiki/API:Search) for search results

## 🛠️ Technologies

- Python
- requests
- rich
- Pillow and rich-pixels (optional, thumbnails)
- Wikipedia REST API and MediaWiki Action API

## 📜 License

MIT License.

## 👨‍💻 Author

Created as an educational Python project.