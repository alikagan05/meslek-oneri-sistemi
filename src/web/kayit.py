"""Geri bildirim ve anonim oturum kayıt modülü (FG-6, FG-8).

Sorumlu: Mehmet Akif DEMİRELLİ (Hafta 5 — Geri bildirim ekranı ve anonim kayıt yapısı)
"""
from datetime import datetime
import json
from pathlib import Path
import uuid

KOK = Path(__file__).resolve().parents[2]
VARSAYILAN_KAYIT_YOLU = KOK / 'data' / 'geri_bildirimler.jsonl'

MEMNUNIYET_SORULARI = [
    ('m1', 'Önerilen meslekler ilgi alanlarıma uygundu.'),
    ('m2', 'Açıklamalar, bir mesleğin neden önerildiğini anlamamı sağladı.'),
    ('m3', 'Anket soruları anlaşılırdı ve anketin uzunluğu makuldü.'),
    ('m4', 'Uygulamayı kullanmak kolaydı.'),
    ('m5', 'Bu sistemi meslek seçimi yapacak bir arkadaşıma önerirdim.'),
]

MEMNUNIYET_OLCEK = {
    1: 'Kesinlikle katılmıyorum',
    2: 'Katılmıyorum',
    3: 'Kararsızım',
    4: 'Katılıyorum',
    5: 'Kesinlikle katılıyorum',
}


def oturum_kaydet(
    ilgi: dict,
    beceri: dict,
    oneriler: list,
    uygunluk: dict,
    memnuniyet: dict,
    anket_suresi_sn: float,
    yanit_suresi_sn: float,
    yorum: str = '',
    dosya_yolu: Path = VARSAYILAN_KAYIT_YOLU,
    oturum_id: str = None,
    tarih: str = None,
) -> dict:
    """Kullanıcı oturumunu KVKK'ya uygun olarak kişisel veri içermeden JSONL dosyasına kaydeder."""
    dosya_yolu = Path(dosya_yolu)
    dosya_yolu.parent.mkdir(parents=True, exist_ok=True)

    k = len(oneriler) if oneriler else 5
    oneri_kayitlari = []
    uygun_sayisi = 0
    for o in oneriler:
        sira = o['sira']
        uygun_mu = bool(uygunluk.get(sira, False))
        if uygun_mu:
            uygun_sayisi += 1
        oneri_kayitlari.append({
            'sira': sira,
            'meslek': o['meslek'],
            'riasec_kodu': o['riasec_kodu'],
            'uyum': o['uyum'],
            'ilgi_uyumu': o.get('ilgi_uyumu'),
            'beceri_uyumu': o.get('beceri_uyumu'),
            'uygun_mu': uygun_mu,
        })

    p_at_5 = round(uygun_sayisi / k, 4) if k else 0.0
    kabul = 1 if uygun_sayisi >= 1 else 0
    m_degerler = [int(memnuniyet[anahtar]) for anahtar, _ in MEMNUNIYET_SORULARI if anahtar in memnuniyet]
    m_ort = round(sum(m_degerler) / len(m_degerler), 2) if m_degerler else 0.0
    baskin = sorted(ilgi, key=ilgi.get, reverse=True)[:3]

    kayit = {
        'oturum_id': oturum_id or uuid.uuid4().hex[:8],
        'tarih': tarih or datetime.now().isoformat(timespec='seconds'),
        'anket_suresi_sn': round(float(anket_suresi_sn), 1),
        'yanit_suresi_sn': round(float(yanit_suresi_sn), 4),
        'baskin_tipler': ''.join(baskin),
        'ilgi_profili': {t: round(float(v), 2) for t, v in ilgi.items()},
        'beceri_profili': {a: int(v) for a, v in beceri.items()},
        'oneriler': oneri_kayitlari,
        'uygun_sayisi': uygun_sayisi,
        'precision_at_5': p_at_5,
        'kabul': kabul,
        'memnuniyet': {a: int(memnuniyet[a]) for a, _ in MEMNUNIYET_SORULARI if a in memnuniyet},
        'memnuniyet_ortalamasi': m_ort,
        'yorum': (yorum or '').strip(),
    }

    with open(dosya_yolu, 'a', encoding='utf-8') as f:
        f.write(json.dumps(kayit, ensure_ascii=False) + '\n')

    return kayit


def kayitlari_oku(dosya_yolu: Path = VARSAYILAN_KAYIT_YOLU) -> list:
    """Kayıtlı tüm anonim oturumları liste olarak okur."""
    dosya_yolu = Path(dosya_yolu)
    if not dosya_yolu.exists():
        return []
    kayitlar = []
    with open(dosya_yolu, 'r', encoding='utf-8') as f:
        for satir in f:
            satir = satir.strip()
            if satir:
                kayitlar.append(json.loads(satir))
    return kayitlar
