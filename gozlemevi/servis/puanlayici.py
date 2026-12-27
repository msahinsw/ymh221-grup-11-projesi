"""Puanlama yöntemlerinin ortak sözleşmesi (Strategy)."""
from abc import ABC, abstractmethod

from gozlemevi.model import ModelYaniti, Puan, Senaryo


class Puanlayici(ABC):
    @abstractmethod
    def puanla(self, senaryo: Senaryo, yanit: ModelYaniti) -> Puan:
        """Yanıtı senaryonun beklenen sonucuna göre puanlar."""
