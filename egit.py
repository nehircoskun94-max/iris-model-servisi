from pathlib import Path

import joblib
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from sklearn.datasets import load_iris
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import ConfusionMatrixDisplay, classification_report
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

KLASOR = Path(__file__).parent
MODEL_YOLU = KLASOR / "model" / "model.joblib"
CIKTI = KLASOR / "outputs"


def model_egit(X_train, y_train):
    model = make_pipeline(StandardScaler(), LogisticRegression(max_iter=200))
    model.fit(X_train, y_train)
    return model


def sonuclari_kaydet(model, X_test, y_test, sinif_adlari):
    tahmin = model.predict(X_test)

    rapor = classification_report(
        y_test, tahmin, target_names=sinif_adlari, output_dict=True
    )
    dogruluk = rapor.pop("accuracy")
    tablo = pd.DataFrame(rapor).T.round(3)
    tablo["accuracy"] = round(dogruluk, 3)
    tablo.to_csv(CIKTI / "metrikler.csv", index_label="sinif")

    ConfusionMatrixDisplay.from_predictions(
        y_test, tahmin, display_labels=sinif_adlari, cmap="Blues"
    )
    plt.title("Karışıklık matrisi (test verisi)")
    plt.xlabel("Tahmin edilen tür")
    plt.ylabel("Gerçek tür")
    plt.tight_layout()
    plt.savefig(CIKTI / "karisiklik_matrisi.png", dpi=150)
    plt.close()
    return tablo


def main():
    MODEL_YOLU.parent.mkdir(exist_ok=True)
    CIKTI.mkdir(exist_ok=True)

    iris = load_iris()
    X_train, X_test, y_train, y_test = train_test_split(
        iris.data, iris.target, test_size=0.2, random_state=42, stratify=iris.target
    )

    model = model_egit(X_train, y_train)
    tablo = sonuclari_kaydet(model, X_test, y_test, iris.target_names)

    joblib.dump({"model": model, "siniflar": iris.target_names.tolist()}, MODEL_YOLU)

    print(tablo)
    print("Model kaydedildi:", MODEL_YOLU.name)


if __name__ == "__main__":
    main()
