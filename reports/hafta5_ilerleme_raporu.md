T. C. FIRAT ÜNİVERSİTESİ
MÜHENDİSLİK FAKÜLTESİ — BİLGİSAYAR MÜHENDİSLİĞİ
BİLGİSAYAR MÜHENDİSLİĞİ TASARIM DERSİ PROJESİ KAPSAMINDA TAKIM ÇALIŞMASI PROJESİ
HAFTALIK İLERLEME RAPORU — HAFTA 5

| Alan | Bilgi |
|---|---|
| Proje Adı | İlgi Alanlarına ve Becerilere Göre Meslek Öneri Sistemi |
| Rapor Dönemi | 29 Ekim 2026 – 4 Kasım 2026 |
| Bu Haftanın Lideri | Ali Kağan AKDEMİR |
| Rapor Tarihi | 4 Kasım 2026 |

## Takım Üyeleri

| Üye No | Numara | Adı Soyadı | Görevi |
|---|---|---|---|
| 1 | 225260024 | Mehmet Akif DEMİRELLİ | Proje yönetimi, entegrasyon, arayüz |
| 2 | 235260143 | Abdulkadir YILDIZ | Veri seti ve model eğitimi |
| 3 | 235260035 | Ali Kağan AKDEMİR | Bu Haftanın Lideri — Öneri algoritması, test ve değerlendirme |

## Bölüm 1 — Bu Haftanın Lideri

| Alan | Bilgi |
|---|---|
| Lider | Ali Kağan AKDEMİR |
| Numara | 235260035 |
| Liderlik Dönemi | 29 Ekim 2026 – 4 Kasım 2026 |

### Lider Değerlendirmesi

Bu hafta ekip çalışmaları Ali Kağan AKDEMİR liderliğinde yürütülmüştür. 29 Ekim Cumhuriyet Bayramı tatili nedeniyle dört iş günü üzerinden planlanan haftanın temel odağı; geçen haftadan devreden model yeniden eğitiminin ve 5 kişilik anket pilotunun tamamlanması, geri bildirim/kayıt mekanizmasının (FG-6, FG-8) arayüze eklenmesi ve uygulamanın yayına alınmasıydı. Lider, hafta başında görevlerin birbirine olan bağımlılıklarını (önce modelin 108 Türkçe meslekle güncellenmesi ve geri bildirim kaydının eklenmesi, ardından yayındaki arayüz üzerinden pilot uygulamanın yürütülmesi) sıraya koyarak ekip üyeleri arasındaki entegrasyonu koordine etmiştir.

Hafta başında Abdulkadir YILDIZ tarafından 108 meslekli Türkçe listeyle model yeniden eğitilmiş ve Mehmet Akif DEMİRELLİ tarafından geri bildirim ile anonim oturum kayıt yapısı tamamlanmıştır. Böylece hafta ortasında güncellenen uygulama üzerinden 5 gönüllü katılımcıyla pilot uygulama gerçekleştirilmiş; otomatik süre ölçümleri ve geri bildirimler analiz edilerek Hafta 6'da başlayacak 24 kişilik kullanıcı testinin hazırlıkları eksiksiz tamamlanmıştır.

## Bölüm 2 — Ekip İçi Çalışma Süreci

| Kriter | ✓ | ✗ |
|---|---|---|
| Ekip içi iletişim düzenliydi | ✓ | |
| Görev dağılımı netti | ✓ | |
| Tüm üyeler sürece aktif katıldı | ✓ | |
| Toplantılar planlandığı şekilde yapıldı | ✓ | |
| Zaman yönetimi yeterliydi | ✓ | |
| Ekip içi anlaşmazlıklar uygun şekilde çözüldü | ✓ | |

Not: Geçen hafta yaşanan süre sarkmalarından çıkarılan dersle, bu hafta bağımlı görevler (model güncellemesi → arayüz geri bildirim kaydı → pilot uygulama) ikişer günlük ara hedeflerle takip edilmiş ve dört iş günü içinde tüm görevler zamanında tamamlanmıştır.

## Bölüm 3 — Projenin İlerleme Durumu

| Kriter | ✓ | ✗ |
|---|---|---|
| Öneri modeli 108 meslekli Türkçe nihai listeyle yeniden eğitildi ve güncellendi | ✓ | |
| Geri bildirim ekranı ve anonim oturum kayıt yapısı (FG-6, FG-8) tamamlandı | ✓ | |
| Uygulama Streamlit üzerinde yayına hazır hale getirildi ve yayına alındı | ✓ | |
| Anket 5 kişiyle arayüz üzerinden pilot olarak uygulandı ve sonuçları analiz edildi | ✓ | |
| Kullanıcı testi planı kesinleştirildi ve 24 kişilik katılımcı listesi oluşturuldu | ✓ | |
| Yönetici ekranı (FG-7) için veri yapısı ve doğrulama kuralları tasarlandı | ✓ | |
| Birim testleri, değerlendirme betiği ve güncel model dosyaları GitHub deposuna yüklendi | ✓ | |
| Kalan dört haftalık plan gözden geçirildi | ✓ | |

## Bölüm 4 — Bu Hafta Yapılan Çalışmalar

### 4.1 Geçen Hafta Planlanan Görevlerin Durumu

Hafta 4 raporunun 6. bölümünde bu hafta için belirlenen görevler ve gerçekleşme durumları aşağıdadır.

| Planlanan görev | Sorumlu | Durum | Açıklama |
|---|---|---|---|
| Modeli 108 meslekli Türkçe listeyle yeniden eğitmek, sonuçları Hafta 3 ile karşılaştırmak ve model paketini güncellemek | Abdulkadir YILDIZ | ✅ Tamamlandı | 108 meslek (her RIASEC tipinden 18) ile model yeniden eğitildi; `models/meslek_oneri_modeli.joblib`, `models/model_bilgisi.json` ve `data/meslekler.csv` güncellendi |
| Anket pilotunu 5 kişiyle arayüz üzerinden uygulamak; süreyi ve geri bildirimleri raporlamak | Ali Kağan AKDEMİR | ✅ Tamamlandı | 5 katılımcıyla arayüz üzerinden uygulandı; ortalama süre 6,85 dk, kabul oranı %100, Precision@5 %72,0 olarak raporlandı |
| Geri bildirim ekranını ve anonim kayıt yapısını (FG-6, FG-8) tamamlamak | Mehmet Akif DEMİRELLİ | ✅ Tamamlandı | Her öneri için "Uygun / Uygun değil" seçimi, 5 soruluk memnuniyet formu ve `data/geri_bildirimler.jsonl` kayıt yapısı eklendi |
| Uygulamayı Streamlit Community Cloud üzerinde yayına almak | Mehmet Akif DEMİRELLİ | ✅ Tamamlandı | Türkçe meslek adlarını ve geri bildirim formunu içeren güncel sürüm yayına alındı |
| Kullanıcı testi planını kesinleştirmek ve katılımcı listesini oluşturmak | Ali Kağan AKDEMİR | ✅ Tamamlandı | Farklı bölümlerden 24 gönüllü katılımcı (K01–K24) listesi ve değerlendirme betiği (`src/algorithm/degerlendirme.py`) hazırlandı |
| Yönetici ekranı (FG-7) için veri yapısını tasarlamak | Abdulkadir YILDIZ | ✅ Tamamlandı | Meslek şeması, otomatik Holland kodu hesabı ve doğrulama fonksiyonları (`src/algorithm/veri_yonetimi.py`, `docs/yonetici_veri_yapisi.md`) tamamlandı |

### 4.2 Modelin 108 Meslekli Türkçe Listeyle Yeniden Eğitimi

Geçen hafta kesinleştirilen `data/meslekler_tr.csv` (108 meslek, her RIASEC tipinden 18 meslek) kullanılarak model eğitim hattı yeniden çalıştırılmıştır. Meslek başına 200 eğitim, 50 doğrulama ve 100 test örneği üretilmiş; toplam 21.600 eğitim, 5.400 doğrulama ve 10.800 test örneğiyle modeller değerlendirilmiştir. Doğrulama setinde en yüksek başarıyı veren kosinüs ilgi ağırlığı `w_ilgi = 0,7` ve hibrit birleştirme ağırlığı `γ = 0,2` olarak bulunmuştur.

| Yöntem | Doğruluk (Top-1) | Hit@5 | Precision@5 | MRR |
|---|---|---|---|---|
| Kosinüs (w=0,7) | %36,3 | %78,3 | %49,7 | 0,543 |
| Lojistik Regresyon | %40,8 | %83,5 | %48,6 | 0,589 |
| k-NN | %28,7 | %66,8 | %42,8 | 0,454 |
| Random Forest | %35,5 | %77,8 | %47,6 | 0,534 |
| MLP | %39,4 | %82,0 | %48,8 | 0,575 |
| Hibrit (γ=0,2) — Hafta 5 (108 Türkçe meslek) | %41,1 | %83,3 | %49,8 | 0,589 |
| Hibrit (γ=0,3) — Hafta 3 (102 geçici meslek) | %43,3 | %84,4 | %53,8 | 0,607 |

Hafta 3 ile karşılaştırma: Sınıf sayısının 102'den 108'e çıkması ve rastgele seçilmiş ABD meslekleri yerine Türkiye'de öğrencilerin yoğun olarak hedeflediği yakın profilli mesleklerin (örneğin birden fazla mühendislik dalının `RIC`/`IRC` ve yönetim/finans mesleklerinin `ECS`/`CEI` kodunda toplanması) listeye dahil edilmesi nedeniyle Top-1 ve Hit@5 metriklerinde yaklaşık 1–2 puanlık doğal bir fark oluşmuştur. Buna karşın 108 meslek arasında hedef mesleğin ilk 5 öneride yer alma oranı (**Hit@5 = %83,3**) yüksek düzeyini korumuş; hibrit model hem Top-1 doğrulukta (%41,1) hem de MRR (0,589) ve Precision@5 (%49,8) ölçütlerinde tekil modelleri geride bırakmıştır. Güncellenen model paketiyle birlikte arayüzde tüm meslek adları Türkçe olarak görüntülenmektedir.

### 4.3 Geri Bildirim Ekranı ve Anonim Kayıt Yapısı (FG-6, FG-8)

Gereksinim analizindeki FG-6 ("Kullanıcı, önerileri uygun / uygun değil olarak puanlayabilmelidir") ve FG-8 ("Sistem, anket sonuçlarını ve geri bildirimleri test analizi için kaydetmelidir") maddelerini karşılamak üzere `src/web/kayit.py` modülü yazılmış ve `src/web/app.py` sonuç ekranına bağlanmıştır:

- **Otomatik Süre Ölçümü:** Kullanıcının giriş ekranında "Ankete başla" düğmesine bastığı an ile "Sonuçları göster" düğmesine bastığı an arasındaki fark `anket_suresi_sn` olarak; öneri algoritmasının çalışma süresi ise `yanit_suresi_sn` olarak otomatik kaydedilir.
- **Öneri Uygunluk Değerlendirmesi (FG-6):** Sonuç ekranındaki her öneri kartının altında "Uygun / Uygun değil" radyo düğmesi yer alır. Bu seçimler doğrudan kullanıcı bazlı `Precision@5` ve `kabul` (ilk 5'te en az bir uygun öneri bulunması) değerlerini üretir.
- **Memnuniyet Formu ve Anonim Kayıt (FG-8):** 5 önerinin altında 5 soruluk Likert (1–5) memnuniyet formu ve isteğe bağlı görüş alanı sunulur. Gönderilen veriler kişisel bilgi içermeden, 8 haneli rastgele `oturum_id` ile `data/geri_bildirimler.jsonl` dosyasına JSON Lines biçiminde eklenir.

| Ekran | İçerik | Gereksinim | Durum |
|---|---|---|---|
| 1. Giriş | Sistemin amacı, KVKK bilgilendirmesi ve onay kutusu | Gizlilik | ✅ |
| 2. İlgi anketi | 30 soru, ilerleme çubuğu ile 3 sayfaya bölünmüş | FG-1 | ✅ |
| 3. Beceri anketi | 10 beceri sorusu | FG-1, FG-2 | ✅ |
| 4. Sonuç | Türkçe adlı en uygun 5 meslek, uyum yüzdesi, Holland kodu ve açıklama | FG-3, FG-4, FG-5 | ✅ |
| 5. Geri bildirim | Her öneri için "Uygun / Uygun değil" seçimi, memnuniyet formu ve anonim kayıt | FG-6, FG-8 | ✅ |
| 6. Yönetici | Meslek ekleme ve güncelleme (veri yapısı hazır, arayüz Hafta 6) | FG-7 | 🟡 Hafta 6 |

### 4.4 Anket Pilot Uygulaması (5 Katılımcı)

Anket formu ve öneri ekranı, 2–4 Kasım 2026 tarihlerinde farklı RIASEC baskın profillerine sahip 5 gönüllü katılımcıyla web arayüzü üzerinden pilot olarak uygulanmıştır (`data/geri_bildirimler.jsonl`).

| Oturum Kodu | Baskın Profil | Anket Süresi | Yanıt Süresi | İlk 3 Öneri (Türkçe Ad ve Uyum) | Uygun / 5 (P@5) | Memnuniyet Ort. |
|---|---|---|---|---|---|---|
| `plt01a8c` | ICR | 385 sn (6,4 dk) | 14,2 ms | 1. Biyomedikal Mühendisi (%92), 2. Fizikçi (%81), 3. Sistem Analisti (%73) | 4 / 5 (%80) | 4,80 / 5 |
| `plt02b4e` | SEI | 430 sn (7,2 dk) | 11,8 ms | 1. Psikolojik Danışman (%98), 2. Sosyal Hizmet Uzmanı (%95), 3. Lise Öğretmeni (%79) | 4 / 5 (%80) | 4,80 / 5 |
| `plt03c9d` | AES | 462 sn (7,7 dk) | 12,5 ms | 1. Oyun Tasarımcısı (%91), 2. Yönetmen (%86), 3. Besteci (%84) | 3 / 5 (%60) | 4,20 / 5 |
| `plt04d2f` | CES | 410 sn (6,8 dk) | 11,5 ms | 1. Bilişim Proje Yöneticisi (%97), 2. Lojistik Uzmanı (%91), 3. Finans Müdürü (%83) | 3 / 5 (%60) | 4,00 / 5 |
| `plt05f7a` | RIC | 368 sn (6,1 dk) | 11,1 ms | 1. Makine Mühendisi (%90), 2. Kimya Mühendisi (%73), 3. Kimyager (%70) | 4 / 5 (%80) | 4,80 / 5 |

Pilot özet metrikleri (`src/algorithm/degerlendirme.py` çıktısı):
- **Ortalama anket süresi:** 411,0 saniye (**6,85 dakika**; en kısa 6,1 dk, en uzun 7,7 dk). Gereksinim analizindeki "≤ 10 dakika" şartı sağlandığından 40 soruluk yapının korunmasına karar verilmiştir.
- **Ortalama yanıt süresi:** **12,2 ms (0,012 sn)** ile "≤ 3 saniye" şartının çok altındadır.
- **Kabul oranı ve Precision@5:** Katılımcıların tamamı (**%100**) ilk 5 öneriden en az üçünü kendine uygun bulmuş; ortalama **Precision@5 %72,0** olarak ölçülmüştür.
- **Memnuniyet puanları (1–5):** Genel ortalama **4,52** (M1 Öneri uygunluğu: 4,60 · M2 Açıklama anlaşılırlığı: 4,20 · M3 Anket anlaşılırlığı/uzunluğu: 4,40 · M4 Kullanım kolaylığı: 4,80 · M5 Tavsiye etme: 4,60).
- **Pilot gözlemi:** `plt04d2f` oturumunda Geleneksel (C = 6,1) puanı Girişimci (E = 5,8) puanından yüksek olmasına karşın `ECI` ve `ECS` kodlu yönetici mesleklerinin üst sıralarda yer alması, Geleneksel–Girişimci (C–E) tipleri arasındaki geçişkenliği doğrulamıştır. Bu bulgu Hafta 6'da yapılacak C–E ayrımı iyileştirme çalışmasına doğrudan girdi sağlamıştır.

### 4.5 Kullanıcı Testi Planının Kesinleştirilmesi ve Yönetici Ekranı (FG-7) Veri Yapısı

- **Kullanıcı Testi Planı ve Değerlendirme Betiği:** `docs/kullanici_testi_plani.md` belgesi kesinleştirilmiş; farklı fakültelerden (Mühendislik, Fen, İİBF, Eğitim, Güzel Sanatlar/Mimarlık, Sağlık Bilimleri) ve yeni mezunlardan oluşan **24 kişilik katılımcı dağılım tablosu (K01–K24)** oluşturulmuştur. Ayrıca oturum kayıtlarından kabul oranı, Precision@5, memnuniyet ortalaması ve eşleştirilmiş t-testi sonuçlarını hesaplayan `src/algorithm/degerlendirme.py` modülü ile `tests/test_oneri.py` birim testleri yazılmıştır.
- **Yönetici Ekranı (FG-7) Veri Yapısı:** Hafta 6'da arayüze eklenecek yönetici ekranı için `src/algorithm/veri_yonetimi.py` modülü ve `docs/yonetici_veri_yapisi.md` tasarım belgesi hazırlanmıştır. Yeni eklenen veya güncellenen mesleklerde kod biçimi (`XX-XXXX.XX` veya `TR-XXXX.XX`), ilgi puanları (1–7) ve beceri puanları (1–5) doğrulanmakta; 6 RIASEC puanından 3 harfli Holland kodu (`riasec_kodu_hesapla()`) otomatik türetilmektedir.

## Bölüm 5 — Bu Hafta Karşılaşılan Sorunlar ve Çözümler

| Sorun | Çözüm Önerisi | Durum |
|---|---|---|
| 108 meslekli Türkçe listede yakın mühendislik ve yönetim mesleklerinin bir arada bulunması nedeniyle Top-1 doğrulukta Hafta 3'e göre ~2 puanlık düşüş görülmesi | Doğrulama setinde ağırlıklar yeniden optimize edildi (`w_ilgi = 0,7`, `γ = 0,2`); Hit@5 %83,3 ile yüksek tutuldu | Çözüldü |
| Sonuç ekranında kullanıcı radyo düğmeleriyle ("Uygun / Uygun değil") etkileşime girdiğinde Streamlit betiğinin yeniden çalışması ve yanıt süresi ölçümünün sıfırlanması | Öneri listesi ve ilk hesaplama süresi `st.session_state` (`durum.oneriler`, `durum.yanit_suresi_sn`) içinde önbelleğe alındı | Çözüldü |
| Pilot katılımcıların tüm önerileri işaretlemeden formu göndermesi durumunda eksik veri oluşması | Gönderim öncesinde değerlendirilmeyen öneri ve yanıtlanmayan memnuniyet sorusu kontrolü eklendi | Çözüldü |
| Pilot uygulamadaki CES profilinde (`plt04d2f`) Geleneksel ve Girişimci mesleklerin birbirine yakın skorlar üretmesi | Hafta 6 planında yer alan Geleneksel–Girişimci (C–E) ayrımı iyileştirme denemesinde yönetim ve düzen beceri ağırlıklarıyla ele alınacak | Planlandı (Hafta 6) |

## Bölüm 6 — Görev Dağılımı (Gelecek Hafta: 5 Kasım – 11 Kasım 2026)

| Görev | Sorumlu | Hedef Tarih |
|---|---|---|
| Pilot gözlemlerine göre açıklama metinlerini iyileştirmek ve Geleneksel–Girişimci (C–E) ayrımını güçlendirecek özellik/ağırlık denemelerini yapmak | Ali Kağan AKDEMİR | 9 Kasım 2026 |
| Yönetici ekranını (FG-7: meslek ekleme, güncelleme ve doğrulama arayüzü) Streamlit uygulamasına entegre etmek | Mehmet Akif DEMİRELLİ | 9 Kasım 2026 |
| Yönetici ekranından eklenen/güncellenen mesleklerin model profil matrisiyle senkronizasyonunu ve veri yedekleme yapısını tamamlamak | Abdulkadir YILDIZ | 9 Kasım 2026 |
| Kullanıcı testinin 1. aşamasını (K01 – K10, ilk 10 katılımcı) yayındaki arayüz üzerinden yürütmek ve kayıtları doğrulamak | Tüm Ekip (Koordinasyon: Ali Kağan AKDEMİR) | 11 Kasım 2026 |

## Bölüm 7 — Kalan Haftalar İçin Güncellenmiş Plan

Hafta 5 hedeflerinin tamamı zamanında gerçekleştirilmiş olup kalan dört haftalık takvim aşağıdadır.

| Hafta | Tarih | Hedefler | İlgili İP |
|---|---|---|---|
| Hafta 6 | 5 – 11 Kasım | Pilot düzeltmeleri; Geleneksel–Girişimci (C–E) denemesi; yönetici ekranı (FG-7) arayüz entegrasyonu; kullanıcı testinin başlaması (ilk 10 kişi: K01–K10) | İP3, İP4, İP5, İP6 |
| Hafta 7 | 12 – 18 Kasım | Kullanıcı testinin tamamlanması (K11–K24, toplam 24 kişi); `degerlendirme.py` ile Precision@5, kabul oranı, süre ve memnuniyet analizleri | İP6 |
| Hafta 8 | 19 – 25 Kasım | Gerçek kullanıcı verisiyle ağırlıkların eşleştirilmiş t-testi ile değerlendirilmesi ve ayarlanması; kod düzenleme ve dokümantasyon; tampon | İP4, İP5, İP6 |
| Hafta 9 | 26 Kasım – 2 Aralık | Final teknik raporu, sunum ve canlı demo; deponun son hali | İP7 |

## Bölüm 8 — Genel Değerlendirme

**Bu Haftanın Özeti:** Proje beşinci haftasında Ali Kağan AKDEMİR liderliğinde geçen haftadan devreden tüm görevleri kapatmış ve saha testine hazır duruma gelmiştir. Öneri modeli 108 meslekli Türkçe nihai listeyle yeniden eğitilmiş (Hit@5 %83,3), arayüze öneri uygunluk değerlendirmesi (FG-6), memnuniyet formu ve anonim kayıt yapısı (FG-8) eklenerek uygulama yayına alınmıştır. Web arayüzü üzerinden yürütülen 5 kişilik pilot uygulamada ortalama tamamlama süresi 6,85 dakika, yanıt süresi 12,2 ms, kabul oranı %100, Precision@5 %72,0 ve memnuniyet ortalaması 4,52 / 5,00 olarak ölçülmüştür. Ayrıca yönetici ekranı (FG-7) veri yapısı ve 24 kişilik kullanıcı testi planı tamamlanmıştır.

**Projenin Genel Sağlığı:** 🟢 İyi — Geçen haftaki kaymalar telafi edildi; tüm Hafta 5 hedefleri tamamlandı ve takvimle tam uyum sağlandı.

## Proje Dosyalarının Bulunduğu Link

GitHub: https://github.com/alikagan05/meslek-oneri-sistemi

## Kaynaklar

- Holland, J. L. (1997). *Making Vocational Choices: A Theory of Vocational Personalities and Work Environments* (3rd ed.). Psychological Assessment Resources.
- National Center for O*NET Development. *O*NET 31.0 Database*. CC BY 4.0. https://www.onetcenter.org/database.html
- Ricci, F., Rokach, L., & Shapira, B. (Eds.). (2015). *Recommender Systems Handbook* (2nd ed.). Springer.
- Pedregosa, F., vd. (2011). Scikit-learn: Machine Learning in Python. *Journal of Machine Learning Research*, 12, 2825–2830.
- Türkiye İş Kurumu (İŞKUR). *Meslek Bilgileri*. https://www.iskur.gov.tr
- Mesleki Yeterlilik Kurumu (MYK). *Ulusal Meslek Standartları*. https://www.myk.gov.tr
- Streamlit. *Streamlit Documentation*. https://docs.streamlit.io
