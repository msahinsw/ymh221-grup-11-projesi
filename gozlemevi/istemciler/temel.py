"""Dil modeli istemcilerinin ortak sözleşmesi (Strategy)."""
from abc import ABC, abstractmethod


class ModelIstemcisi(ABC):
    """Yeni bir model eklemek için bu sınıfı genişletmek yeterlidir (G14)."""

    @property
    @abstractmethod
    def ad(self) -> str:
        """Kayıtlarda görünecek model adı."""

    @property
    def ayarlar(self) -> str:
        """Yanıtla birlikte kaydedilecek model ayarları, ör. "sicaklik=0" (G06)."""
        return ""

    @abstractmethod
    def yanit_al(self, istem: str) -> str:
        """İstemi modele gönderir. Yanıt alınamazsa ModelErisimHatasi fırlatır."""
