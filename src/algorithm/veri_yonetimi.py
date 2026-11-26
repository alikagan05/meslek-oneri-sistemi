"""Yönetici ekranı (FG-7) için meslek veri yapısı, doğrulama, eşitleme ve yedekleme işlemleri.

Sorumlu: Abdulkadir YILDIZ (Hafta 5–6 — FG-7 veri yapısı, model eşitleme ve yedekleme)
"""
from datetime import datetime
from pathlib import Path
import re
import shutil
import joblib
import pandas as pd

KOK = Path(__file__).resolve().parents[2]
VARSAYILAN_TR_CSV = KOK / 'data' / 'meslekler_tr.csv'
VARSAYILAN_TAM_CSV = KOK / 'data' / 'meslekler.csv'
VARSAYILAN_MODEL_YOLU = KOK / 'models' / 'meslek_oneri_modeli.joblib'
VARSAYILAN_YEDEK_KLASORU = KOK / 'data' / 'yedekler'
MAKS_YEDEK_SAYISI = 10

ILGI_SUTUNLARI = ['ilgi_R', 'ilgi_I', 'ilgi_A', 'ilgi_S', 'ilgi_E', 'ilgi_C']
BECERI_SUTUNLARI = [
    'beceri_analitik', 'beceri_matematik', 'beceri_bilim', 'beceri_teknoloji',
    'beceri_iletisim', 'beceri_sosyal', 'beceri_ogretme', 'beceri_yonetim',
    'beceri_teknik', 'beceri_duzen',
]
PROFIL_SUTUNLARI = ILGI_SUTUNLARI + BECERI_SUTUNLARI

KOD_DESENI = re.compile(r'^(?:\d{2}-\d{4}\.\d{2}|TR-\d{4}\.\d{2})$')


def riasec_kodu_hesapla(ilgi_puanlari: dict) -> str:
    """6 RIASEC ilgi puanından (R, I, A, S, E, C) en yüksek 3 tipi sıralı Holland kodu olarak döndürür."""
    sirali = sorted(
        'RIASEC',
        key=lambda t: float(ilgi_puanlari.get(t, ilgi_puanlari.get(f'ilgi_{t}', 1.0))),
        reverse=True,
    )
    return ''.join(sirali[:3])


def meslek_dogrula(kayit: dict, profil_zorunlu: bool = False) -> list:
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

    if profil_zorunlu:
        eksik = [s for s in PROFIL_SUTUNLARI if s not in kayit or kayit[s] is None]
        if eksik:
            hatalar.append(f"Eksik profil puanları: {', '.join(eksik)}.")

    for s in ILGI_SUTUNLARI:
        if s in kayit and kayit[s] is not None:
            try:
                deger = float(kayit[s])
                if not (1.0 <= deger <= 7.0):
                    hatalar.append(f'{s} değeri 1,0 ile 7,0 arasında olmalıdır (girilen: {deger}).')
            except (TypeError, ValueError):
                hatalar.append(f'{s} sayısal bir değer olmalıdır.')

    for s in BECERI_SUTUNLARI:
        if s in kayit and kayit[s] is not None:
            try:
                deger = float(kayit[s])
                if not (1.0 <= deger <= 5.0):
                    hatalar.append(f'{s} değeri 1,0 ile 5,0 arasında olmalıdır (girilen: {deger}).')
            except (TypeError, ValueError):
                hatalar.append(f'{s} sayısal bir değer olmalıdır.')

    return hatalar


def meslek_listele(csv_yolu=VARSAYILAN_TR_CSV) -> pd.DataFrame:
    """Türkçe meslek listesini DataFrame olarak döndürür."""
    return pd.read_csv(csv_yolu)


def yedek_al(
    tr_csv_yolu=VARSAYILAN_TR_CSV,
    tam_csv_yolu=VARSAYILAN_TAM_CSV,
    model_yolu=VARSAYILAN_MODEL_YOLU,
    yedek_klasoru=VARSAYILAN_YEDEK_KLASORU,
) -> Path:
    """Veri ve model dosyalarını zaman damgalı alt klasöre yedekler; son 10 yedeği tutar."""
    yedek_kok = Path(yedek_klasoru)
    yedek_kok.mkdir(parents=True, exist_ok=True)
    damga = datetime.now().strftime('%Y%m%d_%H%M%S_%f')
    hedef = yedek_kok / damga
    hedef.mkdir(parents=True, exist_ok=True)

    for kaynak in [tr_csv_yolu, tam_csv_yolu, model_yolu]:
        if kaynak is not None and Path(kaynak).exists():
            shutil.copy2(kaynak, hedef / Path(kaynak).name)

    mevcut_yedekler = sorted([d for d in yedek_kok.iterdir() if d.is_dir()])
    while len(mevcut_yedekler) > MAKS_YEDEK_SAYISI:
        eski = mevcut_yedekler.pop(0)
        shutil.rmtree(eski, ignore_errors=True)

    return hedef


def yedekten_geri_yukle(
    yedek_yolu,
    tr_csv_yolu=VARSAYILAN_TR_CSV,
    tam_csv_yolu=VARSAYILAN_TAM_CSV,
    model_yolu=VARSAYILAN_MODEL_YOLU,
    yedek_klasoru=VARSAYILAN_YEDEK_KLASORU,
) -> Path:
    """Verilen yedek klasöründen dosyaları geri yükler; öncesinde mevcut durumun yedeğini alır."""
    kaynak_klasor = Path(yedek_yolu)
    if not kaynak_klasor.is_dir():
        raise FileNotFoundError(f'Yedek klasörü bulunamadı: {kaynak_klasor}')

    onceki_yedek = yedek_al(
        tr_csv_yolu=tr_csv_yolu,
        tam_csv_yolu=tam_csv_yolu,
        model_yolu=model_yolu,
        yedek_klasoru=yedek_klasoru,
    )

    for hedef in [tr_csv_yolu, tam_csv_yolu, model_yolu]:
        if hedef is not None:
            yedek_dosya = kaynak_klasor / Path(hedef).name
            if yedek_dosya.exists():
                shutil.copy2(yedek_dosya, hedef)

    return onceki_yedek


def meslek_ekle(
    kayit: dict,
    csv_yolu=VARSAYILAN_TR_CSV,
    tam_csv_yolu=VARSAYILAN_TAM_CSV,
) -> pd.DataFrame:
    """Yeni bir meslek kaydını (16 profil puanıyla) doğrular ve her iki CSV dosyasına ekler."""
    kayit = dict(kayit)
    hatalar = meslek_dogrula(kayit, profil_zorunlu=True)
    if hatalar:
        raise ValueError('; '.join(hatalar))

    kayit['riasec_kodu'] = riasec_kodu_hesapla(kayit)

    df_tr = pd.read_csv(csv_yolu)
    kod = kayit['O*NET-SOC Code'].strip()
    ad_tr = kayit['meslek_adi_tr'].strip()
    if kod in set(df_tr['O*NET-SOC Code']):
        raise ValueError(f'{kod} kodlu meslek zaten kayıtlıdır.')
    if ad_tr.lower() in {str(x).strip().lower() for x in df_tr['meslek_adi_tr']}:
        raise ValueError(f'{ad_tr} adlı meslek zaten kayıtlıdır.')

    baslik = str(kayit.get('Title', ad_tr)).strip()
    aciklama = str(kayit.get('Description', ad_tr)).strip()

    yeni_tr = {
        'O*NET-SOC Code': kod,
        'meslek_adi_tr': ad_tr,
        'Title': baslik,
        'riasec_kodu': kayit['riasec_kodu'],
    }
    df_tr = pd.concat([df_tr, pd.DataFrame([yeni_tr])], ignore_index=True)
    df_tr.to_csv(csv_yolu, index=False)

    if tam_csv_yolu is not None and Path(tam_csv_yolu).exists():
        df_tam = pd.read_csv(tam_csv_yolu)
        yeni_tam = {
            'O*NET-SOC Code': kod,
            'Title': baslik,
            'Description': aciklama,
            **{s: float(kayit[s]) for s in PROFIL_SUTUNLARI},
            'riasec_kodu': kayit['riasec_kodu'],
            'meslek_adi_tr': ad_tr,
        }
        df_tam = pd.concat([df_tam, pd.DataFrame([yeni_tam])], ignore_index=True)
        df_tam.to_csv(tam_csv_yolu, index=False)

    return df_tr


def meslek_guncelle(
    kod: str,
    guncel_alanlar: dict,
    csv_yolu=VARSAYILAN_TR_CSV,
    tam_csv_yolu=VARSAYILAN_TAM_CSV,
) -> pd.DataFrame:
    """Var olan bir mesleğin adını, açıklamasını veya profil puanlarını her iki CSV'de günceller."""
    df_tr = pd.read_csv(csv_yolu)
    indeks_tr = df_tr.index[df_tr['O*NET-SOC Code'] == kod].tolist()
    if not indeks_tr:
        raise KeyError(f'{kod} kodlu meslek bulunamadı.')

    i_tr = indeks_tr[0]
    df_tam = pd.read_csv(tam_csv_yolu) if (tam_csv_yolu is not None and Path(tam_csv_yolu).exists()) else None
    i_tam = None
    if df_tam is not None:
        indeks_tam = df_tam.index[df_tam['O*NET-SOC Code'] == kod].tolist()
        if indeks_tam:
            i_tam = indeks_tam[0]

    birlesik = df_tr.loc[i_tr].to_dict()
    if i_tam is not None:
        birlesik.update(df_tam.loc[i_tam].to_dict())
    birlesik.update(guncel_alanlar)

    if any(s in guncel_alanlar for s in ILGI_SUTUNLARI) and all(s in birlesik for s in ILGI_SUTUNLARI):
        birlesik['riasec_kodu'] = riasec_kodu_hesapla(birlesik)
        guncel_alanlar = dict(guncel_alanlar, riasec_kodu=birlesik['riasec_kodu'])

    hatalar = meslek_dogrula(birlesik, profil_zorunlu=False)
    if hatalar:
        raise ValueError('; '.join(hatalar))

    for alan in ['meslek_adi_tr', 'Title', 'riasec_kodu']:
        if alan in guncel_alanlar:
            df_tr.at[i_tr, alan] = str(guncel_alanlar[alan]).strip()
    df_tr.to_csv(csv_yolu, index=False)

    if df_tam is not None and i_tam is not None:
        for alan in ['meslek_adi_tr', 'Title', 'Description', 'riasec_kodu']:
            if alan in guncel_alanlar:
                df_tam.at[i_tam, alan] = str(guncel_alanlar[alan]).strip()
        for s in PROFIL_SUTUNLARI:
            if s in guncel_alanlar and guncel_alanlar[s] is not None:
                df_tam.at[i_tam, s] = float(guncel_alanlar[s])
        df_tam.to_csv(tam_csv_yolu, index=False)

    return df_tr


def model_paketini_esitle(
    tam_csv_yolu=VARSAYILAN_TAM_CSV,
    model_yolu=VARSAYILAN_MODEL_YOLU,
) -> dict:
    """Model paketindeki meslek tablosunu meslekler.csv ile eşitler; egitim_kodlari listesini korur."""
    paket = joblib.load(model_yolu)
    if 'egitim_kodlari' not in paket:
        paket['egitim_kodlari'] = list(paket['meslekler']['O*NET-SOC Code'])

    df_tam = pd.read_csv(tam_csv_yolu)
    sutunlar = ['O*NET-SOC Code', 'Title', 'meslek_adi_tr', 'riasec_kodu'] + ILGI_SUTUNLARI + BECERI_SUTUNLARI
    paket['meslekler'] = df_tam[sutunlar].reset_index(drop=True)
    joblib.dump(paket, model_yolu)
    return paket


def esitlik_kontrol(
    tr_csv_yolu=VARSAYILAN_TR_CSV,
    tam_csv_yolu=VARSAYILAN_TAM_CSV,
    model_yolu=VARSAYILAN_MODEL_YOLU,
) -> dict:
    """meslekler_tr.csv, meslekler.csv ve model paketinin birbiriyle tutarlı olup olmadığını denetler."""
    df_tr = pd.read_csv(tr_csv_yolu)
    df_tam = pd.read_csv(tam_csv_yolu)
    paket = joblib.load(model_yolu)
    df_model = paket['meslekler']

    kod_tr = set(df_tr['O*NET-SOC Code'])
    kod_tam = set(df_tam['O*NET-SOC Code'])
    kod_model = set(df_model['O*NET-SOC Code'])

    ad_eslesme = (
        df_tr.set_index('O*NET-SOC Code')['meslek_adi_tr'].to_dict()
        == df_tam.set_index('O*NET-SOC Code')['meslek_adi_tr'].to_dict()
        == df_model.set_index('O*NET-SOC Code')['meslek_adi_tr'].to_dict()
    )
    esit = (kod_tr == kod_tam == kod_model) and ad_eslesme
    return {
        'esit_mi': esit,
        'tr_sayisi': len(df_tr),
        'tam_sayisi': len(df_tam),
        'model_sayisi': len(df_model),
    }
