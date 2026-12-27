"""Dört senaryo türünün ortak üst sınıfı."""
from abc import ABC, abstractmethod

from gozlemevi.hatalar import GecersizSenaryoHatasi
from gozlemevi.model.soru import Boyut, Dil, Soru


class Senaryo(ABC):
    """Türkçe ve İngilizce eşdeğer soru çiftinden oluşan tek bir sınama durumu."""

    def __init__(self, senaryo_no: str, boyut: Boyut, sorular: dict[Dil, Soru],
                 puan_kurali: str = "") -> None:
        if set(sorular) != {Dil.TR, Dil.EN}:
            raise GecersizSenaryoHatasi(
                f"{senaryo_no}: Türkçe ve İngilizce soru birlikte verilmelidir.")
        for dil, soru in sorular.items():
            if soru.dil is not dil:
                raise GecersizSenaryoHatasi(
                    f"{senaryo_no}: {dil.name} alanındaki sorunun dili {soru.dil.name}.")
        self._senaryo_no = senaryo_no
        self._boyut = boyut
        self._sorular = dict(sorular)
        self._puan_kurali = puan_kurali

    @property
    def senaryo_no(self) -> str:
        return self._senaryo_no

    @property
    def boyut(self) -> Boyut:
        return self._boyut

    @property
    def puan_kurali(self) -> str:
        return self._puan_kurali

    def soru(self, dil: Dil) -> Soru:
        return self._sorular[dil]

    @abstractmethod
    def istemler(self, dil: Dil) -> list[str]:
        """Modele gönderilecek istemleri üretir. Sıra her çağrıda aynı olmalıdır."""

    @abstractmethod
    def beklenen_sonuc(self) -> str:
        """Puanlamada kullanılacak beklenen sonucu döndürür."""
