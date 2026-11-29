# Literatür Analizi

**Proje:** İlgi Alanlarına ve Becerilere Göre Meslek Öneri Sistemi
**Hazırlayan:** Mehmet Akif DEMİRELLİ (İP1 — Literatür ve gereksinim analizi)
**Ekip:** Minik Mühendisler — Fırat Üniversitesi, Bilgisayar Mühendisliği Tasarım Dersi

---

## 1. Amaç

Bu doküman, meslek öneri sisteminin dayandığı kuramsal çerçeveyi, veri kaynaklarını, öneri yöntemlerini ve benzer sistemleri özetler. Amaç, projede seçilen yaklaşımın (RIASEC + O*NET + içerik tabanlı öneri) neden uygun olduğunu göstermek ve mevcut sistemlerdeki eksikleri belirlemektir.

## 2. Kuramsal Çerçeve: Holland RIASEC Kuramı

Holland (1997), kişilerin mesleki ilgilerini altı tipte toplar:

| Kod | Tip | Kısa tanım | Örnek meslekler |
|-----|-----|-----------|-----------------|
| R | Gerçekçi (Realistic) | Elle, araç-gereçle, somut işlerle çalışmayı sever | Makine teknisyeni, elektrikçi |
| I | Araştırmacı (Investigative) | Analiz, problem çözme, bilimsel düşünme | Yazılım mühendisi, biyolog |
| A | Sanatsal (Artistic) | Yaratıcılık, özgün üretim, ifade | Grafik tasarımcı, yazar |
| S | Sosyal (Social) | İnsanlara yardım etme, öğretme | Öğretmen, psikolojik danışman |
| E | Girişimci (Enterprising) | Liderlik, ikna, risk alma | Satış müdürü, girişimci |
| C | Geleneksel (Conventional) | Düzen, kurallar, veriyle çalışma | Muhasebeci, veri giriş uzmanı |

**Projeye katkısı:**
- Kuramın temel varsayımı, kişinin ilgi tipiyle uyumlu bir çalışma ortamında daha memnun ve başarılı olacağıdır. Bu, uyum skorunun ilgi bileşeninin kuramsal dayanağıdır.
- Kullanıcı 6 boyutlu bir ilgi vektörüyle, her meslek de aynı 6 boyutla temsil edilebilir. Bu sayede ikisi doğrudan karşılaştırılabilir.
- Holland altıgeninde komşu tipler (ör. R–I) birbirine yakın, karşıt tipler (ör. R–S) uzaktır. Bu bilgi ileride benzerlik hesabında ağırlıklandırma için kullanılabilir.

## 3. Veri Kaynağı: O*NET

O*NET (Occupational Information Network), ABD Çalışma Bakanlığı destekli, açık erişimli bir meslek veri tabanıdır (O*NET Resource Center).

**Projede kullanılacak alanlar:**
- **Interests:** Her meslek için RIASEC puanları → meslek ilgi vektörü
- **Skills:** Beceri listesi ile her becerinin önem ve düzey puanları → meslek beceri vektörü
- **Task Statements / Occupation Description:** Meslek görev metinleri → TF-IDF ile metin tabanlı eşleştirme
- **Occupation Data:** Meslek kodu, adı, tanımı

**Kısıtlar ve çözümler:**
- Veri İngilizce ve ABD iş piyasasına göredir. Meslek adları ve açıklamalar Türkçeye çevrilecek, Türkiye karşılıkları İŞKUR ve Meslek Standartları kaynaklarıyla eşleştirilecektir.
- Veri seti çok büyüktür. Proje hedefi doğrultusunda en az 100 meslek seçilecek ve meslek grupları dengeli dağıtılacaktır.

## 4. Öneri Sistemi Yaklaşımları

Ricci vd. (2015) öneri sistemlerini üç ana grupta inceler:

| Yaklaşım | Çalışma mantığı | Avantaj | Dezavantaj | Bu proje için uygunluk |
|----------|-----------------|---------|-----------|------------------------|
| İşbirlikçi filtreleme | Benzer kullanıcıların tercihlerine bakar | Gizli örüntüleri yakalar | Geçmiş kullanıcı verisi gerektirir (soğuk başlangıç) | Düşük — elimizde kullanıcı geçmişi yok |
| İçerik tabanlı | Kullanıcı profilini öğe özellikleriyle karşılaştırır | Yeni kullanıcıda bile çalışır, açıklanabilir | Özellik mühendisliği gerektirir | **Yüksek — seçilen yaklaşım** |
| Hibrit | İkisini birleştirir | Daha isabetli | Daha karmaşık, daha çok veri ister | Gelecek çalışma |

**Sonuç:** Kariyer önerisinde kullanıcıların geçmiş değerlendirme verisi bulunmadığından (soğuk başlangıç problemi) içerik tabanlı yaklaşım seçilmiştir. Bu yaklaşım ayrıca "neden bu meslek?" açıklamasını doğal olarak destekler. Toplanan geri bildirimlerle ileride hibrit modele geçilebilir.

## 5. Kullanılacak Teknikler

### 5.1 TF-IDF
Salton ve Buckley (1988) tarafından sistematik olarak incelenen TF-IDF, bir terimin belgedeki sıklığını (TF) tüm belgelerdeki yaygınlığıyla (IDF) dengeler. Meslek görev ve beceri metinlerini sayısal vektöre çevirmek için kullanılacaktır.

### 5.2 Kosinüs Benzerliği
İki vektör arasındaki açının kosinüsüdür. Değer 0 ile 1 arasında yorumlanır (pozitif vektörlerde). Vektör uzunluğundan etkilenmediği için farklı ölçekli profilleri karşılaştırmaya uygundur.

```
benzerlik(u, m) = (u · m) / (||u|| × ||m||)
```

### 5.3 Uyum Skoru
İlgi ve beceri benzerlikleri ağırlıklı toplamla birleştirilecektir:

```
uyum = α × benzerlik_ilgi + (1 − α) × benzerlik_beceri
```

α değeri (ör. 0.5, 0.6, 0.7) test kullanıcılarıyla denenerek seçilecektir.

### 5.4 Alternatif: k-En Yakın Komşu (k-NN)
Karşılaştırma amacıyla, kullanıcı vektörüne en yakın k mesleği bulan k-NN yöntemi de denenecektir. scikit-learn (Pedregosa vd., 2011) içindeki `NearestNeighbors` ve `cosine_similarity` fonksiyonları kullanılacaktır.

## 6. Benzer Sistemler

| Sistem | Yaklaşım | Güçlü yön | Eksik yön (projemiz açısından) |
|--------|---------|-----------|-------------------------------|
| O*NET Interest Profiler / My Next Move | RIASEC ilgi anketi → meslek listesi | Kuramsal temeli güçlü, ücretsiz | Beceri düzeyini hesaba katmaz, Türkçe değil, Türkiye'ye uyarlanmamış |
| Ticari kariyer testleri (ör. CareerExplorer, Truity) | Kişilik/ilgi testi + eşleştirme | Kullanıcı deneyimi iyi | Algoritma kapalı, açıklama sınırlı, çoğu ücretli |
| İŞKUR meslek tanıtım kaynakları | Meslek bilgi sayfaları | Türkiye'ye özgü, resmi | Kişiye özel öneri üretmez |

## 7. Literatürdeki Boşluk ve Projenin Katkısı

İncelenen sistemlerde şu eksikler öne çıkmaktadır:
1. **İlgi ve becerinin birlikte kullanılmaması:** Çoğu sistem yalnızca ilgiye bakar. Projemiz ilgi ve beceri benzerliğini birleştirir.
2. **Açıklama eksikliği:** Öneriler genelde yalnızca liste olarak sunulur. Projemiz her öneri için eşleşen ve eksik becerileri gösterir.
3. **Türkçe ve yerel uyarlama eksikliği:** Projemiz O*NET verisini Türkçe ve Türkiye meslek kaynaklarıyla uyarlar.
4. **Ölçülebilir değerlendirme:** Başarı Precision@5 ve kullanıcı memnuniyetiyle ölçülecektir (hedef: test kullanıcılarının en az %70'i ilk 5 öneriden en az birini uygun bulmalı).

## 8. Sonraki Adımlar

- [ ] O*NET Interests ve Skills dosyalarından örnek meslek seti çıkarmak (İP2 — Abdulkadir)
- [ ] RIASEC anket sorularını bu analizdeki tip tanımlarına göre yazmak (İP3 — Abdulkadir)
- [ ] Kosinüs benzerliği ile ilk prototip algoritmayı kodlamak (İP4 — Ali Kağan)
- [ ] Anket ve sonuç ekranı için arayüz prototipi (İP5 — Mehmet Akif)

## Kaynaklar

1. Holland, J. L. (1997). *Making Vocational Choices: A Theory of Vocational Personalities and Work Environments* (3rd ed.). Psychological Assessment Resources.
2. O*NET Resource Center. *O*NET OnLine – Occupational Information Network.* https://www.onetcenter.org
3. Ricci, F., Rokach, L., & Shapira, B. (Eds.). (2015). *Recommender Systems Handbook* (2nd ed.). Springer.
4. Salton, G., & Buckley, C. (1988). Term-weighting approaches in automatic text retrieval. *Information Processing & Management, 24*(5), 513–523.
5. Pedregosa, F., vd. (2011). Scikit-learn: Machine Learning in Python. *Journal of Machine Learning Research, 12*, 2825–2830.
