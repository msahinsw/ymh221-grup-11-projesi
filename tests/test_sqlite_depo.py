import sqlite3
from datetime import datetime

import pytest

from gozlemevi.model import Dil, ModelYaniti, Puan
from gozlemevi.veri import SQLiteYanitDeposu


@pytest.fixture
def depo():
    depo = SQLiteYanitDeposu(":memory:")
    yield depo
    depo.kapat()


def yanit(model="model-A", dil=Dil.TR, istem_no=0, metin="85"):
    return ModelYaniti("O01", model, dil, istem_no, 1, metin, datetime(2027, 1, 11, 10, 30), "sicaklik=0")


def kaydet(depo, puan):
    depo.yanit_kaydet(puan.yanit)
    depo.puan_kaydet(puan)


def test_kaydedilen_puan_yanitiyla_geri_gelir(depo):  # G06
    puan = Puan(yanit(), 85.0, "puan", guven=90)
    kaydet(depo, puan)
    assert depo.sorgula() == [puan]


def test_filtreler_birlikte_calisir(depo):
    aranan = Puan(yanit(), 85.0)
    for puan in (aranan, Puan(yanit(model="model-B"), 70.0), Puan(yanit(dil=Dil.EN), 80.0)):
        kaydet(depo, puan)
    assert depo.sorgula(model_adi="model-A", dil=Dil.TR) == [aranan]
    assert len(depo.sorgula(model_adi="model-A")) == 2


def test_bilinmeyen_filtre_reddedilir(depo):
    with pytest.raises(ValueError):
        depo.sorgula(renk="mavi")


def test_yaniti_olmayan_puan_reddedilir(depo):
    with pytest.raises(ValueError):
        depo.puan_kaydet(Puan(yanit(), 85.0))


def test_yeniden_puanlama_eskisinin_yerine_gecer(depo):
    kaydet(depo, Puan(yanit(), 0.0))
    depo.puan_kaydet(Puan(yanit(), 1.0))
    assert [p.deger for p in depo.sorgula()] == [1.0]


def test_ayni_yanit_iki_kez_kaydedilemez(depo):
    depo.yanit_kaydet(yanit())
    with pytest.raises(sqlite3.IntegrityError):
        depo.yanit_kaydet(yanit())


def test_tirnakli_yanit_komutu_bozmaz(depo):
    puan = Puan(yanit(metin="Ankara'nın'); DROP TABLE yanitlar; --"), 0.0)
    kaydet(depo, puan)
    assert depo.sorgula() == [puan]


def test_veriler_program_kapaninca_silinmez(tmp_path):
    yol = str(tmp_path / "olcum.db")
    ilk = SQLiteYanitDeposu(yol)
    kaydet(ilk, Puan(yanit(), 85.0))
    ilk.hata_kaydet("O02", "model-A", "Zaman aşımı")
    ilk.kapat()

    ikinci = SQLiteYanitDeposu(yol)
    assert len(ikinci.sorgula()) == 1
    ikinci.kapat()

    baglanti = sqlite3.connect(yol)
    assert baglanti.execute("SELECT senaryo_no, mesaj FROM hatalar").fetchall() == [("O02", "Zaman aşımı")]  # G15
    baglanti.close()
