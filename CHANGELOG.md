# Changelog

All notable changes to the **PythonExamples** project are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

---

## [2.1.0] - 2026-11-28

### Added
- **6 New Educational Modules:**
  - `todo_api/todo_app.py`: RESTful CRUD API built with **FastAPI**, **Pydantic v2**, and **SQLite3** (with interactive Swagger UI at `/docs`).
  - `async_downloader/async_fetcher.py`: Concurrent HTTP fetcher demonstrating `asyncio`, `asyncio.Semaphore`, `asyncio.gather()`, and `httpx.AsyncClient`.
  - `image_resizer/batch_resize.py`: Multi-core parallel batch image resizer and format converter using **Pillow** and `concurrent.futures.ProcessPoolExecutor`.
  - `log_analyzer/analyze_logs.py`: Zero-dependency Common Log Format parser and statistical reporter (`re`, `collections.Counter`, JSON/CSV export) with `sample_access.log`.
  - `markdown_notes/notes_app.py`: Split-pane live Markdown editor and previewer built with **PySide6 (Qt6)**.
  - `unit_testing/test_examples.py`: Automated **`pytest`** test suite demonstrating fixtures, `@pytest.mark.parametrize`, `tmp_path`, and exception testing across repository modules.
- **Security & CI Automation:**
  - Added `.github/dependabot.yml` for weekly automated `uv` and `github-actions` dependency updates.
  - Added `.github/workflows/security.yml` running **GitHub CodeQL** (`security-extended`), **`pip-audit`**, **`bandit`**, **`ruff`**, and **`pytest`**.
- **Updated Dependencies:** Added `fastapi`, `uvicorn`, `httpx`, and `pytest` to the unified root `pyproject.toml`.

---

## [2.0.0] - 2026-11-28

### Added
- **Unified `uv` Workspace Architecture:** Added a single root `pyproject.toml` (Python `>=3.12`) alongside modular, self-contained project subdirectories (`browser/`, `rss_reader/`, `pocket_converter/`, `tree_viewer/`, `xox_game/`, `class_example/`).
- **PEP 723 Inline Script Metadata:** Added `# /// script` headers to all executable `.py` entry points so every application can be executed directly with `uv run` from both the repository root and individual subdirectories.
- **Cross-Platform Qt6 (`PySide6`) Applications:**
  - `browser/browser_app.py`: Modernized desktop web browser built with `PySide6.QtWebEngineWidgets` and a decoupled SQLite3 database layer (`browser/browser_db.py`).
  - `rss_reader/rss_reader_app.py`: Modernized RSS/Atom reader built with `PySide6` and `feedparser`.
  - `xox_game/xox_qt.py`: Completed the previously unfinished GTK Tic-Tac-Toe prototype as a full-featured Qt6 application supporting both *vs Computer* and *2 Players* modes, win/draw detection, and live score tracking.
- **Documentation & Tooling:**
  - Added comprehensive root `README.md`, individual project `README.md` guides, and `CHANGELOG.md`.
  - Configured `ruff` formatting and linting rules in `pyproject.toml`.

### Changed
- **Modernized Python 3.12+ Codebase:** Replaced legacy Python 2/early Python 3 patterns (`os.popen`, `os.path`, `urllib2`, `HTMLParser`, `sys.setdefaultencoding`, bare `except:` blocks) with `pathlib.Path`, `dataclasses`, `argparse`, `urllib.request`, `BeautifulSoup4`, and full type annotations.
- **Database Security & Reliability (`browser/`):** Replaced string-formatted SQL queries with parameterized queries (`?`), added proper transaction commits (`with self.connection:`), and renamed the SQLite database file to `sites.db`.
- **Standardized Naming:** Adopted PEP 8 `snake_case` naming for directories, modules, classes, and functions across all projects (including the Turkish OOP example in `class_example/`).

### Removed
- **Legacy Linux-Only GUI Dependencies:** Removed `PyGObject` (`gi.repository.Gtk`, `WebKit2`), Glade XML layout files (`browser.glade`, `rssreader.glade`, `pyxox.glade`), and broken `XOXGame/pyXOX.py` GTK prototype in favor of cross-platform `PySide6` and standard-library `tkinter`.
- **Nested Project Metadata:** Removed the standalone `PocketConverter/pyproject.toml` in favor of the unified root `pyproject.toml`.

---

## [1.2.0] - 2019-04-15

### Changed
- **WebKit2 Migration:** Updated `BrowserGTK.py` from legacy WebKit1 to `WebKit2` (`gi.repository.WebKit2`).
- **Python 3 Compatibility Updates:** Updated `PocketConverter`, `RSSReader`, and `TreeViewer` scripts for Python 3 compatibility.

---

## [1.1.0] - 2016-05-10

### Changed
- **GTK+ 3 Migration:** Ported `Browser` and `RSSReader` from PyGTK (GTK+ 2) to PyGObject (GTK+ 3) with updated `.glade` interface definitions.

---

## [1.0.0] - 2009-10-01

### Added
- Initial educational Python 2 example applications:
  - `Browser` (PyGTK + WebKit + SQLite3)
  - `RSSReader` (PyGTK + `feedparser` + `xml.etree.ElementTree`)
  - `PocketConverter` (Pocket HTML export to Netscape bookmarks converter)
  - `TreeViewer` (Tkinter recursive directory size viewer)
  - `XOXGame` (Tkinter 1-player & 2-player Tic-Tac-Toe games and initial PyGTK prototype)
  - `ClassExample` (Turkish OOP and file-parsing tutorial)
