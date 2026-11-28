#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.12"
# dependencies = [
#     "PySide6>=6.8.0",
#     "feedparser>=6.0.11",
# ]
# ///
"""Modern desktop RSS reader example built with PySide6 (Qt6) and feedparser."""

import sys
from pathlib import Path

APP_DIR = Path(__file__).resolve().parent
if str(APP_DIR) not in sys.path:
    sys.path.insert(0, str(APP_DIR))

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QApplication,
    QHBoxLayout,
    QHeaderView,
    QLineEdit,
    QMainWindow,
    QMessageBox,
    QPushButton,
    QSplitter,
    QTextBrowser,
    QTreeWidget,
    QTreeWidgetItem,
    QVBoxLayout,
    QWidget,
)

from rss_reader import RSSItem, RSSReader

DEFAULT_FEED_URL = "https://www.theguardian.com/world/rss"


class RSSReaderWindow(QMainWindow):
    """Main window for browsing RSS feeds and reading article summaries."""

    def __init__(self) -> None:
        super().__init__()
        self.setWindowTitle("PythonExamples — Qt6 RSS Reader")
        self.resize(920, 620)

        self.articles: list[RSSItem] = []
        self._setup_ui()
        self.load_feed()

    def _setup_ui(self) -> None:
        central = QWidget()
        self.setCentralWidget(central)
        main_layout = QVBoxLayout(central)

        top_bar = QHBoxLayout()
        self.url_input = QLineEdit(DEFAULT_FEED_URL)
        self.url_input.setPlaceholderText("Enter RSS/Atom feed URL...")
        self.btn_refresh = QPushButton("Load Feed")
        top_bar.addWidget(self.url_input)
        top_bar.addWidget(self.btn_refresh)
        main_layout.addLayout(top_bar)

        splitter = QSplitter(Qt.Orientation.Vertical)

        self.tree = QTreeWidget()
        self.tree.setHeaderLabels(["Source", "Title"])
        self.tree.header().setSectionResizeMode(0, QHeaderView.ResizeMode.ResizeToContents)
        self.tree.header().setSectionResizeMode(1, QHeaderView.ResizeMode.Stretch)

        self.preview = QTextBrowser()
        self.preview.setOpenExternalLinks(True)

        splitter.addWidget(self.tree)
        splitter.addWidget(self.preview)
        splitter.setSizes([280, 300])
        main_layout.addWidget(splitter)

        bottom_bar = QHBoxLayout()
        bottom_bar.addStretch()
        self.btn_copy = QPushButton("Copy Content")
        self.btn_exit = QPushButton("Exit")
        bottom_bar.addWidget(self.btn_copy)
        bottom_bar.addWidget(self.btn_exit)
        main_layout.addLayout(bottom_bar)

        self.btn_refresh.clicked.connect(self.load_feed)
        self.url_input.returnPressed.connect(self.load_feed)
        self.tree.currentItemChanged.connect(self._on_article_selected)
        self.btn_copy.clicked.connect(self._copy_content)
        self.btn_exit.clicked.connect(self.close)

    def load_feed(self) -> None:
        url = self.url_input.text().strip()
        if not url:
            return

        self.tree.clear()
        self.preview.clear()

        try:
            reader = RSSReader(url)
            self.articles = reader.get_items()
        except (OSError, ValueError, RuntimeError) as err:
            QMessageBox.critical(self, "Feed Error", f"Could not load RSS feed:\n{err}")
            return

        for idx, article in enumerate(self.articles):
            item = QTreeWidgetItem([article.channel, article.title])
            item.setData(0, Qt.ItemDataRole.UserRole, idx)
            self.tree.addTopLevelItem(item)

        if self.tree.topLevelItemCount() > 0:
            self.tree.setCurrentItem(self.tree.topLevelItem(0))

    def _on_article_selected(self, current: QTreeWidgetItem | None) -> None:
        if current is None:
            return
        idx = current.data(0, Qt.ItemDataRole.UserRole)
        if idx is None or not (0 <= idx < len(self.articles)):
            return

        article = self.articles[idx]
        html_content = (
            f"<h2>{article.title}</h2>"
            f"<p>{article.description}</p>"
            f'<p><a href="{article.link}">{article.link}</a></p>'
        )
        self.preview.setHtml(html_content)

    def _copy_content(self) -> None:
        text = self.preview.toPlainText()
        if text:
            QApplication.clipboard().setText(text)


def main() -> None:
    app = QApplication(sys.argv)
    window = RSSReaderWindow()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
