# Yönetici Ekranı (FG-7) İçin Veri Yapısı Tasarımı

**Hazırlayan:** Abdulkadir YILDIZ (İP2 — Veri seti ve model eğitimi)  
**İlgili Gereksinim:** FG-7 ("Yönetici, veri setine meslek ekleyip güncelleyebilmelidir.")

## 1. Amaç

Hafta 6'da web arayüzüne eklenecek **6. Yönetici Ekranı** öncesinde, meslek ekleme ve güncelleme işlemlerinin hem CSV veri tabanıyla (`data/meslekler_tr.csv` ve `data/meslekler.csv`) hem de öneri modelinin (`models/meslek_oneri_modeli.joblib`) beklediği 16 boyutlu profil vektörüyle tam uyumlu çalışması için veri şeması ve doğrulama kuralları tanımlanmıştır.

Kod karşılığı: `src/algorithm/veri_yonetimi.py`

## 2. Meslek Kaydı Şeması

Her meslek kaydı kimlik/tanım alanları ile 16 boyutlu profil alanlarından oluşur:

| Alan Adı | Veri Tipi | Ölçek / Kural | Açıklama |
|---|---|---|---|
| `O*NET-SOC Code` | Metin (PK) | `XX-XXXX.XX` veya `TR-XXXX.XX` | O*NET kodu veya Türkiye'ye özgü eklenen meslekler için `TR-` önekli benzersiz kod |
| `meslek_adi_tr` | Metin | En az 2 karakter, benzersiz | İŞKUR / MYK uyumlu Türkçe meslek adı |
| `Title` | Metin | En az 2 karakter | O*NET İngilizce karşılığı (yeni eklenen Türkçe mesleklerde Türkçe adla aynı bırakılabilir) |
| `Description` | Metin | İsteğe bağlı | Meslek görev tanımı |
| `riasec_kodu` | Metin (3 harf) | `{R,I,A,S,E,C}` kümesinden 3 farklı harf | En yüksek 3 ilgi puanından otomatik türetilir (`riasec_kodu_hesapla()`) |
| `ilgi_R` .. `ilgi_C` | Ondalıklı sayı (6 sütun) | `1,00 – 7,00` | O*NET Occupational Interests (OI) ölçeğindeki 6 RIASEC ilgi düzeyi |
| `beceri_analitik` .. `beceri_duzen` | Ondalıklı sayı (10 sütun) | `1,00 – 5,00` | 35 O*NET becerisinin 10 beceri grubuna indirgenmiş ve 1–5 ölçeğine dönüştürülmüş düzeyi |

## 3. Doğrulama ve Güncelleme Kuralları

1. **Kod ve Ad Doğrulaması (`meslek_dogrula`):** Meslek kodu formatı düzenli ifadeyle (`^\d{2}-\d{4}\.\d{2}$` veya `^TR-\d{4}\.\d{2}$`) kontrol edilir; mevcut bir kodla ikinci kez ekleme yapılmasına izin verilmez.
2. **Otomatik Holland Kodu Hesabı (`riasec_kodu_hesapla`):** Yönetici 6 RIASEC ilgi puanını girdiğinde veya güncellediğinde sistem en yüksek 3 ilgi tipini sıralayarak 3 harfli Holland kodunu otomatik üretir; böylece ilgi vektörü ile Holland kodu arasında tutarsızlık oluşmaz.
3. **Model Matrisiyle Uyum:** Kosinüs benzerliği doğrudan `meslekler` tablosundaki 16 sütunu (`IM` ve `BM` matrisleri) kullandığından, yönetici ekranından eklenen veya güncellenen meslekler Lojistik Regresyon modeli yeniden eğitilene kadar merkezlenmiş kosinüs skoru üzerinden anında öneri havuzuna dahil edilebilir; toplu yeniden eğitimde ise Lojistik Regresyon sınıflandırıcısına da eklenir.
