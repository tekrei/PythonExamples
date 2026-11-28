#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.12"
# dependencies = []
# ///
"""Standalone example of fetching and parsing XML using Python's standard library."""

from urllib.request import urlopen
import xml.etree.ElementTree as ET

XML_URL = "https://www.w3schools.com/xml/cd_catalog.xml"


def main() -> None:
    with urlopen(XML_URL, timeout=10) as response:
        contents = response.read().decode("utf-8")

    root = ET.fromstring(contents)
    print(f"root: {root.tag} {root.attrib}")
    print("-" * 45)

    for element in root:
        print(f"child: {element.tag} {element.attrib} --> {(element.text or '').strip()}")
        for child in element:
            print(f"\tchild: {child.tag} {child.attrib} --> {(child.text or '').strip()}")
        print("-" * 45)


if __name__ == "__main__":
    main()
