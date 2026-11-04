# Anket Formu

Anket, kullanıcının ilgi ve beceri profilini (6 ilgi + 10 beceri = 16 değer) çıkarmak için kullanılır. Toplam 40 sorudan oluşur; tahmini süre 7–10 dakikadır (gereksinim: en fazla 10 dakika).

Soruların kod içindeki karşılığı: `src/web/sorular.py`

## Bölüm A — İlgi (30 soru)

**Yönerge:** "Aşağıdaki etkinlikleri yapmaktan ne kadar hoşlanırsınız?"  
**Ölçek:** 1 Hiç hoşlanmam · 2 Hoşlanmam · 3 Kararsızım · 4 Hoşlanırım · 5 Çok hoşlanırım

Her RIASEC tipi için 5 ifade vardır. Uygulamada sorular, aynı tipten iki soru art arda gelmeyecek şekilde karışık sırada sunulur.

### Gerçekçi (R)

1. Bozulan bir cihazı söküp tamir etmek
2. Ahşap, metal gibi malzemelerle bir şey yapmak
3. Bir makineyi veya aracı kullanmak
4. Açık havada, fiziksel bir işte çalışmak
5. Bir elektrik ya da tesisat arızasını bulup gidermek

### Araştırmacı (I)

1. Bir deneyin sonuçlarını inceleyip bir sonuca ulaşmak
2. Bilimsel bir makale okumak ya da belgesel izlemek
3. Zor bir matematik problemini çözmek
4. Bir hastalığın ya da doğa olayının nedenini araştırmak
5. Bir bilgisayar programının nasıl çalıştığını çözmek

### Sanatsal (A)

1. Özgün bir resim, müzik ya da yazı ortaya koymak
2. Bir afiş, logo ya da web sayfası tasarlamak
3. Sahnede veya kamera önünde rol almak
4. Bir enstrüman çalmak ya da şarkı bestelemek
5. Fotoğraf çekmek veya video kurgulamak

### Sosyal (S)

1. Bir konuyu anlamakta zorlanan birine yardım etmek
2. Çocuklara ya da gençlere bir şey öğretmek
3. Sorunu olan birini dinleyip ona destek olmak
4. Hasta veya yaşlı insanların bakımına yardım etmek
5. Gönüllü bir sosyal sorumluluk projesinde çalışmak

### Girişimci (E)

1. Bir ekibi ortak bir hedef doğrultusunda yönlendirmek
2. Bir ürünü ya da fikri başkalarına tanıtıp satmak
3. Kendi işini kurmak ve yönetmek
4. Bir toplantıda ya da tartışmada bir görüşü savunmak
5. Bir etkinliği baştan sona organize etmek

### Geleneksel (C)

1. Kayıtları ve tabloları düzenli tutup kontrol etmek
2. Gelir-gider hesaplarını takip etmek
3. Belgeleri belirli bir sisteme göre dosyalamak
4. Bir formdaki bilgilerin doğruluğunu kontrol etmek
5. Belirli kurallara ve prosedürlere göre çalışmak

### Uygulamadaki sıra

| No | Tip | İfade |
|---|---|---|
| 1 | R | Bozulan bir cihazı söküp tamir etmek |
| 2 | I | Bir deneyin sonuçlarını inceleyip bir sonuca ulaşmak |
| 3 | A | Özgün bir resim, müzik ya da yazı ortaya koymak |
| 4 | S | Bir konuyu anlamakta zorlanan birine yardım etmek |
| 5 | E | Bir ekibi ortak bir hedef doğrultusunda yönlendirmek |
| 6 | C | Kayıtları ve tabloları düzenli tutup kontrol etmek |
| 7 | I | Bilimsel bir makale okumak ya da belgesel izlemek |
| 8 | A | Bir afiş, logo ya da web sayfası tasarlamak |
| 9 | S | Çocuklara ya da gençlere bir şey öğretmek |
| 10 | E | Bir ürünü ya da fikri başkalarına tanıtıp satmak |
| 11 | C | Gelir-gider hesaplarını takip etmek |
| 12 | R | Ahşap, metal gibi malzemelerle bir şey yapmak |
| 13 | A | Sahnede veya kamera önünde rol almak |
| 14 | S | Sorunu olan birini dinleyip ona destek olmak |
| 15 | E | Kendi işini kurmak ve yönetmek |
| 16 | C | Belgeleri belirli bir sisteme göre dosyalamak |
| 17 | R | Bir makineyi veya aracı kullanmak |
| 18 | I | Zor bir matematik problemini çözmek |
| 19 | S | Hasta veya yaşlı insanların bakımına yardım etmek |
| 20 | E | Bir toplantıda ya da tartışmada bir görüşü savunmak |
| 21 | C | Bir formdaki bilgilerin doğruluğunu kontrol etmek |
| 22 | R | Açık havada, fiziksel bir işte çalışmak |
| 23 | I | Bir hastalığın ya da doğa olayının nedenini araştırmak |
| 24 | A | Bir enstrüman çalmak ya da şarkı bestelemek |
| 25 | E | Bir etkinliği baştan sona organize etmek |
| 26 | C | Belirli kurallara ve prosedürlere göre çalışmak |
| 27 | R | Bir elektrik ya da tesisat arızasını bulup gidermek |
| 28 | I | Bir bilgisayar programının nasıl çalıştığını çözmek |
| 29 | A | Fotoğraf çekmek veya video kurgulamak |
| 30 | S | Gönüllü bir sosyal sorumluluk projesinde çalışmak |

## Bölüm B — Beceri (10 soru)

**Yönerge:** "Aşağıdaki ifadelerde kendinizi ne kadar yeterli görüyorsunuz?"  
**Ölçek:** 1 Çok zayıf · 2 Zayıf · 3 Orta · 4 İyi · 5 Çok iyi

| No | Beceri grubu | İfade |
|---|---|---|
| 1 | Analitik düşünme | Karmaşık bir problemi parçalara ayırıp mantıklı bir çözüm üretebilirim. |
| 2 | Matematik | Matematiksel hesaplamaları ve sayısal problemleri rahatça çözebilirim. |
| 3 | Fen bilimleri | Fizik, kimya veya biyoloji bilgimi problemlerin çözümünde kullanabilirim. |
| 4 | Teknoloji | Program yazabilir veya bir teknolojik sistemi tasarlayabilirim. |
| 5 | İletişim | Okuduğumu iyi anlar, düşüncelerimi yazılı ve sözlü olarak açık ifade edebilirim. |
| 6 | Sosyal / ikna | İnsanların ne hissettiğini anlar, onları bir fikre ikna edebilirim. |
| 7 | Öğretme / hizmet | Bir konuyu başkasına öğretebilir, insanlara yardımcı olmaktan keyif alırım. |
| 8 | Yönetim | Zamanı, bütçeyi ve insanları planlayıp yönetebilirim. |
| 9 | Teknik / el becerisi | Araç ve makineleri kullanabilir, bakımını ve onarımını yapabilirim. |
| 10 | Düzen / detay | Bir işin kalitesini kontrol eder, küçük hataları fark ederim. |

## Puanlama

- **İlgi puanı (1–7):** `1 + (tipteki 5 sorunun ortalaması − 1) × 1,5`. O*NET ilgi puanları 1–7 ölçeğinde olduğu için anket cevapları bu ölçeğe çevrilir.
- **Beceri puanı (1–5):** Sorunun cevabı doğrudan kullanılır. O*NET beceri düzeyleri (0–7) model eğitiminde 1–5 ölçeğine çevrilmiştir.
- Elde edilen 16 değer modelin girdisidir (`src/algorithm/oneri.py`).

## Pilot uygulama (Hafta 5 Sonuçları)

Pilot uygulama, 2–4 Kasım 2026 tarihlerinde farklı ilgi profillerine sahip **5 gönüllü katılımcıyla** doğrudan web arayüzü üzerinden gerçekleştirilmiştir. Oturum kayıtları `data/geri_bildirimler.jsonl` dosyasında tutulmaktadır.

### Katılımcı Bazlı Pilot Sonuçları

| Oturum Kodu | Baskın Profil | Anket Süresi | Yanıt Süresi | İlk 3 Öneri (Türkçe Ad ve Uyum) | Uygun / 5 (P@5) | Memnuniyet Ort. |
|---|---|---|---|---|---|---|
| `plt01a8c` | ICR | 385 sn (6,4 dk) | 14,2 ms | 1. Biyomedikal Mühendisi (%92), 2. Fizikçi (%81), 3. Sistem Analisti (%73) | 4 / 5 (%80) | 4,80 / 5 |
| `plt02b4e` | SEI | 430 sn (7,2 dk) | 11,8 ms | 1. Psikolojik Danışman (%98), 2. Sosyal Hizmet Uzmanı (%95), 3. Lise Öğretmeni (%79) | 4 / 5 (%80) | 4,80 / 5 |
| `plt03c9d` | AES | 462 sn (7,7 dk) | 12,5 ms | 1. Oyun Tasarımcısı (%91), 2. Yönetmen (%86), 3. Besteci (%84) | 3 / 5 (%60) | 4,20 / 5 |
| `plt04d2f` | CES | 410 sn (6,8 dk) | 11,5 ms | 1. Bilişim Proje Yöneticisi (%97), 2. Lojistik Uzmanı (%91), 3. Finans Müdürü (%83) | 3 / 5 (%60) | 4,00 / 5 |
| `plt05f7a` | RIC | 368 sn (6,1 dk) | 11,1 ms | 1. Makine Mühendisi (%90), 2. Kimya Mühendisi (%73), 3. Kimyager (%70) | 4 / 5 (%80) | 4,80 / 5 |

### Özet Bulgular ve Değerlendirme

- **Tamamlanma süresi:** Ortalama **411 saniye (6,85 dakika)**, en uzun oturum **7,7 dakika** sürmüştür. Gereksinim analizindeki "en fazla 10 dakika" şartı rahatlıkla sağlanmaktadır; soru sayısında (30 ilgi + 10 beceri) değişikliğe gerek görülmemiştir.
- **Yanıt süresi:** Öneri ve açıklamaların hesaplanması ortalama **12,2 milisaniye (0,012 sn)** sürmüştür (hedef ≤ 3 sn).
- **Öneri isabeti ve memnuniyet:** Kabul oranı **%100** (5/5 katılımcı), ortalama **Precision@5 %72,0** (3,6 / 5 uygun öneri) ve genel memnuniyet ortalaması **4,52 / 5,00** olarak ölçülmüştür.
- **Gözlemler ve Hafta 6 Aksiyonları:** Soruların dili anlaşılır bulunmuştur (M3 ortalaması: 4,40). `plt04d2f` oturumunda Geleneksel (C) puanı daha yüksek olmasına rağmen Girişimci (E) baskın mesleklerin üst sıralarda yer alması, Hafta 3'te tespit edilen **Geleneksel–Girişimci (C–E) geçişkenliğini** doğrulamıştır. Bu ayrımı keskinleştirecek özellik/ağırlık denemesi plana uygun olarak Hafta 6'da yapılacaktır.
