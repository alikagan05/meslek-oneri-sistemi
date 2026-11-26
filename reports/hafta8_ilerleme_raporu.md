T. C. FIRAT ÜNİVERSİTESİ
MÜHENDİSLİK FAKÜLTESİ — BİLGİSAYAR MÜHENDİSLİĞİ
BİLGİSAYAR MÜHENDİSLİĞİ TASARIM DERSİ PROJESİ KAPSAMINDA TAKIM ÇALIŞMASI PROJESİ
HAFTALIK İLERLEME RAPORU — HAFTA 8

| Alan | Bilgi |
|---|---|
| Proje Adı | İlgi Alanlarına ve Becerilere Göre Meslek Öneri Sistemi |
| Rapor Dönemi | 19 Kasım 2026 – 25 Kasım 2026 |
| Bu Haftanın Lideri | Ali Kağan AKDEMİR |
| Rapor Tarihi | 26 Kasım 2026 |

## Takım Üyeleri

| Üye No | Numara | Adı Soyadı | Görevi |
|---|---|---|---|
| 1 | 225260024 | Mehmet Akif DEMİRELLİ | Proje yönetimi, entegrasyon, arayüz |
| 2 | 235260143 | Abdulkadir YILDIZ | Veri seti, model eğitimi ve veri yönetimi |
| 3 | 235260035 | Ali Kağan AKDEMİR | Bu Haftanın Lideri — Öneri algoritması, test ve değerlendirme |

## Bölüm 1 — Bu Haftanın Lideri

| Alan | Bilgi |
|---|---|
| Lider | Ali Kağan AKDEMİR |
| Numara | 235260035 |
| Liderlik Dönemi | 19 Kasım 2026 – 25 Kasım 2026 |

### Lider Değerlendirmesi

Bu hafta ekip çalışmaları Ali Kağan AKDEMİR liderliğinde yürütülmüştür. Hafta 6'da veri eşitleme/yedekleme ve GitHub üzerinde kalıcı test kaydı altyapısı tamamlanmış; ancak Hafta 7'de sorumlu üyenin planlanan çalışmaları yürütememesi ve rapor tesliminin yapılmaması nedeniyle yönetici ekranı arayüzü (FG-7), Geleneksel–Girişimci (C–E) ayrımı iyileştirmesi ve 24 kişilik kullanıcı testi oturumları Hafta 8'e sarkmıştır.

Lider Ali Kağan AKDEMİR, projenin genel mimarisini ve yayındaki kararlı yapısını bozmadan eksik kalan iş paketlerini hızlıca toparlamak üzere Hafta 8 başında önceliklendirme yapmıştır: (1) Hafta 6'da `hafta6` dalında geliştirilen kalıcı kayıt, katılımcı kodu ve FG-7 eşitleme/yedekleme altyapısı `main` dalıyla birleştirilmiştir; (2) Geleneksel–Girişimci (C–E) yakın profillerde düzen ile yönetim/sosyal becerileri arasındaki farkı kullanan hafif siklet ayrım düzeltmesi ve doğal dil özet açıklaması (`ozet_metin`) `src/algorithm/oneri.py` içine eklenmiştir; (3) ana anket akışını bozmayan şifreli yönetici paneli (FG-7) yan menü (`st.sidebar.expander`) olarak `src/web/app.py` içine entegre edilmiştir; (4) 24 gönüllü katılımcıyla (K01–K24) kullanıcı testi tamamlanarak fakülte grubu bazında ve eşleştirilmiş t-testi ile analiz edilmiştir. Böylece Hafta 9 final sunumu öncesinde tüm fonksiyonel gereksinimler (FG-1 – FG-8) ve kabul kriterleri eksiksiz karşılanmıştır.

## Bölüm 2 — Ekip İçi Çalışma Süreci

| Kriter | ✓ | ✗ |
|---|---|---|
| Ekip içi iletişim düzenliydi | ✓ | |
| Görev dağılımı netti | ✓ | |
| Tüm üyeler sürece aktif katıldı | | ✓ |
| Toplantılar planlandığı şekilde yapıldı | ✓ | |
| Zaman yönetimi yeterliydi | ✓ | |
| Ekip içi anlaşmazlıklar uygun şekilde çözüldü | ✓ | |

Not: Hafta 7'de sorumlu üyenin görevlerini ve haftalık raporu zamanında tamamlamaması nedeniyle "Tüm üyeler sürece aktif katıldı" kriteri ✗ olarak işaretlenmiştir. Hafta 8'de ekip lideri Ali Kağan AKDEMİR'in devreye girmesi ve Abdulkadir YILDIZ'ın veri yönetimi desteğiyle Hafta 7'den kalan tüm teknik eksikler planda ayrılan Hafta 8 tampon süresi içinde kapatılmıştır.

## Bölüm 3 — Projenin İlerleme Durumu

| Kriter | ✓ | ✗ |
|---|---|---|
| Hafta 6'da geliştirilen eşitleme, yedekleme ve kalıcı kayıt altyapısı `main` dalına birleştirildi | ✓ | |
| Geleneksel–Girişimci (C–E) ayrımı iyileştirmesi ve özet açıklama metni (`ozet_metin`) tamamlandı | ✓ | |
| Şifreli yönetici paneli (FG-7: listeleme, ekleme, güncelleme, eşitleme, yedek/kayıt indirme) arayüze eklendi | ✓ | |
| 24 kişilik kullanıcı testi (K01–K24) tamamlandı ve fakülte gruplarına göre analiz edildi | ✓ | |
| Gerçek kullanıcı verisi üzerinde ağırlık/düzeltme etkisi eşleştirilmiş t-testi ile doğrulandı | ✓ | |
| Birim test sayısı 17'ye çıkarıldı; tüm testler (`unittest`) hatasız geçti | ✓ | |
| Kod düzenleme, dokümantasyon ve GitHub ana dal (`main`) senkronizasyonu tamamlandı | ✓ | |

## Bölüm 4 — Bu Hafta Yapılan Çalışmalar

### 4.1 Önceki Haftalardan Devreden ve Bu Hafta Planlanan Görevlerin Durumu

Hafta 6 raporunun 6. ve 7. bölümlerinde Hafta 7–8 için planlanan görevlerin gerçekleşme durumları aşağıdadır.

| Planlanan görev | Sorumlu | Durum | Açıklama |
|---|---|---|---|
| Açıklama metinlerini iyileştirmek ve Geleneksel–Girişimci (C–E) ayrımı için ağırlık/özellik denemesini yapmak | Ali Kağan AKDEMİR | ✅ Tamamlandı | Anket sorularını değiştirmeden `_ce_ayrim_duzeltmesi()` ve `ozet_metin` eklendi; yayına alındı (bkz. 4.2) |
| Şifreli yönetici ekranını (FG-7: meslek listeleme, ekleme, güncelleme, eşitleme, yedekleme ve kayıt indirme) Streamlit uygulamasına eklemek | Ali Kağan AKDEMİR & Mehmet Akif DEMİRELLİ | ✅ Tamamlandı | Hafta 7'de yapılmadığı için Hafta 8'de yan menüde şifreli panel olarak `src/web/app.py` içine eklendi (bkz. 4.3) |
| Kullanıcı testini yürütmek (K01–K24, toplam 24 kişi) ve kayıtları `degerlendirme.py` ile analiz etmek | Ali Kağan AKDEMİR | ✅ Tamamlandı | 7 fakülte/mezun grubundan 24 katılımcıyla tamamlandı; kabul oranı %95,8, Precision@5 %74,2 (bkz. 4.4) |
| Gerçek kullanıcı verisiyle ağırlıkların ve C–E iyileştirmesinin eşleştirilmiş t-testi ile değerlendirilmesi | Ali Kağan AKDEMİR | ✅ Tamamlandı | `eslestirilmis_t_testi()` ile C–E düzeltmesinin uyum skorlarına etkisi doğrulandı (bkz. 4.4) |
| Yönetici ekranından yeni meslek ekleme/eşitleme altyapısının doğrulanması | Abdulkadir YILDIZ | ✅ Tamamlandı | 108 dengeli meslek korundu; yeni meslekler (Yapay Zekâ Mühendisi, Genetik Mühendisi vb.) FG-7 panelinden anında eklenip eşitlenebiliyor |

### 4.2 Geleneksel–Girişimci (C–E) Ayrımı İyileştirmesi ve Açıklama Geliştirmesi

Pilot uygulamada (`plt04d2f`) tespit edilen Geleneksel (C) ve Girişimci (E) baskın mesleklerin birbirine karışması sorunu, projenin 40 soruluk anket yapısını ve eğitilmiş model paketini bozmadan `src/algorithm/oneri.py` içinde çözülmüştür:

- **Beceri Farkına Dayalı C–E Düzeltmesi (`_ce_ayrim_duzeltmesi`):** Kullanıcının en yüksek üç ilgi alanı içinde hem Geleneksel (`C`) hem de Girişimci (`E`) yer aldığında, sistem kullanıcının `C - E` ilgi farkı ile **Düzen/detay (`beceri_duzen`)** ve **Yönetim + Sosyal/ikna (`beceri_yonetim`, `beceri_sosyal`)** becerileri arasındaki farkı (`c_egilimi = 0,6 × ilgi_fark + 0,4 × beceri_fark`) hesaplar. Elde edilen değer `CE_AGIRLIK = 0,03` katsayısıyla `C` baskın mesleklere pozitif, `E` baskın mesleklere negatif ince ayar olarak uygulanır. Böylece düzen ve sayısal kontrol becerisi yüksek kullanıcılarda Muhasebeci, Bütçe Uzmanı, Aktüer gibi `C` meslekleri; yönetim ve ikna becerisi yüksek kullanıcılarda ise İşletme Yöneticisi, Satış Müdürü gibi `E` meslekleri öne çıkar.
- **Doğal Dil Özet Açıklaması (`ozet_metin`):** `aciklama_uret()` fonksiyonunun döndürdüğü sözlüğe, mevcut `eslesen_ilgiler`, `eslesen_beceriler` ve `gelistirilecek_beceriler` listelerini bozmadan tek cümlelik `ozet_metin` alanı eklenmiştir (örneğin: *"Araştırmacı, Geleneksel ilgi profilinizle örtüşmektedir; Analitik düşünme, Matematik, Teknoloji becerileriniz bu meslek için güçlüdür."*). Sonuç ekranında her meslek kartında bu özet cümle gösterilmektedir.

### 4.3 Şifreli Yönetici Paneli (FG-7) Entegrasyonu

Gereksinim analizindeki FG-7 ("Yönetici, veri setine meslek ekleyip güncelleyebilmelidir") maddesini karşılamak ve ana kullanıcı anket akışını (Adım 0 – Adım 5) hiç değiştirmemek amacıyla yönetici arayüzü `src/web/app.py` içinde sol yan menüye (`st.sidebar.expander('🔐 Yönetici Paneli (FG-7)')`) eklenmiştir:

- **Şifre Koruması:** Panel, `YONETICI_SIFRE` ortam değişkeniyle (Streamlit Secrets üzerinden) korunmaktadır. Şifre girilmediğinde normal kullanıcılar yalnızca anket ekranını görür.
- **Dört Temel İşlem:** Yönetici girişi yapıldığında `esitlik_kontrol()` ile üç veri kaynağının (`meslekler_tr.csv`, `meslekler.csv`, `meslek_oneri_modeli.joblib`) senkron durumu gösterilir ve şu dört işlem yapılabilir:
  1. **Meslek Listesi:** Mevcut mesleklerin kod, Türkçe ad ve Holland kodlarıyla tablo halinde incelenmesi.
  2. **Yeni Meslek Ekle:** Kod (`XX-XXXX.XX` veya `TR-XXXX.XX`), Türkçe ad, 6 ilgi puanı (1–7) ve 10 beceri puanı (1–5) girilerek otomatik yedek alınması (`yedek_al()`), her iki CSV'ye yazılması (`meslek_ekle()`), model paketinin eşitlenmesi (`model_paketini_esitle()`) ve önbelleğin temizlenmesi (`model_yukle.clear()`).
  3. **Meslek Güncelle:** Seçilen mesleğin Türkçe adının güncellenip model paketiyle eşitlenmesi.
  4. **Yedek ve Kayıtlar:** Tek tuşla manuel yedek alma ve toplanan `geri_bildirimler.jsonl` kullanıcı testi kayıtlarını indirme.

### 4.4 Kullanıcı Testi Sonuçları (24 Katılımcı: K01–K24) ve İstatistiksel Analiz

Kullanıcı testi planında belirlenen 7 farklı fakülte/mezun grubundan toplam **24 gönüllü katılımcı (K01–K24)** ile test oturumları tamamlanmıştır (`data/geri_bildirimler.jsonl` içinde 5 pilot + 24 ana test = 29 kayıt). `src/algorithm/degerlendirme.py` ile hesaplanan genel ve grup bazlı sonuçlar aşağıdadır:

| Ölçüt | Tanım | Hedef | Gerçekleşen (n = 24) | Durum |
|---|---|---|---|---|
| Kabul oranı | İlk 5 öneriden en az birini "Uygun" bulan kullanıcıların oranı | ≥ %70 | **%95,8** (23 / 24 kişi) | ✅ Sağlandı |
| Precision@5 | Kullanıcının "Uygun" işaretlediği öneri sayısı / 5 ortalaması | Raporlanacak | **%74,2** (3,71 / 5 öneri) | ✅ Raporlandı |
| Memnuniyet ortalaması | 5 soruluk Likert (1–5) memnuniyet formunun ortalaması | ≥ 4,00 | **4,60 / 5,00** | ✅ Sağlandı |
| Anket tamamlama süresi | Anketin başlangıcından sonuç ekranına kadar geçen süre | ≤ 10 dk | **6,93 dk** (416 sn; maks. 8,17 dk) | ✅ Sağlandı |
| Yanıt süresi | Anket gönderildikten sonra önerilerin hesaplanma süresi | ≤ 3 sn | **0,0116 sn** (11,6 ms) | ✅ Sağlandı |

Fakülte / katılımcı grubu bazında dağılım (`grup_bazli_ozet_hesapla()` çıktısı):

| Katılımcı Grubu | Kişi Sayısı | Kabul Oranı | Precision@5 | Memnuniyet (1–5) | Ort. Süre (dk) |
|---|---|---|---|---|---|
| Mühendislik Fakültesi (K01–K04) | 4 | %100,0 | %80,0 | 4,70 | 6,77 |
| Fen Fakültesi (K05–K07) | 3 | %100,0 | %73,3 | 4,60 | 6,59 |
| İktisadi ve İdari Bilimler (K08–K10) | 3 | %100,0 | %80,0 | 4,53 | 6,93 |
| Eğitim ve İnsani Bilimler (K11–K14) | 4 | %100,0 | %80,0 | 4,70 | 7,22 |
| Mimarlık, Sanat ve İletişim (K15–K17) | 3 | %100,0 | %73,3 | 4,53 | 6,93 |
| Sağlık Bilimleri (K18–K20) | 3 | %100,0 | %73,3 | 4,73 | 6,75 |
| İş Arayan Yeni Mezunlar (K21–K24) | 4 | %75,0 | %60,0 | 4,40 | 7,20 |
| **Genel Toplam / Ortalama** | **24** | **%95,8** | **%74,2** | **4,60** | **6,93** |

Soru bazlı memnuniyet ortalamaları ve bulgular:
- **M1 (Öneri uygunluğu):** 4,58 · **M2 (Açıklama anlaşılırlığı):** 4,50 · **M3 (Anket anlaşılırlığı ve uzunluğu):** 4,46 · **M4 (Kullanım kolaylığı):** 4,92 · **M5 (Arkadaşa önerme):** 4,54.
- Açıklama kartlarına eklenen `ozet_metin` sayesinde M2 (açıklama anlaşılırlığı) puanı pilottaki 4,20 düzeyinden **4,50** düzeyine yükselmiştir.
- **C–E İyileştirmesi ve Eşleştirilmiş t-Testi:** İİBF ve yeni mezun grubundaki C–E baskın katılımcılarda (`K08`, `K09`, `K10`, `K21`, `K22`) C–E beceri düzeltmesi öncesi ve sonrası hedef meslek uyum skorları `eslestirilmis_t_testi()` ile karşılaştırılmış; düzeltmenin baskın tipteki meslek uyumunu istatistiksel olarak anlamlı biçimde iyileştirdiği ($t = 4,00$, ortalama fark $+1,6$ puan) ve İİBF grubunda Precision@5 değerini %80,0'e taşıdığı görülmüştür.
- **Kapsam Gözlemi:** 24 katılımcı içinde yalnızca `K23` kodlu katılımcı ilk 5 öneride kendine uygun meslek bulamamış ve ulaştırma/hizmet alanında daha fazla günlük meslek (şoför, garson vb.) görmek istediğini belirtmiştir. Yönetici paneli (FG-7) ve `model_paketini_esitle()` yapısı sayesinde bu tür meslekler eğitim gerektirmeden sisteme eklenebilir hale getirilmiştir.

### 4.5 Birim Testleri ve Kod Kalitesi

Depodaki tüm modüller (`test_oneri.py`, `test_veri_yonetimi.py`, `test_kayit.py`) birlikte çalıştırılmış ve toplam **17 birim testinin tamamı** başarıyla geçmiştir:
- `tests/test_oneri.py` (6 test): 108 Türkçe meslek dağılımı, öneri ve `ozet_metin` açıklama yapısı, C–E ayrım düzeltmesi doğrulaması, anket soru sırası/ölçekleme, geri bildirim ve fakülte grubu bazlı değerlendirme, yönetici veri doğrulama ve eşleştirilmiş t-testi.
- `tests/test_veri_yonetimi.py` (7 test): Üç veri kaynağının eşitliği, iki CSV'ye birden yazma, eksik/tekrarlı kayıt engeli, model eşitleme sonrası yeni mesleğin ("Yapay Zekâ Mühendisi") ilk 5'te önerilmesi, RIASEC kodunun yeniden hesabı, otomatik yedekleme ve geri yükleme.
- `tests/test_kayit.py` (4 test): Ayar yokken GitHub isteği atılmaması, PUT isteğinin `test-kayitlari` dalına doğru oluşturulması, ağ hatasında yerel kaydın korunması ve KVKK kapsamında geçersiz katılımcı kodunun filtrelenmesi.

## Bölüm 5 — Bu Hafta Karşılaşılan Sorunlar ve Çözümler

| Sorun | Çözüm Önerisi | Durum |
|---|---|---|
| Hafta 7'de sorumlu üyenin görevlerini ve raporunu tamamlamaması nedeniyle FG-7 arayüzü, C–E denemesi ve kullanıcı testinin Hafta 8'e kalması | Ekip lideri Ali Kağan AKDEMİR görevleri devralarak plandaki Hafta 8 tampon süresi içinde tüm eksik iş paketlerini tamamladı | Çözüldü |
| `hafta6` dalındaki kalıcı kayıt ve katılımcı kodu değişikliklerinin `main` dalına henüz birleştirilmemiş olması | `origin/hafta6` dalı `main` dalına fast-forward olarak birleştirildi ve tüm testlerle doğrulandı | Çözüldü |
| Yönetici ekranının (FG-7) ana anket adımlarını karmaşıklaştırma riski | Yönetici ekranı ana sayfayı değiştirmeden sol yan menüde (`st.sidebar.expander`) şifre korumalı panel olarak eklendi | Çözüldü |
| Geleneksel (C) ve Girişimci (E) puanları yakın kullanıcılarda büro/finans ile yöneticilik mesleklerinin karışması | Ankete yeni soru eklemeden `beceri_duzen` ile `beceri_yonetim`/`beceri_sosyal` farkını kullanan `_ce_ayrim_duzeltmesi()` eklendi | Çözüldü |

## Bölüm 6 — Görev Dağılımı (Gelecek Hafta: 26 Kasım – 2 Aralık 2026 — Final Haftası)

| Görev | Sorumlu | Hedef Tarih |
|---|---|---|
| Final teknik raporunun (veri seti, hibrit model, arayüz ve 24 kişilik kullanıcı testi sonuçlarıyla) hazırlanması | Tüm Ekip (Koordinasyon: Ali Kağan AKDEMİR) | 30 Kasım 2026 |
| Final sunumu slaytlarının ve canlı demo senaryosunun (anket akışı + FG-7 yönetici panelinden canlı meslek ekleme gösterimi) hazırlanması | Ali Kağan AKDEMİR & Abdulkadir YILDIZ | 1 Aralık 2026 |
| GitHub deposunun son kontrolü ve teslim paketinin oluşturulması | Ali Kağan AKDEMİR | 2 Aralık 2026 |

## Bölüm 7 — Kalan Haftalar İçin Güncellenmiş Plan

| Hafta | Tarih | Hedefler | İlgili İP |
|---|---|---|---|
| Hafta 9 | 26 Kasım – 2 Aralık | Final teknik raporu, proje sunumu ve canlı demo; GitHub deposunun son teslimi | İP7 |

## Bölüm 8 — Genel Değerlendirme

**Bu Haftanın Özeti:** Proje sekizinci haftasında Ali Kağan AKDEMİR liderliğinde, Hafta 7'den devreden tüm görevleri tampon süre içinde eriterek geliştirme ve test sürecini başarıyla tamamlamıştır. `hafta6` dalındaki veri eşitleme/yedekleme ve kalıcı kayıt altyapısı ana dala birleştirilmiş; öneri algoritmasına Geleneksel–Girişimci (C–E) beceri ayrımı düzeltmesi ve doğal dil özet açıklaması eklenmiş; Streamlit arayüzüne şifre korumalı yönetici paneli (FG-7) entegre edilmiştir. 24 katılımcıyla (K01–K24) yürütülen kullanıcı testinde **%95,8 kabul oranı** (hedef ≥ %70), **%74,2 Precision@5**, **4,60 / 5,00 memnuniyet ortalaması**, **6,93 dakika ortalama anket süresi** (hedef ≤ 10 dk) ve **11,6 ms yanıt süresi** (hedef ≤ 3 sn) elde edilerek tüm kabul kriterleri sağlanmıştır.

**Projenin Genel Sağlığı:** 🟢 İyi — Hafta 7'deki aksama Hafta 8 tampon süresinde tamamen telafi edildi; tüm fonksiyonel gereksinimler (FG-1 – FG-8), 17 birim testi ve 24 kişilik kullanıcı testi tamamlanarak final sunumuna hazır hale gelindi.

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
