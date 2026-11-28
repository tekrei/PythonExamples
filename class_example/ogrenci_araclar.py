"""Dosyadan öğrenci verilerini okuyup Ogrenci nesnelerine dönüştüren yardımcı sınıf."""

from pathlib import Path

from ogrenci import Ogrenci


class OgrenciAraclar:
    """Öğrenci kayıt dosyalarını ayrıştıran yardımcı araç sınıfı."""

    def ogrencileri_oku(self, dosya_yolu: Path | str) -> list[Ogrenci]:
        """Verilen dosyadaki satırları okur ve Ogrenci nesnelerinden oluşan bir liste döndürür."""
        ogrenciler: list[Ogrenci] = []

        with open(dosya_yolu, "r", encoding="utf-8") as dosya:
            for satir in dosya:
                temiz_satir = satir.strip()
                if temiz_satir:
                    ogrenciler.append(self.__ogrenci_uret(temiz_satir))

        return ogrenciler

    def __ogrenci_uret(self, ogrenci_bilgisi: str) -> Ogrenci:
        """Sekme (\t) ile ayrılmış metin satırından Ogrenci nesnesi üretir."""
        tokenler = ogrenci_bilgisi.split("\t")
        if len(tokenler) != 4:
            raise ValueError(
                f"Beklenen 4 alan yerine {len(tokenler)} alan bulundu: {ogrenci_bilgisi}"
            )
        return Ogrenci(tokenler[0], tokenler[1], tokenler[2], tokenler[3])
