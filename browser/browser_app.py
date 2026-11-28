#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.12"
# dependencies = [
#     "PySide6>=6.8.0",
# ]
# ///
"""Modern desktop web browser example built with PySide6 (Qt6 WebEngine) and SQLite3."""

from pathlib import Path
import sys

APP_DIR = Path(__file__).resolve().parent
if str(APP_DIR) not in sys.path:
    sys.path.insert(0, str(APP_DIR))

from PySide6.QtCore import Qt, QUrl
from PySide6.QtGui import QCloseEvent
from PySide6.QtWebEngineWidgets import QWebEngineView
from PySide6.QtWidgets import (
    QApplication,
    QComboBox,
    QDialog,
    QDialogButtonBox,
    QFormLayout,
    QHBoxLayout,
    QLineEdit,
    QListWidget,
    QListWidgetItem,
    QMainWindow,
    QMessageBox,
    QPushButton,
    QSplitter,
    QToolBar,
    QVBoxLayout,
    QWidget,
)

from browser_db import BrowserDatabase, Site


class AddSiteDialog(QDialog):
    """Modal dialog for adding a new website bookmark."""

    def __init__(self, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self.setWindowTitle("Add Website")
        self.setMinimumWidth(360)

        self.name_input = QLineEdit(self)
        self.name_input.setPlaceholderText("e.g. Python Documentation")

        self.url_input = QLineEdit(self)
        self.url_input.setPlaceholderText("e.g. https://docs.python.org/3/")

        form = QFormLayout()
        form.addRow("Site Name:", self.name_input)
        form.addRow("Site URL:", self.url_input)

        buttons = QDialogButtonBox(
            QDialogButtonBox.StandardButton.Ok | QDialogButtonBox.StandardButton.Cancel,
            parent=self,
        )
        buttons.accepted.connect(self.accept)
        buttons.rejected.connect(self.reject)

        layout = QVBoxLayout(self)
        layout.addLayout(form)
        layout.addWidget(buttons)

    def get_values(self) -> tuple[str, str]:
        name = self.name_input.text().strip()
        url = self.url_input.text().strip()
        if url and not url.startswith(("http://", "https://")):
            url = f"https://{url}"
        return name, url


class BrowserWindow(QMainWindow):
    """Main window combining a categorized bookmark sidebar with a WebEngine view."""

    def __init__(self) -> None:
        super().__init__()
        self.setWindowTitle("PythonExamples — Qt6 Web Browser")
        self.resize(1100, 720)

        self.db = BrowserDatabase(APP_DIR / "sites.db")
        self.sites: list[Site] = []

        self._setup_ui()
        self._load_categories()

    def _setup_ui(self) -> None:
        toolbar = QToolBar("Navigation", self)
        toolbar.setMovable(False)
        self.addToolBar(toolbar)

        self.btn_back = QPushButton("◀")
        self.btn_forward = QPushButton("▶")
        self.btn_reload = QPushButton("↻")
        self.address_bar = QLineEdit()
        self.address_bar.setPlaceholderText("Enter URL and press Enter...")

        toolbar.addWidget(self.btn_back)
        toolbar.addWidget(self.btn_forward)
        toolbar.addWidget(self.btn_reload)
        toolbar.addWidget(self.address_bar)

        sidebar = QWidget()
        sidebar_layout = QVBoxLayout(sidebar)
        sidebar_layout.setContentsMargins(6, 6, 6, 6)

        self.category_combo = QComboBox()
        self.site_list = QListWidget()

        btn_row = QHBoxLayout()
        self.btn_add = QPushButton("+ Add Site")
        self.btn_remove = QPushButton("Delete Site")
        btn_row.addWidget(self.btn_add)
        btn_row.addWidget(self.btn_remove)

        sidebar_layout.addWidget(self.category_combo)
        sidebar_layout.addWidget(self.site_list)
        sidebar_layout.addLayout(btn_row)

        self.web_view = QWebEngineView()

        splitter = QSplitter(Qt.Orientation.Horizontal)
        splitter.addWidget(sidebar)
        splitter.addWidget(self.web_view)
        splitter.setSizes([250, 850])
        self.setCentralWidget(splitter)

        self.btn_back.clicked.connect(self.web_view.back)
        self.btn_forward.clicked.connect(self.web_view.forward)
        self.btn_reload.clicked.connect(self.web_view.reload)
        self.address_bar.returnPressed.connect(self._navigate_to_address_bar)
        self.web_view.urlChanged.connect(lambda qurl: self.address_bar.setText(qurl.toString()))

        self.category_combo.currentIndexChanged.connect(self._on_category_changed)
        self.site_list.itemActivated.connect(self._on_site_activated)
        self.site_list.itemClicked.connect(self._on_site_activated)
        self.btn_add.clicked.connect(self._add_site)
        self.btn_remove.clicked.connect(self._remove_site)

    def _load_categories(self) -> None:
        self.category_combo.clear()
        for cat_id, cat_name in self.db.get_categories():
            self.category_combo.addItem(cat_name, userData=cat_id)

    def _on_category_changed(self) -> None:
        category_id = self.category_combo.currentData()
        self.site_list.clear()
        if category_id is None:
            self.sites = []
            return
        self.sites = self.db.get_sites(int(category_id))
        for site in self.sites:
            item = QListWidgetItem(site.name)
            item.setToolTip(site.url)
            self.site_list.addItem(item)

    def _on_site_activated(self, _item: QListWidgetItem) -> None:
        row = self.site_list.currentRow()
        if 0 <= row < len(self.sites):
            self.web_view.setUrl(QUrl(self.sites[row].url))

    def _navigate_to_address_bar(self) -> None:
        url = self.address_bar.text().strip()
        if not url:
            return
        if not url.startswith(("http://", "https://")):
            url = f"https://{url}"
        self.web_view.setUrl(QUrl(url))

    def _add_site(self) -> None:
        category_id = self.category_combo.currentData()
        if category_id is None:
            QMessageBox.warning(self, "No Category", "Please select a category first.")
            return

        dialog = AddSiteDialog(self)
        if dialog.exec() == QDialog.DialogCode.Accepted:
            name, url = dialog.get_values()
            if not name or not url:
                QMessageBox.warning(self, "Invalid Input", "Both site name and URL are required.")
                return
            if not self.db.add_site(name, url, int(category_id)):
                QMessageBox.information(self, "Duplicate", f"'{url}' already exists in database.")
            self._on_category_changed()

    def _remove_site(self) -> None:
        row = self.site_list.currentRow()
        if not (0 <= row < len(self.sites)):
            return
        site = self.sites[row]
        self.db.remove_site(site.url)
        self._on_category_changed()

    def closeEvent(self, event: QCloseEvent) -> None:
        self.db.close()
        super().closeEvent(event)


def main() -> None:
    app = QApplication(sys.argv)
    window = BrowserWindow()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
