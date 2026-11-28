#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.12"
# dependencies = [
#     "defusedxml>=0.7.1",
# ]
# ///
"""Standalone example of fetching and parsing XML safely using defusedxml and scheme checks."""

from urllib.parse import urlparse
from urllib.request import urlopen

from defusedxml import ElementTree as DefusedET

XML_URL = "https://www.w3schools.com/xml/cd_catalog.xml"


def fetch_xml(url: str, timeout: float = 10.0) -> str:
    parsed = urlparse(url)
    if parsed.scheme not in {"http", "https"}:
        raise ValueError(f"Unsupported URL scheme: {parsed.scheme!r}")

    with urlopen(url, timeout=timeout) as response:  # nosec B310 - scheme is strictly validated to http/https
        return response.read().decode("utf-8")


def main() -> None:
    contents = fetch_xml(XML_URL, timeout=10)
    root = DefusedET.fromstring(contents)
    print(f"root: {root.tag} {root.attrib}")
    print("-" * 45)

    for element in root:
        print(f"child: {element.tag} {element.attrib} --> {(element.text or '').strip()}")
        for child in element:
            print(f"\tchild: {child.tag} {child.attrib} --> {(child.text or '').strip()}")
        print("-" * 45)


if __name__ == "__main__":
    main()
