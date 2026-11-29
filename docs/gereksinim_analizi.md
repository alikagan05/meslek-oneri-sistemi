# Gereksinim Analizi – Meslek Öneri Sistemi

**Hazırlayan:** Mehmet Akif DEMİRELLİ (İP1 — Literatür ve gereksinim analizi)

## 1. Amaç, Kapsam ve Paydaşlar

Sistem, kullanıcının ilgi alanı (RIASEC) ve beceri bilgisini alıp en uygun 5 mesleği uyum yüzdesi ve açıklamasıyla öneren web tabanlı bir uygulamadır. Kapsam; meslek veri seti, anket, öneri algoritması, sonuç ekranı ve kullanıcı testidir. İş ilanı eşleştirme ve eğitim/sertifika önerisi kapsam dışıdır.

**Paydaşlar:** Öğrenciler ve iş arayanlar (son kullanıcı), proje ekibi (geliştirici/yönetici), ders sorumlusu ve kariyer danışmanı (değerlendirici).

## 2. Fonksiyonel Gereksinimler

| No | Gereksinim | Öncelik |
|---|---|---|
| FG-1 | Sistem, RIASEC ilgi soruları ve 1–5 ölçekli beceri sorularından oluşan bir anket sunmalıdır. | Yüksek |
| FG-2 | Sistem, anket yanıtlarından kullanıcı ilgi ve beceri vektörünü oluşturmalıdır. | Yüksek |
| FG-3 | Sistem, kullanıcı vektörünü en az 100 meslekle kosinüs benzerliği ile karşılaştırıp uyum skoru hesaplamalıdır. | Yüksek |
| FG-4 | Sistem, en uygun 5 mesleği uyum yüzdesiyle sıralı göstermelidir. | Yüksek |
| FG-5 | Sistem, her öneri için eşleşen ilgi/becerileri ve eksik becerileri açıklamalıdır. | Yüksek |
| FG-6 | Kullanıcı, önerileri "uygun / uygun değil" olarak puanlayabilmelidir. | Orta |
| FG-7 | Yönetici, veri setine meslek ekleyip güncelleyebilmelidir. | Orta |
| FG-8 | Sistem, anket sonuçlarını ve geri bildirimleri test analizi için kaydetmelidir. | Orta |

## 3. Fonksiyonel Olmayan Gereksinimler

- **Kullanılabilirlik:** Anket en fazla 10 dakikada tamamlanmalı; arayüz Türkçe ve mobil uyumlu olmalıdır.
- **Performans:** Sonuçlar anket gönderildikten sonra en fazla 3 saniyede görüntülenmelidir.
- **Doğruluk:** Test kullanıcılarının en az %70'i ilk 5 öneriden en az birini uygun bulmalıdır.
- **Açıklanabilirlik:** Her uyum skorunun hangi ilgi ve becerilerden oluştuğu gösterilmelidir.
- **Gizlilik:** Kullanıcı verisi anonim saklanmalı, KVKK'ya uygun olarak paylaşılmamalıdır.
- **Sürdürülebilirlik:** Kod Python ile modüler yazılmalı, GitHub'da sürüm kontrolüyle tutulmalıdır.

## 4. Veri, Kısıtlar ve Kabul Kriterleri

**Veri:** Her meslek kaydında ad, açıklama, RIASEC kodu, gerekli beceriler ve beceri düzeyi bulunmalıdır. Kaynak O*NET'tir; Türkçe karşılıklar İŞKUR ve Meslek Standartlarından uyarlanır.

**Kısıtlar:** Proje dönem süresiyle sınırlı, 3 kişilik ekiple ve açık kaynak araçlarla (Python, scikit-learn, Flask/Django veya Streamlit) geliştirilecektir. Kullanıcıların anketi dürüst yanıtladığı varsayılmaktadır.

**Kabul kriterleri:** 100 meslekli veri seti hazır, tüm ekranlar çalışır durumda; en az 20 kullanıcıyla test yapılmış, Precision@5 ve memnuniyet sonuçları raporlanmış olmalıdır.

## 5. İzlenebilirlik Matrisi

| İş Paketi | Karşıladığı gereksinimler |
|---|---|
| İP1 Literatür ve gereksinim analizi | Gereksinimleri üretir |
| İP2 Veri seti hazırlama | FG-3, FG-7 |
| İP3 Anket ve kullanıcı profili | FG-1, FG-2 |
| İP4 Öneri algoritması | FG-3, FG-4, FG-5 |
| İP5 Arayüz ve uygulama | FG-1, FG-4, FG-5, FG-6, FG-8 |
| İP6 Test ve değerlendirme | Kabul kriterleri |
| İP7 Raporlama ve sunum | Dokümantasyon |
