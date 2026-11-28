"""Pytest suite demonstrating fixtures, parametrize, and unit tests across repository modules."""

import sys
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[1]
for sub in ("browser", "class_example", "pocket_converter", "log_analyzer"):
    sub_path = str(REPO_ROOT / sub)
    if sub_path not in sys.path:
        sys.path.insert(0, sub_path)

from analyze_logs import parse_log_file, summarize_entries
from browser_db import BrowserDatabase
from convert import pocket_to_bookmarks
from ogrenci import Ogrenci
from ogrenci_araclar import OgrenciAraclar


# --- Tests for class_example ------------------------------------------------
def test_ogrenci_str_and_properties() -> None:
    ogr = Ogrenci("101", "Ayşe Yılmaz", "2", "2024")
    assert ogr.numara == "101"
    assert ogr.isim == "Ayşe Yılmaz"
    assert "101 - Ayşe Yılmaz (2. Sınıf, Giriş: 2024)" == str(ogr)


def test_ogrenci_araclar_reads_sample_file() -> None:
    araclar = OgrenciAraclar()
    ogrenciler = araclar.ogrencileri_oku(REPO_ROOT / "class_example" / "ogrenciler.txt")
    assert len(ogrenciler) == 4
    assert ogrenciler[0].isim == "Ali Veli Kirkdokuzelli"


def test_ogrenci_araclar_invalid_line_raises(tmp_path: Path) -> None:
    bad_file = tmp_path / "hatali.txt"
    bad_file.write_text("1\tEksik Alan\n", encoding="utf-8")
    araclar = OgrenciAraclar()
    with pytest.raises(ValueError):
        araclar.ogrencileri_oku(bad_file)


# --- Tests for pocket_converter ---------------------------------------------
def test_pocket_to_bookmarks_escapes_and_converts(tmp_path: Path) -> None:
    src = tmp_path / "pocket.html"
    dst = tmp_path / "bookmarks.html"
    src.write_text(
        '<html><body><a href="https://example.com?a=1&b=2" time_added="1700000000">Example & Site</a></body></html>',
        encoding="utf-8",
    )

    count = pocket_to_bookmarks(src, dst)
    output = dst.read_text(encoding="utf-8")

    assert count == 1
    assert "<!DOCTYPE NETSCAPE-Bookmark-file-1>" in output
    assert 'HREF="https://example.com?a=1&amp;b=2"' in output
    assert "Example &amp; Site" in output


# --- Tests for browser_db ---------------------------------------------------
@pytest.fixture
def temp_browser_db(tmp_path: Path) -> BrowserDatabase:
    db = BrowserDatabase(tmp_path / "test_sites.db")
    with db.connection:
        db.connection.execute("INSERT INTO category (id, category) VALUES (1, 'Docs')")
    yield db
    db.close()


def test_browser_db_crud(temp_browser_db: BrowserDatabase) -> None:
    assert temp_browser_db.get_categories() == [(1, "Docs")]
    assert temp_browser_db.add_site("Python", "https://python.org", 1) is True
    # Duplicate URL should return False instead of crashing
    assert temp_browser_db.add_site("Python Duplicate", "https://python.org", 1) is False

    sites = temp_browser_db.get_sites(1)
    assert len(sites) == 1
    assert sites[0].name == "Python"

    temp_browser_db.remove_site("https://python.org")
    assert temp_browser_db.get_sites(1) == []


# --- Tests for log_analyzer -------------------------------------------------
@pytest.mark.parametrize(
    ("expected_status", "expected_count"),
    [
        ("200", 3),
        ("201", 1),
        ("204", 1),
        ("403", 1),
        ("404", 1),
        ("500", 1),
    ],
)
def test_log_analyzer_status_distribution(expected_status: str, expected_count: int) -> None:
    entries = parse_log_file(REPO_ROOT / "log_analyzer" / "sample_access.log")
    summary = summarize_entries(entries)
    assert summary["total_requests"] == 8
    assert summary["status_codes"][expected_status] == expected_count
