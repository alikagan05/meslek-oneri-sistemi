# Meslek Öneri Sistemi

**Fırat Üniversitesi — Bilgisayar Mühendisliği Tasarım Dersi Projesi**

> Kullanıcının ilgi alanları ve becerilerini girdi olarak alıp uygun meslekleri uyum puanıyla öneren web tabanlı bir sistem.

---

## 🎯 Proje Hakkında

Bu proje, içerik tabanlı öneri sistemi (content-based recommendation) yaklaşımı ve Holland'ın RIASEC kuramı kullanılarak geliştirilmektedir.

**Temel Özellikler:**
- RIASEC tabanlı ilgi alanı ve beceri anketi (30 ilgi + 10 beceri sorusu)
- O*NET 31.0 veri seti kullanılarak meslek-beceri eşleştirmesi
- Merkezlenmiş kosinüs benzerliği + Lojistik Regresyon hibrit uyum skoru hesaplama
- Her öneri için "neden bu meslek?" açıklaması (eşleşen ilgiler, eşleşen beceriler, geliştirilmesi gereken beceriler)
- 108 Türkçe adlı meslekten (her RIASEC tipinden 18 meslek) oluşan dengeli veri seti
- Öneri uygunluk değerlendirmesi (FG-6), memnuniyet formu ve KVKK uyumlu anonim oturum kaydı (FG-8)

## 👥 Ekip

| Üye | Numara | Rol |
|-----|--------|-----|
| Mehmet Akif DEMİRELLİ | 225260024 | Proje yönetimi, entegrasyon, arayüz |
| Abdulkadir YILDIZ | 235260143 | Veri seti ve model eğitimi |
| Ali Kağan AKDEMİR | 235260035 | Ekip Lideri — Öneri algoritması, test ve değerlendirme |

## 📁 Klasör Yapısı

```
meslek-oneri-sistemi/
├── src/
│   ├── algorithm/
│   │   ├── oneri.py            # Hibrit öneri skoru ve öneri açıklaması
│   │   ├── degerlendirme.py    # Pilot ve kullanıcı testi değerlendirme ölçütleri
│   │   └── veri_yonetimi.py    # Yönetici ekranı (FG-7) veri doğrulama ve güncelleme
│   └── web/
│       ├── app.py              # Streamlit web arayüzü
│       ├── sorular.py          # Anket soruları ve ölçek dönüşümü
│       └── kayit.py            # Geri bildirim ve anonim oturum kaydı (FG-6, FG-8)
├── data/
│   ├── meslekler_tr.csv        # Türkçe adlı nihai meslek listesi (108 meslek)
│   ├── meslekler.csv           # 16 boyutlu ilgi + beceri profilleriyle tam veri seti
│   └── geri_bildirimler.jsonl  # Anonim pilot ve kullanıcı testi oturum kayıtları
├── models/                     # Eğitilmiş hibrit model paketi (108 Türkçe meslek)
├── notebooks/                  # Model eğitimi (Google Colab)
├── docs/                       # Anket formu + pilot sonuçları, kullanıcı testi planı, FG-7 şeması
├── tests/                      # Birim testleri (unittest / pytest)
├── reports/                    # Haftalık ilerleme raporları (Hafta 1 – Hafta 5)
└── requirements.txt
```

## 🛠️ Kullanılan Teknolojiler

- **Python** — Ana programlama dili
- **pandas, numpy, scikit-learn** — Veri işleme ve hibrit öneri modeli
- **Streamlit** — Web arayüzü
- **O*NET 31.0** — Meslek veri tabanı
- **Git / GitHub** — Sürüm kontrolü

## 📊 İş Paketleri

| İP | İş Paketi | Sorumlu | Durum |
|----|-----------|---------|-------|
| İP1 | Literatür ve gereksinim analizi | Mehmet Akif DEMİRELLİ | ✅ Tamamlandı |
| İP2 | Veri seti hazırlama | Abdulkadir YILDIZ | ✅ Tamamlandı (108 Türkçe meslek + FG-7 veri yapısı) |
| İP3 | Anket ve kullanıcı profili tasarımı | Abdulkadir YILDIZ & Ali Kağan AKDEMİR | ✅ Tamamlandı (40 soru + 5 kişilik pilot uygulama) |
| İP4 | Öneri algoritması geliştirme | Ali Kağan AKDEMİR | ✅ Hibrit model (108 meslek, Hit@5 %83,3) + açıklama (v1) |
| İP5 | Arayüz ve uygulama geliştirme | Mehmet Akif DEMİRELLİ | ✅ Anket, sonuç, geri bildirim (FG-6/FG-8) yayında |
| İP6 | Test ve değerlendirme | Ali Kağan AKDEMİR | 🟡 Pilot tamamlandı (%100 kabul, P@5 %72); 24 kişilik test başlıyor |
| İP7 | Raporlama ve sunum | Tüm Ekip | 🟡 Hafta 5 raporu tamamlandı |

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

## 🔗 Kaynaklar

- Holland, J. L. (1997). *Making Vocational Choices*. PAR.
- [O*NET Resource Center](https://www.onetcenter.org)
- Ricci vd. (2015). *Recommender Systems Handbook*. Springer.
