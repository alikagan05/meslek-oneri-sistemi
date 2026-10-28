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

## Pilot uygulama

Pilot, sürenin otomatik ölçülebilmesi için web arayüzü üzerinden 5 kişiyle yapılacaktır (Hafta 5). Sonuçlar ve yapılan değişiklikler bu dosyaya eklenecektir.
