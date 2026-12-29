# FastAPI ile Model Servisi

BTO 221 – Bulut Bilişim ve Yapay Zekâ | Konu 17 | Nehir Coşkun

## Problem

Eğitilmiş bir model, yalnızca eğitildiği dosyada kaldığında başka programlar onu kullanamaz. Bu proje, çiçek ölçülerinden Iris türünü tahmin eden bir modeli FastAPI ile web servisine dönüştürür. Hatalı veya eksik veri modele ulaşmadan reddedilir.

## Veri kaynağı

- Iris veri seti: 150 çiçek, 4 ölçü (cm), 3 tür. Kişisel veri içermez.
- Kaynak: https://archive.ics.uci.edu/dataset/53/iris
- Veri, scikit-learn içindeki `load_iris()` ile yüklenir, ayrıca indirmek gerekmez: https://scikit-learn.org/stable/modules/generated/sklearn.datasets.load_iris.html

## Çalıştırma

```bash
pip install -r requirements.txt
python egit.py               # modeli eğitir, metrikleri kaydeder
python ornek_istekler.py     # 3 örnek isteği gönderir, yanıtları kaydeder
uvicorn app:app --reload     # servisi başlatır
```

Servis açıldıktan sonra test sayfası: http://127.0.0.1:8000/docs

## Uç noktalar

| Adres | Yöntem | Görev |
|---|---|---|
| `/health` | GET | Servisin çalıştığını bildirir |
| `/predict` | POST | 4 ölçüyü alır, tür tahminini ve güveni döndürür |

## Akış şeması

![Akış şeması](docs/akis_semasi.png)

## Sonuçlar

Model: StandardScaler + Logistic Regression. Verinin %80'i eğitim, %20'si (30 çiçek) test için kullanıldı.

| Sınıf | Precision | Recall | F1 |
|---|---|---|---|
| setosa | 1.000 | 1.000 | 1.000 |
| versicolor | 0.900 | 0.900 | 0.900 |
| virginica | 0.900 | 0.900 | 0.900 |
| **Makro ortalama** | **0.933** | **0.933** | **0.933** |

Accuracy 0.933. Model 30 çiçeğin 28'ini doğru bildi. İki hata da versicolor ile virginica arasında, setosa ise hiç karışmadı.

![Karışıklık matrisi](outputs/karisiklik_matrisi.png)

### Örnek istekler

| Örnek | Durum kodu | Sonuç |
|---|---|---|
| Başarılı | 200 | setosa, güven 0.981 |
| Hatalı girdi (`"uzun"`) | 422 | Geçerli bir sayı olmalı |
| Eksik alan (`tac_genislik` yok) | 422 | Alan zorunlu |

Yanıtların tamamı: [outputs/ornek_istekler.json](outputs/ornek_istekler.json)

### Swagger ekranı

![Swagger](docs/swagger.png)

## Sınırlılıklar

1. Veri küçüktür. Test kümesinde 30 çiçek olduğu için tek bir hata accuracy değerini yaklaşık 3 puan değiştirir.
2. Model yalnızca 3 Iris türünü tanır. Başka bir çiçeğin ölçüleri girilse bile bu 3 türden birini söyler.
3. Güven değeri her zaman güvenilir değildir. Kurallara uyan ama gerçekçi olmayan ölçülerde (ör. 10, 10, 0.1, 10) model 1.0 güvenle virginica dedi.
4. Serviste kimlik doğrulama ve istek sınırı yoktur, bu hâliyle yalnızca yerel kullanım içindir.
