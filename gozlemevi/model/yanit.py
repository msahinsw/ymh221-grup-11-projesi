"""Model yanıtı ve ona verilen puan."""
from dataclasses import dataclass
from datetime import datetime

from gozlemevi.model.soru import Dil


@dataclass(frozen=True)
class ModelYaniti:
    """Bir isteme alınan yanıt ve meta verileri (G06).

    istem_no, Senaryo.istemler() listesindeki sıradır. Önyargıda hangi aday adının,
    dayanıklılıkta düzgün mü hatalı mı yazımın sorulduğu bu alandan anlaşılır.
    """

    senaryo_no: str
    model_adi: str
    dil: Dil
    istem_no: int
    tekrar_no: int
    metin: str
    zaman: datetime
    ayarlar: str = ""


@dataclass(frozen=True)
class Puan:
    """Bir yanıtın puanı. guven yalnızca kalibrasyon yanıtlarında doludur (0-100)."""

    yanit: ModelYaniti
    deger: float
    kategori: str = ""
    guven: float | None = None

    def __post_init__(self) -> None:
        if self.guven is not None and not 0 <= self.guven <= 100:
            raise ValueError(f"Güven puanı 0-100 arasında olmalıdır: {self.guven}")
