"""Meslek önerisi ve öneri açıklaması.

Model paketi, notebooks/model_egitimi.ipynb ile üretilen models/meslek_oneri_modeli.joblib
dosyasıdır. Skor hesabı notebook'taki hibrit yöntemin aynısıdır:
    skor = (1 - gamma) * kosinüs + gamma * (LR olasılığı / en yüksek olasılık)
    kosinüs = w_ilgi * ilgi_benzerliği + (1 - w_ilgi) * beceri_benzerliği

Hafta 6–8 geliştirmeleri:
- Yönetici ekranından (FG-7) eklenen yeni meslekler için egitim_kodlari eşlemesi
- Geleneksel–Girişimci (C–E) yakın profillerde düzen vs yönetim/sosyal beceri ayrımı iyileştirmesi
- Açıklama çıktısında yapılandırılmış listelere ek olarak doğal dil özet metni (ozet_metin)
"""
import joblib
import numpy as np

TIPLER = {'R': 'Gerçekçi', 'I': 'Araştırmacı', 'A': 'Sanatsal',
          'S': 'Sosyal', 'E': 'Girişimci', 'C': 'Geleneksel'}

BECERI_ADLARI = {
    'analitik': 'Analitik düşünme', 'matematik': 'Matematik', 'bilim': 'Fen bilimleri',
    'teknoloji': 'Teknoloji', 'iletisim': 'İletişim', 'sosyal': 'Sosyal / ikna',
    'ogretme': 'Öğretme / hizmet', 'yonetim': 'Yönetim', 'teknik': 'Teknik / el becerisi',
    'duzen': 'Düzen / detay',
}

ONEMLI_DUZEY = 3.0   # meslekte bu düzey ve üzerindeki beceriler "önemli" sayılır
ESLESME_PAYI = 0.5   # kullanıcı, meslek düzeyinin en fazla bu kadar altındaysa beceri eşleşmiş sayılır
EKSIK_FARK = 1.0     # meslek düzeyi kullanıcıdan en az bu kadar yüksekse beceri eksik sayılır
EN_FAZLA = 3         # açıklamada her listede gösterilecek en fazla beceri sayısı
CE_AGIRLIK = 0.03    # Geleneksel (C) ve Girişimci (E) yakın profillerde beceri farkı düzeltme katsayısı


def merkezli_cos(U, V):
    U = U - U.mean(1, keepdims=True); V = V - V.mean(1, keepdims=True)
    U = U / (np.linalg.norm(U, axis=1, keepdims=True) + 1e-9)
    V = V / (np.linalg.norm(V, axis=1, keepdims=True) + 1e-9)
    return U @ V.T


class OneriModeli:
    def __init__(self, yol):
        paket = joblib.load(yol)
        self.model = paket['model']
        self.w = paket['w_ilgi']
        self.gamma = paket['gamma']
        self.ilgi_sut = list(paket['ilgi_sutunlari'])     # ilgi_R ... ilgi_C
        self.beceri_sut = list(paket['beceri_sutunlari'])  # beceri_analitik ... beceri_duzen
        self.meslekler = paket['meslekler'].reset_index(drop=True)
        self.egitim_kodlari = list(paket.get('egitim_kodlari', self.meslekler['O*NET-SOC Code']))
        self.IM = self.meslekler[self.ilgi_sut].values
        self.BM = self.meslekler[self.beceri_sut].values

    def _vektor(self, ilgi, beceri):
        """ilgi: {'R': 1-7, ...}, beceri: {'analitik': 1-5, ...} -> modelin sütun sırasında vektör."""
        xi = [ilgi[s.split('_', 1)[1]] for s in self.ilgi_sut]
        xb = [beceri[s.split('_', 1)[1]] for s in self.beceri_sut]
        return np.array([xi + xb], dtype=float)

    def _lr_skoru_esle(self, p_ham, kosinus_vektoru):
        """Lojistik Regresyon olasılıklarını güncel meslek tablosuna eşler; yeni eklenen mesleklerde kosinüs kullanır."""
        n_meslek = len(self.meslekler)
        if p_ham.shape[1] == n_meslek and list(self.meslekler['O*NET-SOC Code']) == self.egitim_kodlari:
            return (p_ham / (p_ham.max(1, keepdims=True) + 1e-9))[0]

        p_norm = (p_ham / (p_ham.max(1, keepdims=True) + 1e-9))[0]
        kod_indeks = {kod: idx for idx, kod in enumerate(self.egitim_kodlari)}
        eslenmis = np.array(kosinus_vektoru, dtype=float)
        for i, kod in enumerate(self.meslekler['O*NET-SOC Code']):
            if kod in kod_indeks and kod_indeks[kod] < len(p_norm):
                eslenmis[i] = p_norm[kod_indeks[kod]]
        return eslenmis

    def _ce_ayrim_duzeltmesi(self, ilgi, beceri):
        """Geleneksel (C) ve Girişimci (E) ilgileri birlikte yüksek olduğunda düzen vs yönetim/sosyal ayrımını güçlendirir."""
        en_yuksek_uc = sorted(ilgi, key=ilgi.get, reverse=True)[:3]
        if not ('C' in en_yuksek_uc and 'E' in en_yuksek_uc):
            return np.zeros(len(self.meslekler), dtype=float)

        k_duzen = float(beceri.get('duzen', 3.0))
        k_girisim = (float(beceri.get('yonetim', 3.0)) + float(beceri.get('sosyal', 3.0))) / 2.0
        ilgi_fark = (float(ilgi.get('C', 4.0)) - float(ilgi.get('E', 4.0))) / 6.0
        beceri_fark = (k_duzen - k_girisim) / 4.0
        c_egilimi = 0.6 * ilgi_fark + 0.4 * beceri_fark

        baskin_tip = self.meslekler['riasec_kodu'].str[0].values
        duzeltme = np.zeros(len(self.meslekler), dtype=float)
        duzeltme[baskin_tip == 'C'] = CE_AGIRLIK * c_egilimi
        duzeltme[baskin_tip == 'E'] = -CE_AGIRLIK * c_egilimi
        return duzeltme

    def oneri_yap(self, ilgi, beceri, k=5, ce_duzeltme=False):
        x = self._vektor(ilgi, beceri)
        ilgi_b = (merkezli_cos(x[:, :len(self.ilgi_sut)], self.IM) + 1) / 2
        beceri_b = (merkezli_cos(x[:, len(self.ilgi_sut):], self.BM) + 1) / 2
        kosinus = (self.w * ilgi_b + (1 - self.w) * beceri_b)[0]
        p = self.model.predict_proba(x)
        lr_payi = self._lr_skoru_esle(p, kosinus)
        skor = (1 - self.gamma) * kosinus + self.gamma * lr_payi
        if ce_duzeltme:
            skor = np.clip(skor + self._ce_ayrim_duzeltmesi(ilgi, beceri), 0.0, 1.0)

        oneriler = []
        for sira, i in enumerate(np.argsort(-skor)[:k], 1):
            m = self.meslekler.iloc[i]
            oneriler.append({
                'sira': sira,
                'meslek': m['meslek_adi_tr'],
                'meslek_en': m.get('Title', m['meslek_adi_tr']),
                'riasec_kodu': m['riasec_kodu'],
                'uyum': round(float(skor[i]) * 100),
                'ilgi_uyumu': round(float(ilgi_b[0, i]) * 100),
                'beceri_uyumu': round(float(beceri_b[0, i]) * 100),
                'aciklama': self.aciklama_uret(i, ilgi, beceri),
            })
        return oneriler

    def aciklama_uret(self, i, ilgi, beceri):
        """i. meslek için eşleşen ilgiler, eşleşen beceriler, geliştirilmesi gereken beceriler ve özet metin."""
        m = self.meslekler.iloc[i]
        en_yuksek_uc = sorted(ilgi, key=ilgi.get, reverse=True)[:3]
        eslesen_ilgi = [TIPLER[t] for t in m['riasec_kodu'] if t in en_yuksek_uc]

        eslesen, eksik = [], []
        for s in self.beceri_sut:
            ad = s.split('_', 1)[1]
            meslek_duzey, kullanici = float(m[s]), float(beceri[ad])
            if meslek_duzey >= ONEMLI_DUZEY and kullanici >= meslek_duzey - ESLESME_PAYI:
                eslesen.append((meslek_duzey, BECERI_ADLARI[ad]))
            if meslek_duzey - kullanici >= EKSIK_FARK:
                eksik.append((meslek_duzey - kullanici, BECERI_ADLARI[ad]))

        eslesen_bec = [ad for _, ad in sorted(eslesen, reverse=True)[:EN_FAZLA]]
        eksik_bec = [ad for _, ad in sorted(eksik, reverse=True)[:EN_FAZLA]]

        parcalar = []
        if eslesen_ilgi:
            parcalar.append(f"{', '.join(eslesen_ilgi)} ilgi profilinizle örtüşmektedir")
        if eslesen_bec:
            parcalar.append(f"{', '.join(eslesen_bec)} becerileriniz bu meslek için güçlüdür")
        if eksik_bec:
            parcalar.append(f"{', '.join(eksik_bec)} alanında gelişim önerilir")
        ozet_metin = '; '.join(parcalar) + '.' if parcalar else 'Genel ilgi ve beceri dağılımınıza uyumludur.'

        return {
            'eslesen_ilgiler': eslesen_ilgi,
            'eslesen_beceriler': eslesen_bec,
            'gelistirilecek_beceriler': eksik_bec,
            'ozet_metin': ozet_metin,
        }
