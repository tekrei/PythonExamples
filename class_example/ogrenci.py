"""Öğrenci bilgilerini tutan sınıf tanımı (OOP ve kapsülleme örneği)."""


class Ogrenci:
    """Bir öğrenciye ait temel bilgileri temsil eder."""

    def __init__(self, numara: str, isim: str, sinif: str, giris_yili: str) -> None:
        self.__numara = numara
        self.__isim = isim
        self.__sinif = sinif
        self.__giris_yili = giris_yili

    @property
    def numara(self) -> str:
        return self.__numara

    @property
    def isim(self) -> str:
        return self.__isim

    @property
    def sinif(self) -> str:
        return self.__sinif

    @property
    def giris_yili(self) -> str:
        return self.__giris_yili

    def __str__(self) -> str:
        """Nesne print() ile yazdırıldığında okunabilir metin döndürür."""
        return f"{self.__numara} - {self.__isim} ({self.__sinif}. Sınıf, Giriş: {self.__giris_yili})"
