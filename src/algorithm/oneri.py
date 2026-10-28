"""Meslek önerisi ve öneri açıklaması.

Model paketi, notebooks/model_egitimi.ipynb ile üretilen models/meslek_oneri_modeli.joblib
dosyasıdır. Skor hesabı notebook'taki hibrit yöntemin aynısıdır:
    skor = (1 - gamma) * kosinüs + gamma * (LR olasılığı / en yüksek olasılık)
    kosinüs = w_ilgi * ilgi_benzerliği + (1 - w_ilgi) * beceri_benzerliği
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
        self.IM = self.meslekler[self.ilgi_sut].values
        self.BM = self.meslekler[self.beceri_sut].values

    def _vektor(self, ilgi, beceri):
        """ilgi: {'R': 1-7, ...}, beceri: {'analitik': 1-5, ...} -> modelin sütun sırasında vektör."""
        xi = [ilgi[s.split('_', 1)[1]] for s in self.ilgi_sut]
        xb = [beceri[s.split('_', 1)[1]] for s in self.beceri_sut]
        return np.array([xi + xb], dtype=float)

    def oneri_yap(self, ilgi, beceri, k=5):
        x = self._vektor(ilgi, beceri)
        ilgi_b = (merkezli_cos(x[:, :len(self.ilgi_sut)], self.IM) + 1) / 2
        beceri_b = (merkezli_cos(x[:, len(self.ilgi_sut):], self.BM) + 1) / 2
        kosinus = self.w * ilgi_b + (1 - self.w) * beceri_b
        p = self.model.predict_proba(x)
        skor = ((1 - self.gamma) * kosinus + self.gamma * p / p.max(1, keepdims=True))[0]

        oneriler = []
        for sira, i in enumerate(np.argsort(-skor)[:k], 1):
            m = self.meslekler.iloc[i]
            oneriler.append({
                'sira': sira,
                'meslek': m['meslek_adi_tr'],
                'riasec_kodu': m['riasec_kodu'],
                'uyum': round(float(skor[i]) * 100),
                'ilgi_uyumu': round(float(ilgi_b[0, i]) * 100),
                'beceri_uyumu': round(float(beceri_b[0, i]) * 100),
                'aciklama': self.aciklama_uret(i, ilgi, beceri),
            })
        return oneriler

    def aciklama_uret(self, i, ilgi, beceri):
        """i. meslek için eşleşen ilgiler, eşleşen beceriler ve geliştirilmesi gereken beceriler."""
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

        return {
            'eslesen_ilgiler': eslesen_ilgi,
            'eslesen_beceriler': [ad for _, ad in sorted(eslesen, reverse=True)[:EN_FAZLA]],
            'gelistirilecek_beceriler': [ad for _, ad in sorted(eksik, reverse=True)[:EN_FAZLA]],
        }
