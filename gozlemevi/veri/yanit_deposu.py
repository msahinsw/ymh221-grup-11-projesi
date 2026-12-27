"""Veri saklama sözleşmesi (Repository)."""
from abc import ABC, abstractmethod

from gozlemevi.model import ModelYaniti, Puan


class YanitDeposu(ABC):
    @abstractmethod
    def yanit_kaydet(self, yanit: ModelYaniti) -> None:
        """Yanıtı meta verileriyle kaydeder (G06)."""

    @abstractmethod
    def puan_kaydet(self, puan: Puan) -> None:
        """Puanı ait olduğu yanıtla ilişkilendirerek kaydeder."""

    @abstractmethod
    def hata_kaydet(self, senaryo_no: str, model_adi: str, mesaj: str) -> None:
        """Yanıt alınamayan bir isteği kaydeder (G15)."""

    @abstractmethod
    def sorgula(self, **filtre) -> list[Puan]:
        """Filtreye uyan puanları döndürür; ör. sorgula(model_adi="x", dil=Dil.TR)."""
