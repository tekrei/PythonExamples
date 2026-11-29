# modern-python-examples

**Modern Python Examples** — A modular collection of 12 self-contained **Python 3.12+** example applications managed with **[uv](https://docs.astral.sh/uv/)** and a single root `pyproject.toml`.

[![Security & Quality](https://github.com/tekrei/modern-python-examples/actions/workflows/security.yml/badge.svg)](https://github.com/tekrei/modern-python-examples/actions/workflows/security.yml)
[![Ruff](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/ruff/main/assets/badge/v2.json)](https://github.com/astral-sh/ruff)
[![uv](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/uv/main/assets/badge/v0.json)](https://github.com/astral-sh/uv)
[![Python 3.12+](https://img.shields.io/badge/python-3.12+-blue.svg)](https://www.python.org/downloads/)
[![License: GPL v3](https://img.shields.io/badge/License-GPLv3-blue.svg)](https://www.gnu.org/licenses/gpl-3.0)

The repository covers desktop GUI development (**PySide6 / Qt6** and **Tkinter**), **FastAPI** REST APIs, **Async** HTTP networking, **SQLite3** persistence, **RSS/XML** parsing, **Multiprocessing**, **CLI** utilities, **OOP**, and **Pytest** unit testing.

> Originally written in 2009 (Python 2), updated to GTK+ 3 in 2016 and WebKit2 in 2019, and expanded in 2026 into a 12-module Python 3.12+ workspace powered by `uv`.

---

## Repository Structure

```text
modern-python-examples/
├── .github/
│   ├── dependabot.yml          # Automated weekly uv & GitHub Actions updates
│   └── workflows/security.yml  # CodeQL, pip-audit, Bandit, Ruff & Pytest CI
├── pyproject.toml              # Unified project configuration & dependencies (uv)
├── README.md
├── CHANGELOG.md
├── LICENSE
├── browser/                    # Qt6 WebEngine browser + SQLite3 bookmarks
├── rss_reader/                 # Qt6 RSS reader (feedparser) + stdlib XML parser
├── pocket_converter/           # Pocket HTML export -> Netscape bookmarks.html CLI
├── tree_viewer/                # Tkinter ttk.Treeview recursive directory size viewer
├── xox_game/                   # Tic-Tac-Toe in PySide6 (Qt6) and Tkinter
├── class_example/              # OOP & file parsing tutorial (Turkish comments)
├── todo_api/                   # FastAPI + Pydantic v2 + SQLite3 CRUD REST API
├── async_downloader/           # Concurrent URL fetcher (asyncio + Semaphore + httpx)
├── image_resizer/              # Multi-core batch image resizer (Pillow + ProcessPool)
├── log_analyzer/               # Regex log parser & JSON/CSV report generator
├── markdown_notes/             # Split-pane live Markdown editor (PySide6)
└── unit_testing/               # Automated pytest suite with fixtures & parametrize
```

---

## Projects Overview

| Directory | Entry Point(s) | Description |
| :--- | :--- | :--- |
| [`browser/`](./browser) | `browser/browser_app.py` | Cross-platform desktop web browser using **PySide6 (`QtWebEngineWidgets`)** and **SQLite3** (`sites.db`) for categorized bookmarks. |
| [`rss_reader/`](./rss_reader) | `rss_reader/rss_reader_app.py`<br>`rss_reader/xml_parser_example.py` | Desktop RSS/Atom feed reader built with **PySide6** and **`feedparser`**, plus a zero-dependency standard-library XML parser. |
| [`pocket_converter/`](./pocket_converter) | `pocket_converter/convert.py` | Command-line utility (`argparse` + `BeautifulSoup4`) converting Pocket HTML exports into standard Netscape `bookmarks.html`. |
| [`tree_viewer/`](./tree_viewer) | `tree_viewer/tree_viewer.py` | Interactive directory and recursive folder-size explorer built with **`tkinter.ttk.Treeview`** and `pathlib`. |
| [`xox_game/`](./xox_game) | `xox_game/xox_qt.py`<br>`xox_game/xox_computer.py`<br>`xox_game/xox_player.py` | Tic-Tac-Toe implementations: a complete **PySide6** edition (*vs Computer* & *2 Players*) and classic **Tkinter** + `Pillow` editions. |
| [`class_example/`](./class_example) | `class_example/ana_program.py` | Object-Oriented Programming fundamentals in Python: classes, `@property` encapsulation, `__str__`, and tab-delimited file parsing *(Turkish)*. |
| [`todo_api/`](./todo_api) | `todo_api/todo_app.py` | RESTful CRUD API built with **FastAPI**, **Pydantic v2**, and **SQLite3** with interactive Swagger UI at `/docs`. |
| [`async_downloader/`](./async_downloader) | `async_downloader/async_fetcher.py` | Concurrent HTTP metadata & latency checker demonstrating `asyncio`, `asyncio.Semaphore`, `asyncio.gather()`, and `httpx`. |
| [`image_resizer/`](./image_resizer) | `image_resizer/batch_resize.py` | Multi-core parallel batch image resizer and WebP/PNG/JPG converter using **Pillow** and `ProcessPoolExecutor`. |
| [`log_analyzer/`](./log_analyzer) | `log_analyzer/analyze_logs.py` | Zero-dependency access log parser (`re` + `collections.Counter`) generating terminal, JSON, and CSV statistical reports. |
| [`markdown_notes/`](./markdown_notes) | `markdown_notes/notes_app.py` | Dual-pane live Markdown editor and previewer built with **PySide6** (`QTextBrowser.setMarkdown`). |
| [`unit_testing/`](./unit_testing) | `uv run pytest -v` | Automated **`pytest`** suite testing `class_example`, `pocket_converter`, `browser_db`, and `log_analyzer`. |

---

## Quick Start with `uv`

This repository uses **[uv](https://docs.astral.sh/uv/getting-started/)** with a single root `pyproject.toml` so all 12 modules share one fast virtual environment (`.venv`).

### 1. Clone & Sync the Environment (Recommended)

```bash
git clone https://github.com/tekrei/modern-python-examples.git
cd modern-python-examples
uv sync
```

Then run any example or test suite from the repository root:

```bash
# Desktop GUI Applications (PySide6 & Tkinter)
uv run browser/browser_app.py
uv run rss_reader/rss_reader_app.py
uv run markdown_notes/notes_app.py
uv run xox_game/xox_qt.py
uv run xox_game/xox_computer.py
uv run xox_game/xox_player.py
uv run tree_viewer/tree_viewer.py

# Web API & Async Networking
uv run todo_api/todo_app.py
uv run async_downloader/async_fetcher.py

# CLI, Data Processing & OOP
uv run rss_reader/xml_parser_example.py
uv run class_example/ana_program.py
uv run log_analyzer/analyze_logs.py
uv run image_resizer/batch_resize.py xox_game -o /tmp/resized -w 96 -f webp
uv run pocket_converter/convert.py path/to/ril_export.html -o bookmarks.html

# Automated Unit Tests
uv run pytest -v
```

### 2. Run Directly Without `uv sync` (PEP 723 Inline Metadata)

Every executable `.py` script includes `# /// script` metadata headers, allowing direct execution with `uv run` even without pre-syncing `.venv`.

---

## CI & Security Automation

- **Dependabot (`.github/dependabot.yml`):** Weekly automated dependency update PRs for both the `uv` (`pyproject.toml`) ecosystem and `github-actions`.
- **Security & Quality Workflow (`.github/workflows/security.yml`):** Runs **GitHub CodeQL** (`security-extended`), **`pip-audit`** (CVE vulnerability checks), **`bandit`** (Python SAST), **`ruff`**, and **`pytest`** on every push, pull request, and weekly schedule.

---

## Changelog

See [CHANGELOG.md](./CHANGELOG.md) for the full version history from 2009 to 2026.

---

## License

This project is free software: you can redistribute it and/or modify it under the terms of the **GNU General Public License v3.0 or later** as published by the Free Software Foundation. See [LICENSE](./LICENSE) for full details.
