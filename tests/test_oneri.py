"""Meslek öneri sistemi birim testleri (Hafta 5–8).

Sorumlu: Ali Kağan AKDEMİR (İP4 & İP6)
"""
from pathlib import Path
import sys
import tempfile
import unittest

KOK = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(KOK / 'src'))
sys.path.insert(0, str(KOK / 'src' / 'web'))

from algorithm.degerlendirme import (  # noqa: E402
    eslestirilmis_t_testi,
    grup_bazli_ozet_hesapla,
    oturumlari_yukle,
    test_ozeti_hesapla,
)
from algorithm.oneri import OneriModeli  # noqa: E402
from algorithm.veri_yonetimi import meslek_dogrula, riasec_kodu_hesapla  # noqa: E402
from kayit import oturum_kaydet  # noqa: E402
from sorular import BECERI_SORULARI, ilgi_puani, ilgi_sirasi  # noqa: E402


class TestMeslekOneriSistemi(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.model = OneriModeli(str(KOK / 'models' / 'meslek_oneri_modeli.joblib'))

    def test_model_108_turkce_meslek_icerir(self):
        self.assertGreaterEqual(len(self.model.meslekler), 108)
        dagilim = self.model.meslekler['riasec_kodu'].str[0].value_counts().to_dict()
        for tip in 'RIASEC':
            self.assertGreaterEqual(dagilim.get(tip, 0), 18)

    def test_oneri_ve_aciklama_yapisi(self):
        ilgi = {'R': 4.0, 'I': 6.7, 'A': 2.0, 'S': 2.5, 'E': 3.0, 'C': 5.2}
        beceri = {a: 4 for a, _ in BECERI_SORULARI}
        oneriler = self.model.oneri_yap(ilgi, beceri, k=5, ce_duzeltme=True)
        self.assertEqual(len(oneriler), 5)
        self.assertEqual([o['sira'] for o in oneriler], [1, 2, 3, 4, 5])
        self.assertGreaterEqual(oneriler[0]['uyum'], oneriler[-1]['uyum'])
        for o in oneriler:
            self.assertIn('eslesen_ilgiler', o['aciklama'])
            self.assertIn('eslesen_beceriler', o['aciklama'])
            self.assertIn('gelistirilecek_beceriler', o['aciklama'])
            self.assertIn('ozet_metin', o['aciklama'])
            self.assertTrue(len(o['aciklama']['ozet_metin']) > 10)

    def test_ce_ayrimi_duzen_odakli_profilde_c_skorunu_artirir(self):
        ilgi = {'R': 2.0, 'I': 4.0, 'A': 2.0, 'S': 3.5, 'E': 5.8, 'C': 6.4}
        beceri = {
            'analitik': 4, 'matematik': 4, 'bilim': 1, 'teknoloji': 2, 'iletisim': 3,
            'sosyal': 2, 'ogretme': 2, 'yonetim': 2, 'teknik': 1, 'duzen': 5,
        }
        duzeltme = self.model._ce_ayrim_duzeltmesi(ilgi, beceri)
        baskin_c = self.model.meslekler['riasec_kodu'].str[0] == 'C'
        baskin_e = self.model.meslekler['riasec_kodu'].str[0] == 'E'
        self.assertGreater(duzeltme[baskin_c].mean(), 0.0)
        self.assertLess(duzeltme[baskin_e].mean(), 0.0)

    def test_anket_soru_sirasi_ve_puanlama(self):
        sira = ilgi_sirasi()
        self.assertEqual(len(sira), 30)
        for i in range(len(sira) - 1):
            self.assertNotEqual(sira[i][0], sira[i + 1][0])
        self.assertAlmostEqual(ilgi_puani([1, 1, 1, 1, 1]), 1.0)
        self.assertAlmostEqual(ilgi_puani([5, 5, 5, 5, 5]), 7.0)

    def test_geri_bildirim_kayit_ve_degerlendirme(self):
        ilgi = {'R': 6.5, 'I': 5.5, 'A': 2.0, 'S': 2.0, 'E': 3.0, 'C': 4.5}
        beceri = {a: 4 for a, _ in BECERI_SORULARI}
        oneriler = self.model.oneri_yap(ilgi, beceri, k=5)
        with tempfile.TemporaryDirectory() as tmp:
            yol = Path(tmp) / 'test_kayit.jsonl'
            oturum_kaydet(
                ilgi=ilgi,
                beceri=beceri,
                oneriler=oneriler,
                uygunluk={1: True, 2: True, 3: False, 4: True, 5: False},
                memnuniyet={'m1': 5, 'm2': 4, 'm3': 5, 'm4': 5, 'm5': 5},
                anket_suresi_sn=390.0,
                yanit_suresi_sn=0.015,
                yorum='Test oturumu',
                dosya_yolu=yol,
                katilimci_kodu='K01',
                uzak_kayit=False,
            )
            oturumlar = oturumlari_yukle(yol)
            self.assertEqual(len(oturumlar), 1)
            ozet = test_ozeti_hesapla(oturumlar)
            self.assertEqual(ozet['kabul_orani'], 1.0)
            self.assertAlmostEqual(ozet['precision_at_5'], 0.6)
            self.assertAlmostEqual(ozet['memnuniyet_ortalamasi'], 4.8)
            gruplar = grup_bazli_ozet_hesapla(oturumlar)
            self.assertIn('Mühendislik (K01–K04)', gruplar)

    def test_yonetici_veri_dogrulama(self):
        kod = riasec_kodu_hesapla({'R': 2.0, 'I': 6.8, 'A': 4.5, 'S': 1.5, 'E': 3.0, 'C': 5.2})
        self.assertEqual(kod, 'ICA')
        hatalar = meslek_dogrula({
            'O*NET-SOC Code': 'TR-0001.00',
            'meslek_adi_tr': 'Yapay Zekâ Mühendisi',
            'riasec_kodu': 'ICR',
            'ilgi_I': 6.5,
            'beceri_teknoloji': 4.8,
        })
        self.assertEqual(hatalar, [])
        ttest = eslestirilmis_t_testi([0.8, 0.8, 0.6, 0.8, 0.6], [0.6, 0.6, 0.6, 0.6, 0.4])
        self.assertGreater(ttest['t_istatistigi'], 0)


if __name__ == '__main__':
    unittest.main()
