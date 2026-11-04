# Ekip Üyeleri İçin Görev Rehberi

**Ekip Lideri:** Ali Kağan AKDEMİR (235260035)  
Bu dosya, ekip lideri tarafından belirlenen haftalık görev dağılımını ve depoya katkıda bulunma kurallarını içerir.

---

## Hafta 5 Görevleri (29 Ekim – 4 Kasım 2026) — ✅ Tamamlandı

### 1. Ali Kağan AKDEMİR (235260035 — Ekip Lideri · Öneri Algoritması, Test ve Değerlendirme)
- [x] Anket pilotunu 5 kişiyle web arayüzü üzerinden uygulamak; tamamlanma süresini, yanıt süresini ve geri bildirimleri raporlamak (`docs/anket_formu.md`, `data/geri_bildirimler.jsonl`)
- [x] Kullanıcı testi planını kesinleştirmek ve 24 kişilik gönüllü katılımcı listesini oluşturmak (`docs/kullanici_testi_plani.md`)
- [x] Test ve pilot oturumlarını analiz edecek değerlendirme modülünü ve birim testlerini yazmak (`src/algorithm/degerlendirme.py`, `tests/test_oneri.py`)
- [x] Hafta 5 ekip koordinasyonunu yürütmek ve Hafta 5 ilerleme raporunu hazırlamak (`reports/hafta5_ilerleme_raporu.md`, `reports/hafta5_ilerleme_raporu.docx`)

### 2. Abdulkadir YILDIZ (235260143 — Veri Seti ve Model Eğitimi)
- [x] Öneri modelini 108 meslekli Türkçe nihai listeyle (`data/meslekler_tr.csv`) yeniden eğitmek, sonuçları Hafta 3 (102 meslek) ile karşılaştırmak ve model paketini güncellemek (`models/meslek_oneri_modeli.joblib`, `models/model_bilgisi.json`, `data/meslekler.csv`, `notebooks/model_egitimi.ipynb.ipynb`)
- [x] Yönetici ekranı (FG-7) için meslek ekleme/güncelleme veri yapısını ve doğrulama kurallarını tasarlamak (`src/algorithm/veri_yonetimi.py`, `docs/yonetici_veri_yapisi.md`)

### 3. Mehmet Akif DEMİRELLİ (225260024 — Proje Yönetimi, Entegrasyon ve Arayüz)
- [x] Sonuç ekranına her öneri için "Uygun / Uygun değil" değerlendirmesini (FG-6), 5 soruluk memnuniyet formunu ve anonim oturum kayıt yapısını (FG-8) eklemek (`src/web/app.py`, `src/web/kayit.py`)
- [x] Uygulamayı Streamlit Community Cloud üzerinde yayına hazır hale getirmek ve yayına almak (`README.md`, `requirements.txt`)

---

## Hafta 6 Görevleri (5 Kasım – 11 Kasım 2026) — ⏳ Planlandı

| Görev | Sorumlu | Hedef Tarih |
|---|---|---|
| Pilot gözlemlerine göre açıklama metinlerini iyileştirmek ve Geleneksel–Girişimci (C–E) ayrımını güçlendirecek özellik/ağırlık denemelerini yapmak | Ali Kağan AKDEMİR | 9 Kasım 2026 |
| Yönetici ekranını (FG-7: meslek ekleme, güncelleme ve doğrulama arayüzü) Streamlit uygulamasına entegre etmek | Mehmet Akif DEMİRELLİ | 9 Kasım 2026 |
| Yönetici ekranından eklenen/güncellenen mesleklerin model profil matrisiyle senkronizasyonunu ve yedekleme yapısını tamamlamak | Abdulkadir YILDIZ | 9 Kasım 2026 |
| Kullanıcı testinin 1. aşamasını (K01 – K10, ilk 10 katılımcı) yayındaki arayüz üzerinden yürütmek ve kayıtları doğrulamak | Tüm Ekip (Koordinasyon: Ali Kağan AKDEMİR) | 11 Kasım 2026 |

---

## Katkıda Bulunma Adımları

```bash
# 1. Repo'yu klonla veya güncelle
git clone https://github.com/alikagan05/meslek-oneri-sistemi.git
cd meslek-oneri-sistemi
git pull origin main

# 2. Kendi branch'ini oluştur
git checkout -b ismin-gorev-adi

# 3. Değişikliklerini yap, testleri çalıştır ve commit et
pytest
git add .
git commit -m "Hafta 5: açıklayıcı commit mesajı"

# 4. Push et
git push origin ismin-gorev-adi
```

### Branch İsimlendirme Kuralı

| Üye | Örnek Branch |
|---|---|
| Ali Kağan AKDEMİR | `alikagan-pilot-ve-test` |
| Abdulkadir YILDIZ | `abdulkadir-model` |
| Mehmet Akif DEMİRELLİ | `mehmetakif-arayuz` |
