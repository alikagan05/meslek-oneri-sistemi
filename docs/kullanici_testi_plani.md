# Kullanıcı Testi Planı ve Katılımcı Listesi (Kesinleştirilmiş)

**Hazırlayan:** Ali Kağan AKDEMİR (İP6 — Test ve değerlendirme)  
**Tarih:** 4 Kasım 2026 (Hafta 5)

Gereksinim analizindeki kabul kriterine göre sistem en az 20 kullanıcıyla test edilecek; kabul oranı, Precision@5, memnuniyet puanı, anket tamamlama süresi ve yanıt süresi raporlanacaktır. Hafta 5'te 5 kişilik pilot uygulama tamamlanmış ve kullanıcı testi planı ile 24 kişilik gönüllü katılımcı listesi kesinleştirilmiştir.

## 1. Katılımcılar ve Dağılım

- **Toplam katılımcı sayısı:** 24 gönüllü (kabul kriteri olan en az 20 kişinin üzerinde, olası katılım kayıplarına karşı +4 yedek pay bırakılmıştır)
- **Hedef kitle:** Farklı fakülte/bölümlerden lise-üniversite öğrencileri ve iş arayan yeni mezunlar (RIASEC tiplerinin tamamını temsil edecek çeşitlilikte)
- **Gizlilik (KVKK):** Ad, soyad, öğrenci numarası veya e-posta adresi uygulama veri tabanına kaydedilmez; her oturuma `oturum_id` (8 haneli rastgele kod) atanır.

### Katılımcı Listesi (Anonimleştirilmiş Takip Tablosu)

| Katılımcı Kodu | Profil / Bölüm Grubu | Sınıf / Durum | Planlanan Test Haftası | Sorumlu Koordinatör |
|---|---|---|---|---|
| K01 – K04 | Mühendislik Fakültesi (Bilgisayar, Makine, Elektrik-Elektronik, İnşaat) | 3–4. Sınıf | Hafta 6 (5–11 Kasım) | Ali Kağan AKDEMİR |
| K05 – K07 | Fen Fakültesi (Matematik, Fizik, Moleküler Biyoloji) | 2–4. Sınıf | Hafta 6 (5–11 Kasım) | Abdulkadir YILDIZ |
| K08 – K10 | İktisadi ve İdari Bilimler (İşletme, İktisat, Maliye) | 3–4. Sınıf | Hafta 6 (5–11 Kasım) | Mehmet Akif DEMİRELLİ |
| K11 – K14 | Eğitim ve İnsani Bilimler (PDR, Sınıf Öğretmenliği, Psikoloji, Türk Dili) | 2–4. Sınıf | Hafta 7 (12–18 Kasım) | Ali Kağan AKDEMİR |
| K15 – K17 | Mimarlık ve Güzel Sanatlar / İletişim (Mimarlık, Grafik Tasarım, Radyo-TV) | 2–4. Sınıf | Hafta 7 (12–18 Kasım) | Mehmet Akif DEMİRELLİ |
| K18 – K20 | Sağlık Bilimleri (Hemşirelik, Fizyoterapi, Beslenme ve Diyetetik) | 2–4. Sınıf | Hafta 7 (12–18 Kasım) | Abdulkadir YILDIZ |
| K21 – K24 | İş Arayan Yeni Mezunlar / Son Sınıf Kariyer Merkezi Başvuruları | Yeni Mezun | Hafta 7 (12–18 Kasım) | Tüm Ekip |

## 2. Uygulama Süreci

1. **Bilgilendirme ve KVKK Onayı:** Katılımcı yayındaki Streamlit uygulamasına kendi cihazından (bilgisayar veya cep telefonu) erişir; KVKK metnini okuyup onay kutusunu işaretleyerek ankete başlar (`baslangic_zamani` otomatik kaydedilir).
2. **Anket Uygulaması (Bölüm A + Bölüm B):** 30 RIASEC ilgi sorusu (3 sayfa × 10 soru) ve 10 beceri sorusu yanıtlanır (hedef süre ≤ 10 dakika).
3. **Öneri ve Açıklama İncelemesi (FG-4, FG-5, FG-6):** Sistem en uygun 5 Türkçe mesleği uyum yüzdesi, Holland kodu, eşleşen ilgiler, eşleşen beceriler ve geliştirilmesi gereken becerilerle birlikte gösterir. Katılımcı her öneriyi **"Uygun"** veya **"Uygun değil"** olarak işaretler.
4. **Memnuniyet Formu ve Kayıt (FG-8):** Katılımcı 5 soruluk Likert (1–5) memnuniyet formunu doldurup "Geri bildirimi gönder" düğmesine basar; tüm oturum verisi `data/geri_bildirimler.jsonl` dosyasına anonim olarak kaydedilir.

## 3. Takvim

| Dönem | İş | Durum |
|---|---|---|
| Hafta 5 (29 Ekim – 4 Kasım 2026) | 5 kişilik anket pilotu, geri bildirim kaydı, uygulamanın yayına alınması, katılımcı listesi | ✅ Tamamlandı |
| Hafta 6 (5 – 11 Kasım 2026) | Kullanıcı testinin 1. aşaması (K01 – K10, ilk 10 katılımcı) | ⏳ Planlandı |
| Hafta 7 (12 – 18 Kasım 2026) | Kullanıcı testinin 2. aşaması (K11 – K24) ve `src/algorithm/degerlendirme.py` ile analiz | ⏳ Planlandı |
| Hafta 8 (19 – 25 Kasım 2026) | Gerçek kullanıcı verisiyle ağırlık optimizasyonu ve iyileştirmeler | ⏳ Planlandı |

## 4. Başarı Ölçütleri

| Ölçüt | Tanım | Hedef |
|---|---|---|
| Kabul oranı | İlk 5 öneriden en az birini "Uygun" bulan kullanıcıların oranı | ≥ %70 |
| Precision@5 | Kullanıcının "Uygun" olarak işaretlediği öneri sayısı / 5 ortalaması | Raporlanacak |
| Memnuniyet | 5 maddelik memnuniyet formunun genel ve madde bazlı ortalama puanı (1–5) | Raporlanacak (Hedef ≥ 4,0) |
| Anket süresi | Anketin tamamlanma süresi (`anket_suresi_sn`) | ≤ 10 dk (600 sn) |
| Yanıt süresi | Anket gönderildikten sonra önerilerin hesaplanma/görüntülenme süresi (`yanit_suresi_sn`) | ≤ 3 sn |

## 5. Memnuniyet Formu Maddeleri

1 = Kesinlikle katılmıyorum · 2 = Katılmıyorum · 3 = Kararsızım · 4 = Katılıyorum · 5 = Kesinlikle katılıyorum

1. **M1:** Önerilen meslekler ilgi alanlarıma uygundu.
2. **M2:** Açıklamalar, bir mesleğin neden önerildiğini anlamamı sağladı.
3. **M3:** Anket soruları anlaşılırdı ve anketin uzunluğu makuldü.
4. **M4:** Uygulamayı kullanmak kolaydı.
5. **M5:** Bu sistemi meslek seçimi yapacak bir arkadaşıma önerirdim.

## 6. Değerlendirme ve İstatistiksel Analiz

- Toplanan kayıtlar `src/algorithm/degerlendirme.py` içindeki `test_ozeti_hesapla()` fonksiyonuyla otomatik analiz edilir.
- Farklı ilgi-beceri ağırlığı (`w_ilgi`) veya hibrit ağırlığı (`gamma`) ayarlarının kullanıcı uyum skorları üzerindeki etkisi `eslestirilmis_t_testi()` fonksiyonuyla karşılaştırılacaktır.
