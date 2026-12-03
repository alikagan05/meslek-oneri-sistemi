"""Kullanıcı testi kayıtlarının kalıcı saklanması testleri (Hafta 6).

Gerçek GitHub'a bağlanılmaz; ağ isteği unittest.mock ile taklit edilir.
"""
import base64
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest import mock

KOK = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(KOK / 'src' / 'web'))

import kayit  # noqa: E402

ONERILER = [{'sira': i, 'meslek': f'Meslek {i}', 'riasec_kodu': 'IRC', 'uyum': 90 - i} for i in range(1, 6)]


def ornek_oturum(yol, **ek):
    return kayit.oturum_kaydet(
        ilgi={'R': 4, 'I': 6, 'A': 2, 'S': 2, 'E': 3, 'C': 5}, beceri={'analitik': 4},
        oneriler=ONERILER, uygunluk={1: True, 2: True, 3: False, 4: False, 5: True},
        memnuniyet={'m1': 5, 'm2': 4, 'm3': 4, 'm4': 5, 'm5': 4},
        anket_suresi_sn=400, yanit_suresi_sn=0.01, dosya_yolu=yol, **ek)


class SahteYanit:
    status = 201

    def __enter__(self):
        return self

    def __exit__(self, *a):
        return False


class TestKaliciKayit(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.yol = Path(self.tmp.name) / 'kayit.jsonl'

    def tearDown(self):
        self.tmp.cleanup()

    def test_ayar_yoksa_github_denenmez(self):
        with mock.patch.dict('os.environ', {}, clear=True), \
             mock.patch('urllib.request.urlopen') as urlopen:
            sonuc = ornek_oturum(self.yol)
        urlopen.assert_not_called()
        self.assertFalse(sonuc['uzak_kayit_basarili'])
        self.assertEqual(len(kayit.kayitlari_oku(self.yol)), 1)      # yerel kayıt yine yapılır

    def test_github_istegi_dogru_olusturulur(self):
        ortam = {'GITHUB_TOKEN': 'deneme', 'GITHUB_REPO': 'kisi/depo', 'GITHUB_BRANCH': 'test-kayitlari'}
        with mock.patch.dict('os.environ', ortam, clear=True), \
             mock.patch('urllib.request.urlopen', return_value=SahteYanit()) as urlopen:
            sonuc = ornek_oturum(self.yol, oturum_id='abc12345', tarih='2026-11-13T10:00:00',
                                 katilimci_kodu='k03')
        self.assertTrue(sonuc['uzak_kayit_basarili'])
        istek = urlopen.call_args[0][0]
        self.assertEqual(istek.get_method(), 'PUT')
        self.assertTrue(istek.full_url.endswith('/repos/kisi/depo/contents/'
                                                'data/kullanici_testi/2026-11-13_abc12345.json'))
        govde = json.loads(istek.data)
        self.assertEqual(govde['branch'], 'test-kayitlari')
        icerik = json.loads(base64.b64decode(govde['content']))
        self.assertEqual(icerik['katilimci_kodu'], 'K03')
        self.assertAlmostEqual(icerik['precision_at_5'], 0.6)
        self.assertNotIn('uzak_kayit_basarili', icerik)

    def test_github_hatasi_uygulamayi_durdurmaz(self):
        ortam = {'GITHUB_TOKEN': 'deneme', 'GITHUB_REPO': 'kisi/depo'}
        with mock.patch.dict('os.environ', ortam, clear=True), \
             mock.patch('urllib.request.urlopen', side_effect=OSError('ağ yok')):
            sonuc = ornek_oturum(self.yol)
        self.assertFalse(sonuc['uzak_kayit_basarili'])
        self.assertEqual(len(kayit.kayitlari_oku(self.yol)), 1)

    def test_gecersiz_katilimci_kodu_kaydedilmez(self):
        sonuc = ornek_oturum(self.yol, katilimci_kodu='Ahmet', uzak_kayit=False)
        self.assertEqual(sonuc['katilimci_kodu'], '')

    def test_otomatik_kayit_ve_ayni_oturumun_guncellenmesi(self):
        ilk = kayit.oturum_kaydet(
            ilgi={'R': 4, 'I': 6, 'A': 2, 'S': 2, 'E': 3, 'C': 5}, beceri={'analitik': 4},
            oneriler=ONERILER, uygunluk={}, memnuniyet={},
            anket_suresi_sn=350, yanit_suresi_sn=0.01, dosya_yolu=self.yol,
            oturum_id='oto12345', uzak_kayit=False)
        self.assertFalse(ilk['geri_bildirim_verildi'])
        self.assertIsNone(ilk['precision_at_5'])
        self.assertEqual(len(kayit.kayitlari_oku(self.yol)), 1)

        guncel = ornek_oturum(self.yol, oturum_id='oto12345', uzak_kayit=False)
        self.assertTrue(guncel['geri_bildirim_verildi'])
        self.assertAlmostEqual(guncel['precision_at_5'], 0.6)
        okunan = kayit.kayitlari_oku(self.yol)
        self.assertEqual(len(okunan), 1)
        self.assertTrue(okunan[0]['geri_bildirim_verildi'])


if __name__ == '__main__':
    unittest.main()