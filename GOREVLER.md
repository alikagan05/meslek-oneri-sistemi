## Ekip Üyeleri İçin Görev Rehberi

Bu dosya, ekip üyelerinin repo'ya nasıl katkıda bulunacağını açıklar.

---

### Abdulkadir YILDIZ — Görevlerin

**Bu Hafta (15 Ekim'e kadar):**
- [ ] O*NET veri setini incele ve `data/` klasörüne kaydet
- [ ] Meslek-beceri eşleştirme tablosunun taslağını oluştur
- [ ] RIASEC anket sorularının ilk taslağını `docs/anket_taslagi.md` olarak yükle

**Gelecek Hafta (21 Ekim'e kadar):**
- [ ] En az 50 meslek içeren veri setini tamamla
- [ ] RIASEC anket formunu tamamla

---

### Mehmet Akif DEMİRELLİ — Görevlerin

**Bu Hafta:**
- [ ] Geçen haftaki literatür analizini `docs/literatur_analizi.md` olarak ekle

**Gelecek Hafta (21 Ekim'e kadar):**
- [ ] Flask veya Streamlit ile basit bir web arayüzü prototipi yap
- [ ] Prototip tasarımını `src/web/` klasörüne ekle

---

### Katkıda Bulunma Adımları

```bash
# 1. Repo'yu klonla
git clone https://github.com/alikagan05/meslek-oneri-sistemi.git
cd meslek-oneri-sistemi

# 2. Kendi branch'ini oluştur
git checkout -b ismin-gorev-adi
# Örnek: git checkout -b abdulkadir-veri-seti

# 3. Değişikliklerini yap, sonra commit et
git add .
git commit -m "Açıklayıcı bir mesaj yaz"

# 4. Push et
git push origin ismin-gorev-adi

# 5. GitHub'da Pull Request aç
```

---

### Branch İsimlendirme Kuralı

| Kim | Örnek Branch |
|-----|-------------|
| Ali Kağan | `alikagan-algoritma-v1` |
| Abdulkadir | `abdulkadir-veri-seti` |
| Mehmet Akif | `mehmetakif-arayuz` |

---

> **Not:** Doğrudan `main` branch'e push etme! Her zaman kendi branch'inden PR aç.
