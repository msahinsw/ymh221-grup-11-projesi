"""Testlerde gerçek model yerine kullanılan istemci (G16)."""
from gozlemevi.hatalar import ModelErisimHatasi
from gozlemevi.istemciler.temel import ModelIstemcisi


class SahteIstemci(ModelIstemcisi):
    """Önceden tanımlı yanıtları döndürür; internete bağlanmaz."""

    def __init__(self, yanitlar: dict[str, str], ad: str = "sahte-model") -> None:
        self._yanitlar = dict(yanitlar)
        self._ad = ad

    @property
    def ad(self) -> str:
        return self._ad

    def yanit_al(self, istem: str) -> str:
        try:
            return self._yanitlar[istem]
        except KeyError:
            raise ModelErisimHatasi(f"Tanımlı yanıt yok: {istem!r}") from None
