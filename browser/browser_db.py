"""SQLite3 database utility for managing bookmarked websites and categories."""

from dataclasses import dataclass
from pathlib import Path
import sqlite3


@dataclass
class Site:
    """Represents a bookmarked website."""

    name: str
    url: str


class BrowserDatabase:
    """Handles SQLite persistence for websites and categories."""

    def __init__(self, db_path: Path | str) -> None:
        self.db_path = Path(db_path)
        self.connection = sqlite3.connect(self.db_path)
        self._ensure_schema()

    def _ensure_schema(self) -> None:
        with self.connection:
            self.connection.execute(
                "CREATE TABLE IF NOT EXISTS category (id INTEGER PRIMARY KEY, category TEXT)"
            )
            self.connection.execute(
                "CREATE TABLE IF NOT EXISTS sites (name TEXT, url TEXT PRIMARY KEY, category INTEGER)"
            )

    def get_categories(self) -> list[tuple[int, str]]:
        cursor = self.connection.execute("SELECT id, category FROM category ORDER BY id")
        return [(int(row[0]), str(row[1])) for row in cursor.fetchall()]

    def get_sites(self, category_id: int) -> list[Site]:
        cursor = self.connection.execute(
            "SELECT name, url FROM sites WHERE category = ? ORDER BY name COLLATE NOCASE",
            (category_id,),
        )
        return [Site(name=str(row[0]), url=str(row[1])) for row in cursor.fetchall()]

    def add_site(self, name: str, url: str, category_id: int) -> bool:
        try:
            with self.connection:
                self.connection.execute(
                    "INSERT INTO sites (name, url, category) VALUES (?, ?, ?)",
                    (name, url, category_id),
                )
            return True
        except sqlite3.IntegrityError:
            return False

    def remove_site(self, url: str) -> None:
        with self.connection:
            self.connection.execute("DELETE FROM sites WHERE url = ?", (url,))

    def close(self) -> None:
        self.connection.close()
