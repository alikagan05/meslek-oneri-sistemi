# Meslek Öneri Sistemi

**Fırat Üniversitesi — Bilgisayar Mühendisliği Tasarım Dersi Projesi**

> Kullanıcının ilgi alanları ve becerilerini girdi olarak alıp uygun meslekleri uyum puanıyla öneren web tabanlı bir sistem.

---

## 🎯 Proje Hakkında

Bu proje, içerik tabanlı öneri sistemi (content-based recommendation) yaklaşımı ve Holland'ın RIASEC kuramı kullanılarak geliştirilmektedir.

**Temel Özellikler:**
- RIASEC tabanlı ilgi alanı anketi
- O*NET veri seti kullanılarak meslek-beceri eşleştirmesi
- Kosinüs benzerliği ile uyum skoru hesaplama
- Her öneri için "neden bu meslek?" açıklaması
- En az 100 meslekten oluşan yapılandırılmış veri seti

## 👥 Ekip

| Üye | Numara | Rol |
|-----|--------|-----|
| Mehmet Akif DEMİRELLİ | 225260024 | Proje yönetimi, entegrasyon, arayüz |
| Abdulkadir YILDIZ | 235260143 | Veri toplama ve veritabanı |
| Ali Kağan AKDEMİR | 235260035 | Öneri algoritması ve modelleme |

## 📁 Klasör Yapısı

```
meslek-oneri-sistemi/
├── src/
│   ├── algorithm/      # Öneri algoritması (kosinüs benzerliği, RIASEC)
│   └── web/            # Web arayüzü (Flask/Streamlit)
├── data/               # Meslek ve beceri veri setleri
├── tests/              # Test dosyaları
├── docs/               # Dokümantasyon
├── reports/            # Haftalık ilerleme raporları
└── README.md
```

## 🛠️ Kullanılan Teknolojiler

- **Python** — Ana programlama dili
- **pandas, scikit-learn** — Veri işleme ve algoritma
- **Flask / Streamlit** — Web arayüzü
- **O*NET** — Meslek veri tabanı
- **Git / GitHub** — Sürüm kontrolü

## 📊 İş Paketleri

| İP | İş Paketi | Sorumlu | Durum |
|----|-----------|---------|-------|
| İP1 | Literatür ve gereksinim analizi | Mehmet Akif DEMİRELLİ | ✅ Tamamlandı |
| İP2 | Veri seti hazırlama | Abdulkadir YILDIZ | 🟡 Devam Ediyor |
| İP3 | Anket ve kullanıcı profili tasarımı | Abdulkadir YILDIZ | 🟡 Devam Ediyor |
| İP4 | Öneri algoritması geliştirme | Ali Kağan AKDEMİR | 🟡 Başlandı |
| İP5 | Arayüz ve uygulama geliştirme | Mehmet Akif DEMİRELLİ | 🔵 Hazırlık |
| İP6 | Test ve değerlendirme | Ali Kağan AKDEMİR | ⏳ Bekliyor |
| İP7 | Raporlama ve sunum | Mehmet Akif DEMİRELLİ | ⏳ Bekliyor |

## 🔗 Kaynaklar

- Holland, J. L. (1997). *Making Vocational Choices*. PAR.
- [ONET Resource Center](https://www.onetcenter.org)
- Ricci vd. (2015). *Recommender Systems Handbook*. Springer.
