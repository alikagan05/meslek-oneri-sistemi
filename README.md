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
│   ├── algorithm/oneri.py  # Hibrit öneri skoru ve öneri açıklaması
│   └── web/
│       ├── app.py          # Streamlit arayüzü
│       └── sorular.py      # Anket soruları ve puanlama
├── data/meslekler_tr.csv   # Türkçe adlı nihai meslek listesi (108 meslek)
├── models/                 # Eğitilmiş model paketi
├── notebooks/              # Model eğitimi (Google Colab)
├── docs/                   # Anket formu, kullanıcı testi planı
├── reports/                # Haftalık ilerleme raporları
└── requirements.txt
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
| İP2 | Veri seti hazırlama | Abdulkadir YILDIZ | ✅ Tamamlandı (108 meslek) |
| İP3 | Anket ve kullanıcı profili tasarımı | Abdulkadir YILDIZ | 🟡 Form hazır, pilot bekliyor |
| İP4 | Öneri algoritması geliştirme | Ali Kağan AKDEMİR | 🟡 Hibrit model + açıklama (v1) |
| İP5 | Arayüz ve uygulama geliştirme | Mehmet Akif DEMİRELLİ | 🟡 Prototip çalışıyor |
| İP6 | Test ve değerlendirme | Ali Kağan AKDEMİR | 🟡 Test planı hazırlandı |
| İP7 | Raporlama ve sunum | Mehmet Akif DEMİRELLİ | 🟡 Devam ediyor |

## ▶️ Uygulamayı Çalıştırma

Python 3.10 – 3.12 önerilir (model scikit-learn 1.6.1 ile kaydedildi).

```bash
pip install -r requirements.txt
streamlit run src/web/app.py
```

Uygulama `models/meslek_oneri_modeli.joblib` dosyasını kullanır. Farklı bir model dosyası için `MODEL_YOLU` ortam değişkeni verilebilir.

## 🔗 Kaynaklar

- Holland, J. L. (1997). *Making Vocational Choices*. PAR.
- [ONET Resource Center](https://www.onetcenter.org)
- Ricci vd. (2015). *Recommender Systems Handbook*. Springer.
