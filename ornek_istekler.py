import json
from pathlib import Path

from fastapi.testclient import TestClient

from app import app

CIKTI = Path(__file__).parent / "outputs"

ISTEKLER = {
    "basarili": {
        "canak_uzunluk": 5.1, "canak_genislik": 3.5,
        "tac_uzunluk": 1.4, "tac_genislik": 0.2,
    },
    "hatali_girdi": {
        "canak_uzunluk": "uzun", "canak_genislik": 3.5,
        "tac_uzunluk": 1.4, "tac_genislik": 0.2,
    },
    "eksik_alan": {
        "canak_uzunluk": 5.1, "canak_genislik": 3.5,
        "tac_uzunluk": 1.4,
    },
}


def istekleri_gonder():
    istemci = TestClient(app)
    sonuclar = []
    for ad, veri in ISTEKLER.items():
        yanit = istemci.post("/predict", json=veri)
        sonuclar.append({
            "ornek": ad,
            "istek": veri,
            "durum_kodu": yanit.status_code,
            "yanit": yanit.json(),
        })
    return sonuclar


def main():
    CIKTI.mkdir(exist_ok=True)
    sonuclar = istekleri_gonder()
    with open(CIKTI / "ornek_istekler.json", "w", encoding="utf-8") as dosya:
        json.dump(sonuclar, dosya, ensure_ascii=False, indent=2)
    for sonuc in sonuclar:
        print(sonuc["ornek"], "->", sonuc["durum_kodu"])


if __name__ == "__main__":
    main()
