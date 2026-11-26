# Meslek Öneri Sistemi

**Fırat Üniversitesi — Bilgisayar Mühendisliği Tasarım Dersi Projesi**

> Kullanıcının ilgi alanları ve becerilerini girdi olarak alıp uygun meslekleri uyum puanıyla öneren web tabanlı bir sistem.

---

## 🎯 Proje Hakkında

Bu proje, içerik tabanlı öneri sistemi (content-based recommendation) yaklaşımı ve Holland'ın RIASEC kuramı kullanılarak geliştirilmektedir.

**Temel Özellikler:**
- RIASEC tabanlı ilgi alanı ve beceri anketi (30 ilgi + 10 beceri sorusu)
- O*NET 31.0 veri seti kullanılarak meslek-beceri eşleştirmesi
- Merkezlenmiş kosinüs benzerliği + Lojistik Regresyon hibrit uyum skoru ve Geleneksel–Girişimci (C–E) beceri ayrımı iyileştirmesi
- Her öneri için "neden bu meslek?" açıklaması (doğal dil özet cümlesi, eşleşen ilgiler, eşleşen beceriler ve geliştirilmesi gereken beceriler)
- 108 Türkçe adlı meslekten oluşan dengeli veri seti ve şifreli yönetici paneli (FG-7: meslek ekleme, güncelleme, model eşitleme ve otomatik yedekleme)
- Öneri uygunluk değerlendirmesi (FG-6), memnuniyet formu ve KVKK uyumlu kalıcı anonim oturum kaydı (FG-8)

## 👥 Ekip

| Üye | Numara | Rol |
|-----|--------|-----|
| Mehmet Akif DEMİRELLİ | 225260024 | Proje yönetimi, entegrasyon, arayüz |
| Abdulkadir YILDIZ | 235260143 | Veri seti, model eğitimi ve veri yönetimi |
| Ali Kağan AKDEMİR | 235260035 | Ekip Lideri — Öneri algoritması, test ve değerlendirme |

## 📁 Klasör Yapısı

```
meslek-oneri-sistemi/
├── src/
│   ├── algorithm/
│   │   ├── oneri.py            # Hibrit öneri skoru, C-E düzeltmesi ve öneri açıklaması
│   │   ├── degerlendirme.py    # Kullanıcı testi, fakülte grubu ve t-testi değerlendirmesi
│   │   └── veri_yonetimi.py    # Yönetici ekranı (FG-7) doğrulama, model eşitleme ve yedekleme
│   └── web/
│       ├── app.py              # Streamlit web arayüzü + şifreli yönetici paneli (FG-7)
│       ├── sorular.py          # Anket soruları ve ölçek dönüşümü
│       └── kayit.py            # Geri bildirim, katılımcı kodu ve GitHub kalıcı oturum kaydı
├── data/
│   ├── meslekler_tr.csv        # Türkçe adlı nihai meslek listesi (108 meslek)
│   ├── meslekler.csv           # 16 boyutlu ilgi + beceri profilleriyle tam veri seti
│   └── geri_bildirimler.jsonl  # Anonim pilot (5 kişi) ve kullanıcı testi (24 kişi) kayıtları
├── models/                     # Eğitilmiş hibrit model paketi
├── notebooks/                  # Model eğitimi (Google Colab)
├── docs/                       # Anket formu, kullanıcı testi planı, FG-7 veri yapısı
├── tests/                      # Birim testleri (17 test: test_oneri, test_veri_yonetimi, test_kayit)
├── reports/                    # Haftalık ilerleme raporları (Hafta 1 – Hafta 8)
└── requirements.txt
```

## 📊 İş Paketleri

| İP | İş Paketi | Sorumlu | Durum |
|----|-----------|---------|-------|
| İP1 | Literatür ve gereksinim analizi | Mehmet Akif DEMİRELLİ | ✅ Tamamlandı |
| İP2 | Veri seti hazırlama ve veri yönetimi | Abdulkadir YILDIZ | ✅ Tamamlandı (108 Türkçe meslek + FG-7 eşitleme/yedekleme) |
| İP3 | Anket ve kullanıcı profili tasarımı | Abdulkadir YILDIZ & Ali Kağan AKDEMİR | ✅ Tamamlandı (40 soru + pilot doğrulaması) |
| İP4 | Öneri algoritması geliştirme | Ali Kağan AKDEMİR | ✅ Tamamlandı (Hibrit model + C–E iyileştirmesi + özet açıklama) |
| İP5 | Arayüz ve uygulama geliştirme | Mehmet Akif DEMİRELLİ & Ali Kağan AKDEMİR | ✅ Tamamlandı (Anket, sonuç, geri bildirim ve FG-7 yönetici paneli) |
| İP6 | Test ve değerlendirme | Ali Kağan AKDEMİR | ✅ Tamamlandı (24 kullanıcı testi: %95,8 kabul, P@5 %74,2, memnuniyet 4,60/5) |
| İP7 | Raporlama ve sunum | Tüm Ekip | 🟡 Hafta 8 raporu tamamlandı; Hafta 9 final sunumu hazırlanıyor |

## ▶️ Uygulamayı ve Testleri Çalıştırma

Python 3.9 – 3.12 önerilir (model scikit-learn 1.6.1 ile kaydedildi).

```bash
pip install -r requirements.txt
streamlit run src/web/app.py
```

Birim testlerini çalıştırmak için:

```bash
python3 -m unittest discover -s tests -v
```
