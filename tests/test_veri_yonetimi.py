"""Yönetici veri yapısı, model eşitleme ve yedekleme birim testleri (Hafta 6).

Sorumlu: Abdulkadir YILDIZ (İP2 — FG-7 veri yönetimi)
"""
from pathlib import Path
import shutil
import sys
import tempfile
import unittest

KOK = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(KOK / 'src'))

from algorithm.oneri import OneriModeli  # noqa: E402
from algorithm.veri_yonetimi import (  # noqa: E402
    BECERI_SUTUNLARI,
    ILGI_SUTUNLARI,
    esitlik_kontrol,
    meslek_ekle,
    meslek_guncelle,
    model_paketini_esitle,
    yedek_al,
    yedekten_geri_yukle,
)


def ornek_yeni_meslek():
    return {
        'O*NET-SOC Code': 'TR-0001.00',
        'meslek_adi_tr': 'Yapay Zekâ Mühendisi',
        'Title': 'AI Engineer',
        'Description': 'Yapay zekâ ve derin öğrenme modelleri geliştirir.',
        'ilgi_R': 4.2, 'ilgi_I': 6.9, 'ilgi_A': 2.5, 'ilgi_S': 2.0, 'ilgi_E': 3.1, 'ilgi_C': 5.4,
        'beceri_analitik': 4.8, 'beceri_matematik': 4.9, 'beceri_bilim': 4.2, 'beceri_teknoloji': 5.0,
        'beceri_iletisim': 3.5, 'beceri_sosyal': 2.8, 'beceri_ogretme': 2.6, 'beceri_yonetim': 3.0,
        'beceri_teknik': 3.2, 'beceri_duzen': 4.1,
    }


class TestVeriYonetimi(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.klasor = Path(self.tmp.name)
        self.tr_csv = self.klasor / 'meslekler_tr.csv'
        self.tam_csv = self.klasor / 'meslekler.csv'
        self.model_yolu = self.klasor / 'meslek_oneri_modeli.joblib'
        self.yedek_klasoru = self.klasor / 'yedekler'

        shutil.copy2(KOK / 'data' / 'meslekler_tr.csv', self.tr_csv)
        shutil.copy2(KOK / 'data' / 'meslekler.csv', self.tam_csv)
        shutil.copy2(KOK / 'models' / 'meslek_oneri_modeli.joblib', self.model_yolu)

    def tearDown(self):
        self.tmp.cleanup()

    def test_1_uc_kaynagin_baslangic_esitligi(self):
        durum = esitlik_kontrol(self.tr_csv, self.tam_csv, self.model_yolu)
        self.assertTrue(durum['esit_mi'])
        self.assertEqual(durum['tr_sayisi'], 108)

    def test_2_meslek_ekle_iki_csvye_yazar_ve_riasec_hesaplar(self):
        kayit = ornek_yeni_meslek()
        df_tr = meslek_ekle(kayit, csv_yolu=self.tr_csv, tam_csv_yolu=self.tam_csv)
        self.assertEqual(len(df_tr), 109)
        eklenen = df_tr[df_tr['O*NET-SOC Code'] == 'TR-0001.00'].iloc[0]
        self.assertEqual(eklenen['riasec_kodu'], 'ICR')

    def test_3_eksik_profil_puani_reddedilir(self):
        eksik = {'O*NET-SOC Code': 'TR-0002.00', 'meslek_adi_tr': 'Test Meslek'}
        with self.assertRaises(ValueError):
            meslek_ekle(eksik, csv_yolu=self.tr_csv, tam_csv_yolu=self.tam_csv)

    def test_4_tekrar_eden_kod_veya_ad_reddedilir(self):
        kayit = ornek_yeni_meslek()
        meslek_ekle(kayit, csv_yolu=self.tr_csv, tam_csv_yolu=self.tam_csv)
        with self.assertRaises(ValueError):
            meslek_ekle(kayit, csv_yolu=self.tr_csv, tam_csv_yolu=self.tam_csv)

    def test_5_esitleme_sonrasi_yeni_meslek_onerilir(self):
        meslek_ekle(ornek_yeni_meslek(), csv_yolu=self.tr_csv, tam_csv_yolu=self.tam_csv)
        model_paketini_esitle(self.tam_csv, self.model_yolu)
        durum = esitlik_kontrol(self.tr_csv, self.tam_csv, self.model_yolu)
        self.assertTrue(durum['esit_mi'])
        self.assertEqual(durum['model_sayisi'], 109)

        model = OneriModeli(str(self.model_yolu))
        ilgi = {'R': 4.2, 'I': 7.0, 'A': 2.0, 'S': 1.8, 'E': 2.5, 'C': 5.5}
        beceri = {
            'analitik': 5, 'matematik': 5, 'bilim': 4, 'teknoloji': 5, 'iletisim': 3,
            'sosyal': 2, 'ogretme': 2, 'yonetim': 3, 'teknik': 3, 'duzen': 4,
        }
        oneriler = model.oneri_yap(ilgi, beceri, k=5)
        oneri_adlari = [o['meslek'] for o in oneriler]
        self.assertIn('Yapay Zekâ Mühendisi', oneri_adlari)

    def test_6_meslek_guncelle_riasec_kodunu_yeniden_hesaplar(self):
        meslek_ekle(ornek_yeni_meslek(), csv_yolu=self.tr_csv, tam_csv_yolu=self.tam_csv)
        df_tr = meslek_guncelle(
            'TR-0001.00',
            {'ilgi_A': 6.8, 'ilgi_R': 2.0, 'ilgi_C': 5.0},
            csv_yolu=self.tr_csv,
            tam_csv_yolu=self.tam_csv,
        )
        guncel = df_tr[df_tr['O*NET-SOC Code'] == 'TR-0001.00'].iloc[0]
        self.assertEqual(guncel['riasec_kodu'], 'IAC')

    def test_7_yedekleme_ve_geri_yukleme(self):
        yedek_yolu = yedek_al(self.tr_csv, self.tam_csv, self.model_yolu, self.yedek_klasoru)
        meslek_ekle(ornek_yeni_meslek(), csv_yolu=self.tr_csv, tam_csv_yolu=self.tam_csv)
        self.assertEqual(esitlik_kontrol(self.tr_csv, self.tam_csv, self.model_yolu)['tr_sayisi'], 109)

        yedekten_geri_yukle(yedek_yolu, self.tr_csv, self.tam_csv, self.model_yolu, self.yedek_klasoru)
        durum = esitlik_kontrol(self.tr_csv, self.tam_csv, self.model_yolu)
        self.assertTrue(durum['esit_mi'])
        self.assertEqual(durum['tr_sayisi'], 108)


if __name__ == '__main__':
    unittest.main()
