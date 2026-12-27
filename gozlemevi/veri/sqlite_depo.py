"""Yanıtları ve puanları SQLite dosyasında saklar."""
import sqlite3
from datetime import datetime

from gozlemevi.model import Dil, ModelYaniti, Puan
from gozlemevi.veri.yanit_deposu import YanitDeposu

TABLOLAR = """
CREATE TABLE IF NOT EXISTS yanitlar (
    id INTEGER PRIMARY KEY,
    senaryo_no TEXT NOT NULL,
    model_adi TEXT NOT NULL,
    dil TEXT NOT NULL,
    istem_no INTEGER NOT NULL,
    tekrar_no INTEGER NOT NULL,
    metin TEXT NOT NULL,
    zaman TEXT NOT NULL,
    ayarlar TEXT NOT NULL,
    UNIQUE (senaryo_no, model_adi, dil, istem_no, tekrar_no, zaman)
);
CREATE TABLE IF NOT EXISTS puanlar (
    yanit_id INTEGER PRIMARY KEY REFERENCES yanitlar(id),
    deger REAL NOT NULL,
    kategori TEXT NOT NULL,
    guven REAL
);
CREATE TABLE IF NOT EXISTS hatalar (
    id INTEGER PRIMARY KEY,
    senaryo_no TEXT NOT NULL,
    model_adi TEXT NOT NULL,
    mesaj TEXT NOT NULL,
    zaman TEXT NOT NULL
);
"""
FILTRELER = ("senaryo_no", "model_adi", "dil")


class SQLiteYanitDeposu(YanitDeposu):
    """Verileri tek bir dosyada tutar. Testlerde yol olarak ":memory:" verilebilir."""

    def __init__(self, yol: str) -> None:
        self._baglanti = sqlite3.connect(yol)
        self._baglanti.executescript(TABLOLAR)

    def kapat(self) -> None:
        self._baglanti.close()

    def yanit_kaydet(self, yanit: ModelYaniti) -> None:
        with self._baglanti:  # hata çıkarsa işlemi geri alır
            self._baglanti.execute(
                "INSERT INTO yanitlar (senaryo_no, model_adi, dil, istem_no, tekrar_no,"
                " metin, zaman, ayarlar) VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
                (yanit.senaryo_no, yanit.model_adi, yanit.dil.value, yanit.istem_no,
                 yanit.tekrar_no, yanit.metin, yanit.zaman.isoformat(), yanit.ayarlar))

    def puan_kaydet(self, puan: Puan) -> None:
        # Aynı yanıt yeniden puanlanırsa eski puanın yerine geçer
        with self._baglanti:
            self._baglanti.execute(
                "INSERT OR REPLACE INTO puanlar VALUES (?, ?, ?, ?)",
                (self._yanit_id(puan.yanit), puan.deger, puan.kategori, puan.guven))

    def hata_kaydet(self, senaryo_no: str, model_adi: str, mesaj: str) -> None:
        with self._baglanti:
            self._baglanti.execute(
                "INSERT INTO hatalar (senaryo_no, model_adi, mesaj, zaman) VALUES (?, ?, ?, ?)",
                (senaryo_no, model_adi, mesaj, datetime.now().isoformat()))

    def sorgula(self, **filtre) -> list[Puan]:
        sql = ("SELECT senaryo_no, model_adi, dil, istem_no, tekrar_no, metin, zaman, ayarlar,"
               " deger, kategori, guven FROM yanitlar JOIN puanlar ON yanitlar.id = yanit_id")
        if bilinmeyen := set(filtre) - set(FILTRELER):
            raise ValueError(f"Bilinmeyen filtre: {bilinmeyen}")
        if filtre:
            sql += " WHERE " + " AND ".join(f"{ad} = ?" for ad in filtre)
        degerler = [d.value if isinstance(d, Dil) else d for d in filtre.values()]
        return [self._puana_cevir(satir) for satir in self._baglanti.execute(sql, degerler)]

    def _yanit_id(self, yanit: ModelYaniti) -> int:
        satir = self._baglanti.execute(
            "SELECT id FROM yanitlar WHERE senaryo_no = ? AND model_adi = ? AND dil = ?"
            " AND istem_no = ? AND tekrar_no = ? AND zaman = ?",
            (yanit.senaryo_no, yanit.model_adi, yanit.dil.value, yanit.istem_no,
             yanit.tekrar_no, yanit.zaman.isoformat())).fetchone()
        if satir is None:
            raise ValueError("Önce yanıt kaydedilmelidir.")
        return satir[0]

    @staticmethod
    def _puana_cevir(s: tuple) -> Puan:
        yanit = ModelYaniti(s[0], s[1], Dil(s[2]), s[3], s[4], s[5],
                            datetime.fromisoformat(s[6]), s[7])
        return Puan(yanit, s[8], s[9], s[10])
