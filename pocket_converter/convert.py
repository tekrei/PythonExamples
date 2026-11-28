#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.12"
# dependencies = [
#     "beautifulsoup4>=4.13.0",
# ]
# ///
"""Convert a Pocket HTML export file into a Netscape-compatible bookmarks.html file."""

import argparse
import html
from pathlib import Path

from bs4 import BeautifulSoup


def pocket_to_bookmarks(pocket_file: Path, bookmarks_file: Path) -> int:
    data = pocket_file.read_text(encoding="utf-8")
    soup = BeautifulSoup(data, "html.parser")
    links = soup.find_all("a")

    lines = [
        "<!DOCTYPE NETSCAPE-Bookmark-file-1>",
        '<META HTTP-EQUIV="Content-Type" CONTENT="text/html; charset=UTF-8">',
        "<TITLE>Bookmarks</TITLE>",
        "<H1>Bookmarks</H1>",
        "<DL><p>",
    ]

    for link in links:
        href = html.escape(link.get("href", ""), quote=True)
        add_date = html.escape(link.get("time_added", ""), quote=True)
        title = html.escape(link.get_text(strip=True) or href)
        lines.append(f'\t<DT><A HREF="{href}" ADD_DATE="{add_date}">{title}</A>')

    lines.append("</DL><p>")
    bookmarks_file.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return len(links)


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Convert Pocket HTML export to Firefox/Chrome/Safari compatible bookmarks.html."
    )
    parser.add_argument("pocket_file", type=Path, help="Path to the Pocket export HTML file")
    parser.add_argument(
        "-o",
        "--output",
        type=Path,
        default=Path("bookmarks.html"),
        help="Output bookmarks file path (default: bookmarks.html)",
    )
    args = parser.parse_args()

    if not args.pocket_file.is_file():
        parser.error(f"Input file not found: {args.pocket_file}")

    count = pocket_to_bookmarks(args.pocket_file, args.output)
    print(f"Successfully converted {count} bookmarks to '{args.output}'.")


if __name__ == "__main__":
    main()
