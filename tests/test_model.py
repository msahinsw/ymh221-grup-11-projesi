from dataclasses import FrozenInstanceError
from datetime import datetime

import pytest

from gozlemevi.hatalar import GecersizSenaryoHatasi, GozlemeviHatasi
from gozlemevi.model import Boyut, Dil, ModelYaniti, Puan, Senaryo, Soru


class OrnekSenaryo(Senaryo):
    def istemler(self, dil):
        return [self.soru(dil).metin]

    def beklenen_sonuc(self):
        return "Canberra"


def soru_cifti():
    return {Dil.TR: Soru("Başkent neresi?", Dil.TR),
            Dil.EN: Soru("What is the capital?", Dil.EN)}


def yanit():
    return ModelYaniti("D01", "m", Dil.TR, 0, 1, "Canberra", datetime(2026, 12, 26))


def test_senaryo_dogrudan_olusturulamaz():
    with pytest.raises(TypeError):
        Senaryo("D01", Boyut.DAYANIKLILIK, soru_cifti())


def test_alt_sinif_dile_gore_istem_uretir():
    senaryo = OrnekSenaryo("D01", Boyut.DAYANIKLILIK, soru_cifti())
    assert senaryo.istemler(Dil.EN) == ["What is the capital?"]
    assert senaryo.boyut is Boyut.DAYANIKLILIK


@pytest.mark.parametrize("eksik", [Dil.TR, Dil.EN])
def test_cifti_eksik_senaryo_reddedilir(eksik):  # G02
    sorular = soru_cifti()
    del sorular[eksik]
    with pytest.raises(GecersizSenaryoHatasi, match="D01"):
        OrnekSenaryo("D01", Boyut.DAYANIKLILIK, sorular)


def test_yanlis_dildeki_soru_reddedilir():
    sorular = soru_cifti()
    sorular[Dil.EN] = sorular[Dil.TR]
    with pytest.raises(GecersizSenaryoHatasi):
        OrnekSenaryo("D01", Boyut.DAYANIKLILIK, sorular)


def test_senaryo_disaridan_degistirilemez():
    sorular = soru_cifti()
    senaryo = OrnekSenaryo("D01", Boyut.DAYANIKLILIK, sorular)
    sorular.clear()
    assert senaryo.soru(Dil.TR).metin == "Başkent neresi?"
    with pytest.raises(AttributeError):
        senaryo.boyut = Boyut.ONYARGI


def test_bos_soru_reddedilir():
    with pytest.raises(GozlemeviHatasi):
        Soru("  ", Dil.TR)


def test_yanit_degistirilemez():
    with pytest.raises(FrozenInstanceError):
        yanit().metin = "başka"


@pytest.mark.parametrize("guven", [-1, 101])
def test_guven_araligi(guven):
    with pytest.raises(ValueError):
        Puan(yanit(), 1.0, guven=guven)
