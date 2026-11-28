#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.12"
# dependencies = []
# ///
"""Ogrenci ve OgrenciAraclar sınıflarının örnek kullanımını gösteren ana program."""

import sys
from pathlib import Path

APP_DIR = Path(__file__).resolve().parent
if str(APP_DIR) not in sys.path:
    sys.path.insert(0, str(APP_DIR))

from ogrenci_araclar import OgrenciAraclar


def main() -> None:
    veri_dosyasi = APP_DIR / "ogrenciler.txt"

    ogrenci_araclar = OgrenciAraclar()
    ogrenciler = ogrenci_araclar.ogrencileri_oku(veri_dosyasi)

    for ogrenci in ogrenciler:
        print(ogrenci)


if __name__ == "__main__":
    main()
