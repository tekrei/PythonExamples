#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.12"
# dependencies = [
#     "PySide6>=6.8.0",
# ]
# ///
"""Split-pane live Markdown editor and previewer built with PySide6 (Qt6)."""

from pathlib import Path
import sys

from PySide6.QtCore import Qt
from PySide6.QtGui import QAction, QFont, QKeySequence
from PySide6.QtWidgets import (
    QApplication,
    QFileDialog,
    QMainWindow,
    QMessageBox,
    QSplitter,
    QTextBrowser,
    QTextEdit,
)

STARTER_MARKDOWN = """# Welcome to Markdown Notes

Write **Markdown** on the left and see the live preview on the right!

## Features
- Live `QTextBrowser.setMarkdown()` rendering
- Open & Save `.md` files (`Ctrl+O`, `Ctrl+S`)
- Cross-platform Qt6 interface

```python
def greet(name: str) -> str:
    return f"Hello, {name}!"
```
"""


class MarkdownNotesWindow(QMainWindow):
    """Dual-pane Markdown editor with live Qt6 rendering."""

    def __init__(self) -> None:
        super().__init__()
        self.setWindowTitle("PythonExamples — Qt6 Markdown Notes")
        self.resize(980, 640)
        self.current_file: Path | None = None

        self._setup_ui()
        self._setup_menu()
        self.editor.setPlainText(STARTER_MARKDOWN)

    def _setup_ui(self) -> None:
        splitter = QSplitter(Qt.Orientation.Horizontal)

        self.editor = QTextEdit()
        self.editor.setFont(QFont("Monospace", 11))
        self.editor.setPlaceholderText("Type Markdown here...")

        self.preview = QTextBrowser()
        self.preview.setOpenExternalLinks(True)

        splitter.addWidget(self.editor)
        splitter.addWidget(self.preview)
        splitter.setSizes([490, 490])
        self.setCentralWidget(splitter)

        self.editor.textChanged.connect(
            lambda: self.preview.setMarkdown(self.editor.toPlainText())
        )

    def _setup_menu(self) -> None:
        file_menu = self.menuBar().addMenu("&File")

        act_new = QAction("&New", self)
        act_new.setShortcut(QKeySequence.StandardKey.New)
        act_new.triggered.connect(self._new_file)

        act_open = QAction("&Open...", self)
        act_open.setShortcut(QKeySequence.StandardKey.Open)
        act_open.triggered.connect(self._open_file)

        act_save = QAction("&Save", self)
        act_save.setShortcut(QKeySequence.StandardKey.Save)
        act_save.triggered.connect(self._save_file)

        act_exit = QAction("E&xit", self)
        act_exit.triggered.connect(self.close)

        file_menu.addAction(act_new)
        file_menu.addAction(act_open)
        file_menu.addAction(act_save)
        file_menu.addSeparator()
        file_menu.addAction(act_exit)

    def _new_file(self) -> None:
        self.current_file = None
        self.editor.clear()
        self.setWindowTitle("PythonExamples — Qt6 Markdown Notes")

    def _open_file(self) -> None:
        file_path, _ = QFileDialog.getOpenFileName(
            self, "Open Markdown File", "", "Markdown Files (*.md *.txt);;All Files (*)"
        )
        if not file_path:
            return
        path = Path(file_path)
        self.editor.setPlainText(path.read_text(encoding="utf-8"))
        self.current_file = path
        self.setWindowTitle(f"Markdown Notes — {path.name}")

    def _save_file(self) -> None:
        if self.current_file is None:
            file_path, _ = QFileDialog.getSaveFileName(
                self, "Save Markdown File", "note.md", "Markdown Files (*.md);;All Files (*)"
            )
            if not file_path:
                return
            self.current_file = Path(file_path)

        self.current_file.write_text(self.editor.toPlainText(), encoding="utf-8")
        self.setWindowTitle(f"Markdown Notes — {self.current_file.name}")
        QMessageBox.information(self, "Saved", f"Saved to {self.current_file}")


def main() -> None:
    app = QApplication(sys.argv)
    window = MarkdownNotesWindow()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
