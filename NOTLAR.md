# Notlar: Ne denedim, ne yanlış gitti, nasıl düzelttim

## 1. gün

**Ne denedim:** Iris verisiyle Logistic Regression modelini eğittim ve accuracy 0.933 çıktı. Sonra ayarların sonucu nasıl etkilediğini görmek için iki deneme yaptım. İlkinde `max_iter` değerini 200'den 3'e düşürdüm, ikincisinde `random_state` değerini 42'den 7'ye değiştirdim.

**Ne yanlış gitti:** `max_iter=3` ile "lbfgs failed to converge" uyarısı aldım ve accuracy 0.867'ye düştü. En çok versicolor etkilendi, recall değeri 0.900'dan 0.700'e indi. `random_state=7` ile ise accuracy 1.0 çıktı, bu ilk bakışta kusursuz bir model gibi göründü.

**Nasıl düzelttim:** Uyarı, modelin öğrenmesini bitiremeden durduğunu gösteriyordu, bu yüzden `max_iter` değerini yeniden 200 yaptım. 1.0 sonucunun daha iyi bir modelden değil, test verisine ayrılan 30 çiçeğin değişmesinden geldiğini anladım. En yüksek sonucu seçmek yanıltıcı olacağı için `random_state=42` ayarında kaldım ve test verisinin küçük olmasını sınırlılık olarak yazdım.