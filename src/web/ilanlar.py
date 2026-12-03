"""İş ilanı yönlendirme bağlantıları (kapsam genişletmesi).

Önerilen meslek adıyla LinkedIn, Indeed ve Glassdoor'un kendi iş ilanı arama sayfalarına
giden bağlantılar oluşturur. Sitelerden veri çekilmez (API veya scraping yok); kullanıcı
butona bastığında ilgili sitenin güncel arama sonuçları yeni sekmede açılır.
"""
from urllib.parse import urlencode, quote

KONUM = 'Türkiye'


def _url(adres: str, parametreler: dict) -> str:
    """Türkçe karakterleri ve boşlukları doğru kodlayarak tam adres üretir (ş -> %C5%9F, boşluk -> %20)."""
    return f'{adres}?{urlencode(parametreler, quote_via=quote)}'


def ilan_linkleri(meslek_tr: str, meslek_en: str = None) -> dict:
    """Meslek için 3 sitenin iş ilanı arama bağlantılarını döndürür.

    meslek_tr: Türkçe meslek adı (LinkedIn ve Indeed Türkiye aramasında kullanılır)
    meslek_en: İngilizce (O*NET) meslek adı; Glassdoor'da daha çok sonuç verdiği için tercih edilir.
               Verilmezse Türkçe ad kullanılır.
    """
    meslek_tr = (meslek_tr or '').strip()
    meslek_en = (meslek_en or meslek_tr).strip()
    return {
        'LinkedIn': _url('https://www.linkedin.com/jobs/search/',
                         {'keywords': meslek_tr, 'location': KONUM}),
        'Indeed': _url('https://tr.indeed.com/jobs', {'q': meslek_tr, 'l': KONUM}),
        'Glassdoor': _url('https://www.glassdoor.com/Job/jobs.htm', {'sc.keyword': meslek_en}),
    }