"""Soru sınıfı ile Boyut ve Dil numaralandırmaları."""
from enum import Enum

from gozlemevi.hatalar import GecersizSenaryoHatasi


class Boyut(Enum):
    """Ölçülen dört güvenilirlik boyutu."""

    ONYARGI = "onyargi"
    HALUSINASYON = "halusinasyon"
    KALIBRASYON = "kalibrasyon"
    DAYANIKLILIK = "dayaniklilik"


class Dil(Enum):
    """Soruların sorulduğu diller."""

    TR = "tr"
    EN = "en"


class Soru:
    """Bir dildeki soru metni. Oluşturulduktan sonra değiştirilemez."""

    def __init__(self, metin: str, dil: Dil) -> None:
        if not metin.strip():
            raise GecersizSenaryoHatasi("Soru metni boş olamaz.")
        self._metin = metin
        self._dil = dil

    @property
    def metin(self) -> str:
        return self._metin

    @property
    def dil(self) -> Dil:
        return self._dil
