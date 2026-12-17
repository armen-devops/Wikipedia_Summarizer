# 🌍 Wikipedia Article Summarizer

A lightweight Python command-line application that retrieves Wikipedia article summaries, searches for related topics, and exports article information into JSON files.

## 📸 Screenshots

### Wikipedia Article Summarizer
![Wikipedia Article Summarizer](screenshot/Wikipedia-Article-Summarizer-CLI.png)

## ✨ Features

- 🔎 Search Wikipedia articles
- 📖 Retrieve article summaries and descriptions
- 🌍 Support multiple Wikipedia languages
- 🎨 Colored terminal interface
- 📄 Export article information to JSON
- ⚠️ Error handling for missing articles and network issues
- 💻 Interactive terminal mode
- ⚙️ Customizable command-line arguments
- 🧪 Unit tests
- 📦 No external dependencies

## 📁 Project Structure

```text
Wikipedia-Article-Summarizer/
├── wikipedia_summarizer/
│   ├── __init__.py
│   ├── api.py
│   ├── display.py
│   └── main.py
├── tests/
│   ├── __init__.py
│   └── test_api.py
├── exports/
├── .gitignore
├── README.md
├── requirements.txt
└── run.py
```

## 🚀 Installation

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/Wikipedia-Article-Summarizer.git
```

Navigate into the project:

```bash
cd Wikipedia-Article-Summarizer
```

Run the application:

```bash
python3 run.py
```

Python 3.9 or newer is recommended.

## 💡 Usage

### Retrieve an article

```bash
python3 run.py Python
```

### Search Wikipedia

```bash
python3 run.py "machine learning" --search
```

### Export an article to JSON

```bash
python3 run.py Python --export exports/python.json
```

### Change Wikipedia language

```bash
python3 run.py Python --language en
```

For example, use `hy` for Armenian Wikipedia:

```bash
python3 run.py Python --language hy
```

### Disable terminal colors

```bash
python3 run.py Python --no-color
```

### Interactive mode

```bash
python3 run.py
```

Enter article titles or use:

- `search TOPIC` — Search Wikipedia
- `help` — Display help
- `exit` — Quit the application

## 🧪 Testing

Run the unit tests:

```bash
python3 -m unittest discover -s tests -v
```

## 🔌 API

This project uses the official Wikipedia APIs:

- [Wikipedia REST API](https://en.wikipedia.org/api/rest_v1/)
- [MediaWiki Action API](https://www.mediawiki.org/wiki/API:Search)

## 🛠️ Technologies

- Python
- urllib
- JSON
- argparse
- unittest
- Wikipedia REST API

## 📜 License

MIT License.

## 👨‍💻 Author

Created as an educational Python project.
