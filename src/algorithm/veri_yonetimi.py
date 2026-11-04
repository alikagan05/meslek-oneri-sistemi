"""Yönetici ekranı (FG-7) için meslek veri yapısı, doğrulama ve güncelleme işlemleri.

Sorumlu: Abdulkadir YILDIZ (Hafta 5 — FG-7 veri yapısı tasarımı)
"""
import re
from pathlib import Path
import pandas as pd

KOK = Path(__file__).resolve().parents[2]
VARSAYILAN_TR_CSV = KOK / 'data' / 'meslekler_tr.csv'
VARSAYILAN_TAM_CSV = KOK / 'data' / 'meslekler.csv'

ILGI_SUTUNLARI = ['ilgi_R', 'ilgi_I', 'ilgi_A', 'ilgi_S', 'ilgi_E', 'ilgi_C']
BECERI_SUTUNLARI = [
    'beceri_analitik', 'beceri_matematik', 'beceri_bilim', 'beceri_teknoloji',
    'beceri_iletisim', 'beceri_sosyal', 'beceri_ogretme', 'beceri_yonetim',
    'beceri_teknik', 'beceri_duzen',
]

KOD_DESENI = re.compile(r'^(?:\d{2}-\d{4}\.\d{2}|TR-\d{4}\.\d{2})$')


def riasec_kodu_hesapla(ilgi_puanlari: dict) -> str:
    """6 RIASEC ilgi puanından (R, I, A, S, E, C) en yüksek 3 tipi sıralı Holland kodu olarak döndürür."""
    sirali = sorted('RIASEC', key=lambda t: float(ilgi_puanlari.get(t, ilgi_puanlari.get(f'ilgi_{t}', 1.0))), reverse=True)
    return ''.join(sirali[:3])


def meslek_dogrula(kayit: dict) -> list:
    """Meslek kaydını FG-7 kurallarına göre doğrular; hata mesajları listesini döndürür (boş liste = geçerli)."""
    hatalar = []
    kod = str(kayit.get('O*NET-SOC Code', '')).strip()
    if not KOD_DESENI.match(kod):
        hatalar.append("Meslek kodu 'XX-XXXX.XX' (O*NET) veya 'TR-XXXX.XX' biçiminde olmalıdır.")

    ad_tr = str(kayit.get('meslek_adi_tr', '')).strip()
    if len(ad_tr) < 2:
        hatalar.append('Türkçe meslek adı en az 2 karakter olmalıdır.')

    riasec = str(kayit.get('riasec_kodu', '')).strip().upper()
    if riasec and (len(riasec) != 3 or len(set(riasec)) != 3 or any(h not in 'RIASEC' for h in riasec)):
        hatalar.append('Holland (RIASEC) kodu birbirinden farklı 3 harften (R, I, A, S, E, C) oluşmalıdır.')

    for s in ILGI_SUTUNLARI:
        if s in kayit and kayit[s] is not None:
            deger = float(kayit[s])
            if not (1.0 <= deger <= 7.0):
                hatalar.append(f'{s} değeri 1,0 ile 7,0 arasında olmalıdır (girilen: {deger}).')

    for s in BECERI_SUTUNLARI:
        if s in kayit and kayit[s] is not None:
            deger = float(kayit[s])
            if not (1.0 <= deger <= 5.0):
                hatalar.append(f'{s} değeri 1,0 ile 5,0 arasında olmalıdır (girilen: {deger}).')

    return hatalar


def meslek_listele(csv_yolu=VARSAYILAN_TR_CSV) -> pd.DataFrame:
    """Türkçe meslek listesini DataFrame olarak döndürür."""
    return pd.read_csv(csv_yolu)


def meslek_ekle(kayit: dict, csv_yolu=VARSAYILAN_TR_CSV) -> pd.DataFrame:
    """Yeni bir meslek kaydını doğrular ve meslek listesine ekler."""
    kayit = dict(kayit)
    if not kayit.get('riasec_kodu') and all(s in kayit for s in ILGI_SUTUNLARI):
        kayit['riasec_kodu'] = riasec_kodu_hesapla(kayit)

    hatalar = meslek_dogrula(kayit)
    if hatalar:
        raise ValueError('; '.join(hatalar))

    df = pd.read_csv(csv_yolu)
    kod = kayit['O*NET-SOC Code'].strip()
    if kod in set(df['O*NET-SOC Code']):
        raise ValueError(f'{kod} kodlu meslek zaten kayıtlıdır.')

    yeni_satir = {
        'O*NET-SOC Code': kod,
        'meslek_adi_tr': kayit['meslek_adi_tr'].strip(),
        'Title': kayit.get('Title', kayit['meslek_adi_tr']).strip(),
        'riasec_kodu': kayit['riasec_kodu'].strip().upper(),
    }
    df = pd.concat([df, pd.DataFrame([yeni_satir])], ignore_index=True)
    df.to_csv(csv_yolu, index=False)
    return df


def meslek_guncelle(kod: str, guncel_alanlar: dict, csv_yolu=VARSAYILAN_TR_CSV) -> pd.DataFrame:
    """Var olan bir mesleğin Türkçe adını, başlığını veya RIASEC kodunu günceller."""
    df = pd.read_csv(csv_yolu)
    indeks = df.index[df['O*NET-SOC Code'] == kod].tolist()
    if not indeks:
        raise KeyError(f'{kod} kodlu meslek bulunamadı.')

    i = indeks[0]
    mevcut = df.loc[i].to_dict()
    mevcut.update(guncel_alanlar)
    hatalar = meslek_dogrula(mevcut)
    if hatalar:
        raise ValueError('; '.join(hatalar))

    for alan in ['meslek_adi_tr', 'Title', 'riasec_kodu']:
        if alan in guncel_alanlar:
            df.at[i, alan] = str(guncel_alanlar[alan]).strip()
    df.to_csv(csv_yolu, index=False)
    return df
