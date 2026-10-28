"""Anket soruları (ayrıntılar: docs/anket_formu.md)."""

ILGI_SORULARI = {
    'R': ['Bozulan bir cihazı söküp tamir etmek',
          'Ahşap, metal gibi malzemelerle bir şey yapmak',
          'Bir makineyi veya aracı kullanmak',
          'Açık havada, fiziksel bir işte çalışmak',
          'Bir elektrik ya da tesisat arızasını bulup gidermek'],
    'I': ['Bir deneyin sonuçlarını inceleyip bir sonuca ulaşmak',
          'Bilimsel bir makale okumak ya da belgesel izlemek',
          'Zor bir matematik problemini çözmek',
          'Bir hastalığın ya da doğa olayının nedenini araştırmak',
          'Bir bilgisayar programının nasıl çalıştığını çözmek'],
    'A': ['Özgün bir resim, müzik ya da yazı ortaya koymak',
          'Bir afiş, logo ya da web sayfası tasarlamak',
          'Sahnede veya kamera önünde rol almak',
          'Bir enstrüman çalmak ya da şarkı bestelemek',
          'Fotoğraf çekmek veya video kurgulamak'],
    'S': ['Bir konuyu anlamakta zorlanan birine yardım etmek',
          'Çocuklara ya da gençlere bir şey öğretmek',
          'Sorunu olan birini dinleyip ona destek olmak',
          'Hasta veya yaşlı insanların bakımına yardım etmek',
          'Gönüllü bir sosyal sorumluluk projesinde çalışmak'],
    'E': ['Bir ekibi ortak bir hedef doğrultusunda yönlendirmek',
          'Bir ürünü ya da fikri başkalarına tanıtıp satmak',
          'Kendi işini kurmak ve yönetmek',
          'Bir toplantıda ya da tartışmada bir görüşü savunmak',
          'Bir etkinliği baştan sona organize etmek'],
    'C': ['Kayıtları ve tabloları düzenli tutup kontrol etmek',
          'Gelir-gider hesaplarını takip etmek',
          'Belgeleri belirli bir sisteme göre dosyalamak',
          'Bir formdaki bilgilerin doğruluğunu kontrol etmek',
          'Belirli kurallara ve prosedürlere göre çalışmak'],
}


def ilgi_sirasi():
    """Soruları tipler art arda gelmeyecek şekilde karışık sırada verir: [(tip, metin), ...]."""
    tipler = 'RIASEC'
    sira = []
    for j in range(5):
        for t in tipler[j:] + tipler[:j]:
            sira.append((t, ILGI_SORULARI[t][j]))
    return sira


BECERI_SORULARI = [
    ('analitik', 'Karmaşık bir problemi parçalara ayırıp mantıklı bir çözüm üretebilirim.'),
    ('matematik', 'Matematiksel hesaplamaları ve sayısal problemleri rahatça çözebilirim.'),
    ('bilim', 'Fizik, kimya veya biyoloji bilgimi problemlerin çözümünde kullanabilirim.'),
    ('teknoloji', 'Program yazabilir veya bir teknolojik sistemi tasarlayabilirim.'),
    ('iletisim', 'Okuduğumu iyi anlar, düşüncelerimi yazılı ve sözlü olarak açık ifade edebilirim.'),
    ('sosyal', 'İnsanların ne hissettiğini anlar, onları bir fikre ikna edebilirim.'),
    ('ogretme', 'Bir konuyu başkasına öğretebilir, insanlara yardımcı olmaktan keyif alırım.'),
    ('yonetim', 'Zamanı, bütçeyi ve insanları planlayıp yönetebilirim.'),
    ('teknik', 'Araç ve makineleri kullanabilir, bakımını ve onarımını yapabilirim.'),
    ('duzen', 'Bir işin kalitesini kontrol eder, küçük hataları fark ederim.'),
]

ILGI_OLCEK = {1: 'Hiç hoşlanmam', 2: 'Hoşlanmam', 3: 'Kararsızım', 4: 'Hoşlanırım', 5: 'Çok hoşlanırım'}
BECERI_OLCEK = {1: 'Çok zayıf', 2: 'Zayıf', 3: 'Orta', 4: 'İyi', 5: 'Çok iyi'}


def ilgi_puani(cevaplar):
    """Bir tipin 5 cevabının (1-5) ortalamasını modelin kullandığı 1-7 ölçeğine çevirir."""
    return 1 + (sum(cevaplar) / len(cevaplar) - 1) * 1.5
