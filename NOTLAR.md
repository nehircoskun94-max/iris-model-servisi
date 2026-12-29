# Notlar: Ne denedim, ne yanlış gitti, nasıl düzelttim

## 1. gün

**Ne denedim:** Iris verisiyle Logistic Regression modelini eğittim ve accuracy 0.933 çıktı. Sonra ayarların sonucu nasıl etkilediğini görmek için iki deneme yaptım. İlkinde `max_iter` değerini 200'den 3'e düşürdüm, ikincisinde `random_state` değerini 42'den 7'ye değiştirdim.

**Ne yanlış gitti:** `max_iter=3` ile "lbfgs failed to converge" uyarısı aldım ve accuracy 0.867'ye düştü. En çok versicolor etkilendi, recall değeri 0.900'dan 0.700'e indi. `random_state=7` ile ise accuracy 1.0 çıktı, bu ilk bakışta kusursuz bir model gibi göründü.

**Nasıl düzelttim:** Uyarı, modelin öğrenmesini bitiremeden durduğunu gösteriyordu, bu yüzden `max_iter` değerini yeniden 200 yaptım. 1.0 sonucunun daha iyi bir modelden değil, test verisine ayrılan 30 çiçeğin değişmesinden geldiğini anladım. En yüksek sonucu seçmek yanıltıcı olacağı için `random_state=42` ayarında kaldım ve test verisinin küçük olmasını sınırlılık olarak yazdım.


## 2. gün

**Ne denedim:** Modeli FastAPI ile servise dönüştürdüm ve `/docs` sayfasından denedim. Örnek ölçülerle setosa sonucunu 0.981 güvenle aldım. Sonra bir alana sayı yerine "uzun" yazdım, ardından gerçekte olmayan bir çiçeğin ölçülerini (10, 10, 0.1, 10) gönderdim.

**Ne yanlış gitti:** "uzun" yazınca servis 422 döndürdü, bu beklediğim sonuçtu. Gerçekçi olmayan ölçüler ise doğrulamadan geçti ve model 1.0 güvenle virginica dedi. Ayrıca ilk gün notlarımı kaydetmeden commit attığım için GitHub'a boş şablonun gittiğini fark ettim. Akış şememin ilk hâlinde de Evet/Hayır yazıları eksikti.

**Nasıl düzelttim:** Doğrulamanın yalnızca sayı türünü ve aralığını kontrol ettiğini, ölçülerin gerçekçi olup olmadığına bakmadığını anladım ve bunu README'de sınırlılık olarak belirttim. Boş notları `git diff` ile bulup dolu hâlini yeniden gönderdim. Akış şemasına Evet/Hayır yazılarını ekledim.