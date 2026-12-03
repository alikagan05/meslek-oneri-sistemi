"""Pilot ve kullanıcı testi verilerini değerlendirme modülü (İP6).

Sorumlu: Ali Kağan AKDEMİR (Hafta 5–8 — Pilot analizi, 24 kişilik kullanıcı testi ve t-testi değerlendirmesi)
"""
import json
from pathlib import Path
import numpy as np

KOK = Path(__file__).resolve().parents[2]
VARSAYILAN_KAYIT_YOLU = KOK / 'data' / 'geri_bildirimler.jsonl'

FAKULTE_GRUPLARI = {
    'Mühendislik (K01–K04)': {'K01', 'K02', 'K03', 'K04'},
    'Fen Fakültesi (K05–K07)': {'K05', 'K06', 'K07'},
    'İİBF (K08–K10)': {'K08', 'K09', 'K10'},
    'Eğitim ve İnsani Bilimler (K11–K14)': {'K11', 'K12', 'K13', 'K14'},
    'Mimarlık, Sanat ve İletişim (K15–K17)': {'K15', 'K16', 'K17'},
    'Sağlık Bilimleri (K18–K20)': {'K18', 'K19', 'K20'},
    'İş Arayan Yeni Mezunlar (K21–K24)': {'K21', 'K22', 'K23', 'K24'},
}


def oturumlari_yukle(dosya_yolu=VARSAYILAN_KAYIT_YOLU) -> list:
    yol = Path(dosya_yolu)
    if not yol.exists():
        return []
    with open(yol, 'r', encoding='utf-8') as f:
        return [json.loads(s) for s in f if s.strip()]


def test_ozeti_hesapla(oturumlar: list) -> dict:
    """Kullanıcı testi planındaki 5 temel başarı ölçütünü ve soru bazlı memnuniyeti hesaplar."""
    if not oturumlar:
        return {
            'katilimci_sayisi': 0,
            'kabul_orani': 0.0,
            'precision_at_5': 0.0,
            'memnuniyet_ortalamasi': 0.0,
            'soru_bazli_memnuniyet': {},
            'ortalama_anket_suresi_sn': 0.0,
            'ortalama_anket_suresi_dk': 0.0,
            'max_anket_suresi_dk': 0.0,
            'ortalama_yanit_suresi_sn': 0.0,
            'max_yanit_suresi_sn': 0.0,
        }

    kabul_list = [float(o['kabul']) for o in oturumlar if o.get('kabul') is not None]
    p5_list = [float(o['precision_at_5']) for o in oturumlar if o.get('precision_at_5') is not None]
    mem_list = [float(o['memnuniyet_ortalamasi']) for o in oturumlar if o.get('memnuniyet_ortalamasi') is not None]
    anket_sn = [float(o.get('anket_suresi_sn', 0.0)) for o in oturumlar]
    yanit_sn = [float(o.get('yanit_suresi_sn', 0.0)) for o in oturumlar]

    soru_bazli = {}
    for s_no in ['m1', 'm2', 'm3', 'm4', 'm5']:
        degerler = [o['memnuniyet'][s_no] for o in oturumlar if s_no in o.get('memnuniyet', {})]
        if degerler:
            soru_bazli[s_no] = round(float(np.mean(degerler)), 2)

    return {
        'katilimci_sayisi': len(oturumlar),
        'kabul_orani': round(float(np.mean(kabul_list)), 4) if kabul_list else 0.0,
        'precision_at_5': round(float(np.mean(p5_list)), 4) if p5_list else 0.0,
        'memnuniyet_ortalamasi': round(float(np.mean(mem_list)), 2) if mem_list else 0.0,
        'soru_bazli_memnuniyet': soru_bazli,
        'ortalama_anket_suresi_sn': round(float(np.mean(anket_sn)), 1),
        'ortalama_anket_suresi_dk': round(float(np.mean(anket_sn)) / 60.0, 2),
        'max_anket_suresi_dk': round(float(np.max(anket_sn)) / 60.0, 2),
        'ortalama_yanit_suresi_sn': round(float(np.mean(yanit_sn)), 4),
        'max_yanit_suresi_sn': round(float(np.max(yanit_sn)), 4),
    }


def grup_bazli_ozet_hesapla(oturumlar: list) -> dict:
    """Katılımcı kodlarına (K01–K24) göre fakülte/bölüm grubu bazında Precision@5 ve memnuniyet özeti üretir."""
    sonuc = {}
    for grup_adi, kodlar in FAKULTE_GRUPLARI.items():
        alt = [o for o in oturumlar if o.get('katilimci_kodu') in kodlar]
        if alt:
            oz = test_ozeti_hesapla(alt)
            sonuc[grup_adi] = {
                'katilimci_sayisi': oz['katilimci_sayisi'],
                'kabul_orani': oz['kabul_orani'],
                'precision_at_5': oz['precision_at_5'],
                'memnuniyet_ortalamasi': oz['memnuniyet_ortalamasi'],
                'ortalama_anket_suresi_dk': oz['ortalama_anket_suresi_dk'],
            }
    return sonuc


def eslestirilmis_t_testi(skor_a: list, skor_b: list) -> dict:
    """İki farklı ağırlık ayarının kullanıcı bazlı skorlarını eşleştirilmiş t-testi ile karşılaştırır."""
    a = np.asarray(skor_a, dtype=float)
    b = np.asarray(skor_b, dtype=float)
    fark = a - b
    n = len(fark)
    if n < 2:
        return {'t_istatistigi': 0.0, 'ortalama_fark': 0.0, 'n': n}
    ort = float(np.mean(fark))
    std = float(np.std(fark, ddof=1))
    t_degeri = ort / (std / np.sqrt(n)) if std > 1e-12 else 0.0
    return {
        't_istatistigi': round(float(t_degeri), 4),
        'ortalama_fark': round(ort, 4),
        'n': n,
    }
