from pathlib import Path

import joblib
from fastapi import FastAPI
from pydantic import BaseModel, Field

MODEL_YOLU = Path(__file__).parent / "model" / "model.joblib"

paket = joblib.load(MODEL_YOLU)
model = paket["model"]
siniflar = paket["siniflar"]

app = FastAPI(title="Iris Model Servisi", version="1.0")


class Cicek(BaseModel):
    canak_uzunluk: float = Field(gt=0, le=10, examples=[5.1])
    canak_genislik: float = Field(gt=0, le=10, examples=[3.5])
    tac_uzunluk: float = Field(gt=0, le=10, examples=[1.4])
    tac_genislik: float = Field(gt=0, le=10, examples=[0.2])


@app.get("/health")
def health():
    return {"durum": "calisiyor"}


@app.post("/predict")
def predict(cicek: Cicek):
    olcumler = [[
        cicek.canak_uzunluk,
        cicek.canak_genislik,
        cicek.tac_uzunluk,
        cicek.tac_genislik,
    ]]
    olasiliklar = model.predict_proba(olcumler)[0]
    en_yuksek = olasiliklar.argmax()
    return {
        "tahmin": siniflar[en_yuksek],
        "guven": round(float(olasiliklar[en_yuksek]), 3),
    }
