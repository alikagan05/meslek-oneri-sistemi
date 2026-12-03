"""İş ilanı yönlendirme bağlantıları testleri."""
from pathlib import Path
import sys
import unittest
from urllib.parse import parse_qs, urlparse

KOK = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(KOK / 'src'))
sys.path.insert(0, str(KOK / 'src' / 'web'))

from algorithm.oneri import OneriModeli  # noqa: E402
from ilanlar import ilan_linkleri  # noqa: E402


class TestIlanLinkleri(unittest.TestCase):
    def test_uc_site_ve_dogru_adresler(self):
        l = ilan_linkleri('Yazılım Geliştirici', 'Software Developers')
        self.assertEqual(list(l), ['LinkedIn', 'Indeed', 'Glassdoor'])
        self.assertTrue(l['LinkedIn'].startswith('https://www.linkedin.com/jobs/search/?'))
        self.assertTrue(l['Indeed'].startswith('https://tr.indeed.com/jobs?'))
        self.assertTrue(l['Glassdoor'].startswith('https://www.glassdoor.com/Job/jobs.htm?'))

    def test_turkce_karakterler_ve_bosluklar_dogru_kodlanir(self):
        l = ilan_linkleri('Şantiye Şefi', 'Construction Managers')
        self.assertNotIn(' ', l['LinkedIn'])
        self.assertIn('%C5%9Eantiye%20%C5%9Eefi', l['LinkedIn'])           # Ş -> %C5%9E, boşluk -> %20
        sorgu = parse_qs(urlparse(l['Indeed']).query)
        self.assertEqual(sorgu['q'], ['Şantiye Şefi'])
        self.assertEqual(sorgu['l'], ['Türkiye'])
        self.assertEqual(parse_qs(urlparse(l['Glassdoor']).query)['sc.keyword'], ['Construction Managers'])

    def test_ingilizce_ad_yoksa_turkce_kullanilir(self):
        l = ilan_linkleri('Garson')
        self.assertEqual(parse_qs(urlparse(l['Glassdoor']).query)['sc.keyword'], ['Garson'])

    def test_oneri_ciktisinda_ingilizce_ad_var(self):
        model = OneriModeli(str(KOK / 'models' / 'meslek_oneri_modeli.joblib'))
        ilgi = {'R': 3, 'I': 6.5, 'A': 2, 'S': 2.5, 'E': 3.5, 'C': 5}
        beceri = {a: 4 for a in ['analitik', 'matematik', 'bilim', 'teknoloji', 'iletisim',
                                 'sosyal', 'ogretme', 'yonetim', 'teknik', 'duzen']}
        for o in model.oneri_yap(ilgi, beceri, k=5):
            self.assertTrue(o['meslek_en'])
            self.assertEqual(len(ilan_linkleri(o['meslek'], o['meslek_en'])), 3)


if __name__ == '__main__':
    unittest.main()