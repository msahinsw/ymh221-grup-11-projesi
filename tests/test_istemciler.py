import pytest

from gozlemevi.hatalar import ModelErisimHatasi
from gozlemevi.istemciler import ModelIstemcisi, SahteIstemci


def test_sahte_istemci_tanimli_yaniti_dondurur():
    istemci = SahteIstemci({"Soru?": "Cevap"}, ad="deneme")
    assert isinstance(istemci, ModelIstemcisi)
    assert istemci.ad == "deneme"
    assert istemci.yanit_al("Soru?") == "Cevap"


def test_tanimsiz_istem_erisim_hatasi_verir():
    with pytest.raises(ModelErisimHatasi):
        SahteIstemci({}).yanit_al("Bilinmeyen")
