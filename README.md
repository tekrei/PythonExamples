# PythonExamples

A modular collection of self-contained **Python 3.12+** example applications managed with **[uv](https://docs.astral.sh/uv/)** and a single root `pyproject.toml`. The repository covers desktop GUI development (**PySide6 / Qt6** and **Tkinter**), **SQLite3** persistence, **RSS/XML** parsing, **CLI** utilities, and **Object-Oriented Programming (OOP)**.

> Originally written in 2009 (Python 2), updated to GTK+ 3 in 2016 and WebKit2 in 2019, and modernized in 2026 into a cross-platform Python 3.12+ workspace powered by `uv` and `PySide6`.

---

## Repository Structure

```text
PythonExamples/
├── pyproject.toml              # Unified project configuration & dependencies (uv)
├── README.md
├── CHANGELOG.md
├── LICENSE
├── browser/                    # Qt6 WebEngine browser + SQLite3 bookmarks
│   ├── browser_app.py
│   ├── browser_db.py
│   ├── sites.db
│   └── README.md
├── rss_reader/                 # Qt6 RSS reader (feedparser) + stdlib XML parser
│   ├── rss_reader_app.py
│   ├── rss_reader.py
│   ├── xml_parser_example.py
│   └── README.md
├── pocket_converter/           # Pocket HTML export -> Netscape bookmarks.html CLI
│   ├── convert.py
│   └── README.md
├── tree_viewer/                # Tkinter ttk.Treeview recursive directory size viewer
│   ├── tree_viewer.py
│   └── README.md
├── xox_game/                   # Tic-Tac-Toe in PySide6 (Qt6) and Tkinter
│   ├── xox_qt.py
│   ├── xox_computer.py
│   ├── xox_player.py
│   ├── empty.png / green.png / yellow.png
│   └── README.md
└── class_example/              # OOP & file parsing tutorial (Turkish comments)
    ├── ana_program.py
    ├── ogrenci.py
    ├── ogrenci_araclar.py
    ├── ogrenciler.txt
    └── README.md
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

---

## Quick Start with `uv`

This repository uses **[uv](https://docs.astral.sh/uv/getting-started/)** with a single root `pyproject.toml` so all examples share one fast virtual environment (`.venv`).

### 1. Sync the Environment (Recommended)

```bash
uv sync
```

Then run any example from the repository root:

```bash
uv run browser/browser_app.py
uv run rss_reader/rss_reader_app.py
uv run rss_reader/xml_parser_example.py
uv run xox_game/xox_qt.py
uv run xox_game/xox_computer.py
uv run xox_game/xox_player.py
uv run tree_viewer/tree_viewer.py
uv run class_example/ana_program.py
uv run pocket_converter/convert.py path/to/ril_export.html -o bookmarks.html
```

### 2. Run Directly Without `uv sync` (PEP 723 Inline Metadata)

Every executable script includes `# /// script` metadata headers, meaning you can also run any script directly from anywhere—even without pre-creating a `.venv`—and `uv` will resolve its dependencies automatically:

```bash
uv run pocket_converter/convert.py path/to/ril_export.html
```

---

## Key Improvements (2026 Modernization)

* **Organized Subdirectories + Single Root `pyproject.toml`:** Keeps each example's code, assets (`sites.db`, PNG icons, sample data), and documentation cleanly separated while sharing a single `uv` environment.
* **PEP 723 Script Headers:** Every runnable `.py` file can be invoked directly via `uv run` both from the root directory and from inside its own subdirectory.
* **Cross-Platform Qt6 (`PySide6`) GUI:** Replaced Linux-bound GTK+ 3 / Glade dependencies with **PySide6 (Qt6)** so all GUI examples run natively on **Linux, macOS, and Windows**.
* **Completed XOX Game:** Finished the previously incomplete GTK prototype as `xox_game/xox_qt.py` with full win/draw logic, scoreboard, and AI opponent.
* **Security & Python 3.12+ Best Practices:** Parameterized SQLite queries, proper transaction commits, `pathlib.Path` resolution, type annotations, and `ruff` formatting rules.

---

## Changelog

See [CHANGELOG.md](./CHANGELOG.md) for the full version history from 2009 to 2026.

---

## License

This project is free software: you can redistribute it and/or modify it under the terms of the **GNU General Public License v3.0 or later** as published by the Free Software Foundation. See [LICENSE](./LICENSE) for full details.
