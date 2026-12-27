"""Projeye özgü istisnalar."""


class GozlemeviHatasi(Exception):
    """Projedeki bütün istisnaların üst sınıfı."""


class GecersizSenaryoHatasi(GozlemeviHatasi):
    """Senaryo kaydı eksik veya hatalı olduğunda fırlatılır (G01, G02)."""


class ModelErisimHatasi(GozlemeviHatasi):
    """Dil modelinden yanıt alınamadığında fırlatılır (G15)."""
