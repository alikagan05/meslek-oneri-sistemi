"""Meslek Öneri Sistemi — Streamlit arayüzü.

Çalıştırma (depo kök klasöründen):
    streamlit run src/web/app.py
"""
import os
import sys
from pathlib import Path

import streamlit as st

KOK = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(KOK / 'src'))

from algorithm.oneri import OneriModeli, TIPLER  # noqa: E402
from sorular import (BECERI_OLCEK, BECERI_SORULARI, ILGI_OLCEK,  # noqa: E402
                     ilgi_puani, ilgi_sirasi)

MODEL_YOLU = os.environ.get('MODEL_YOLU', str(KOK / 'models' / 'meslek_oneri_modeli.joblib'))
SAYFA_BASINA = 10
ILGI = ilgi_sirasi()
ILGI_SAYFA = len(ILGI) // SAYFA_BASINA          # 3 sayfa ilgi sorusu
ADIM_BECERI = ILGI_SAYFA + 1
ADIM_SONUC = ILGI_SAYFA + 2

st.set_page_config(page_title='Meslek Öneri Sistemi', page_icon='🧭', layout='centered')


@st.cache_resource
def model_yukle():
    return OneriModeli(MODEL_YOLU)


durum = st.session_state
durum.setdefault('adim', 0)
durum.setdefault('cevap', {})


def git(adim):
    durum.adim = adim
    st.rerun()


def soru(anahtar, metin, olcek):
    secili = durum.cevap.get(anahtar)
    deger = st.radio(metin, list(olcek), index=None if secili is None else secili - 1,
                     format_func=lambda d: f'{d} · {olcek[d]}', horizontal=True, key=f'r_{anahtar}')
    if deger is not None:
        durum.cevap[anahtar] = deger


def ilerleme():
    toplam = len(ILGI) + len(BECERI_SORULARI)
    st.progress(len(durum.cevap) / toplam, text=f'{len(durum.cevap)} / {toplam} soru')


st.title('🧭 Meslek Öneri Sistemi')

# --- 0. Giriş ---------------------------------------------------------------
if durum.adim == 0:
    st.write('İlgi alanlarınızı ve becerilerinizi soran kısa bir anketle size en uygun 5 mesleği, '
             'uyum yüzdesi ve "neden bu meslek?" açıklamasıyla öneriyoruz.')
    st.markdown('- **30 ilgi sorusu:** Etkinliklerden ne kadar hoşlandığınız\n'
                '- **10 beceri sorusu:** Kendinizi ne kadar yeterli gördüğünüz\n'
                '- Tahmini süre: **7–10 dakika**')
    with st.expander('Kişisel verilerin korunması (KVKK) bilgilendirmesi'):
        st.write('Bu uygulamada adınız, e-posta adresiniz veya iletişim bilgileriniz sorulmaz. '
                 'Anket yanıtlarınız yalnızca bu proje kapsamında, anonim olarak değerlendirilir ve '
                 'üçüncü taraflarla paylaşılmaz.')
    onay = st.checkbox('Bilgilendirmeyi okudum, anonim olarak katılmayı kabul ediyorum.')
    if st.button('Ankete başla', type='primary', disabled=not onay):
        git(1)

# --- 1-3. İlgi anketi --------------------------------------------------------
elif 1 <= durum.adim <= ILGI_SAYFA:
    sayfa = durum.adim - 1
    st.subheader(f'İlgi alanları ({sayfa + 1}/{ILGI_SAYFA})')
    st.caption('Aşağıdaki etkinlikleri yapmaktan ne kadar hoşlanırsınız? '
               'Yapıp yapamayacağınızı değil, hoşlanıp hoşlanmayacağınızı düşünün.')
    ilerleme()
    sorular = list(enumerate(ILGI))[sayfa * SAYFA_BASINA:(sayfa + 1) * SAYFA_BASINA]
    for no, (_, metin) in sorular:
        soru(f'i{no}', f'{no + 1}. {metin}', ILGI_OLCEK)
    eksik = [no for no, _ in sorular if f'i{no}' not in durum.cevap]
    geri, ileri = st.columns(2)
    if geri.button('← Geri'):
        git(durum.adim - 1)
    if ileri.button('İleri →', type='primary'):
        if eksik:
            st.warning(f'Lütfen tüm soruları yanıtlayın (eksik: {", ".join(str(n + 1) for n in eksik)}).')
        else:
            git(durum.adim + 1)

# --- 4. Beceri anketi --------------------------------------------------------
elif durum.adim == ADIM_BECERI:
    st.subheader('Beceriler')
    st.caption('Aşağıdaki ifadelerde kendinizi ne kadar yeterli görüyorsunuz?')
    ilerleme()
    for no, (anahtar, metin) in enumerate(BECERI_SORULARI, 1):
        soru(f'b_{anahtar}', f'{no}. {metin}', BECERI_OLCEK)
    eksik = [no for no, (a, _) in enumerate(BECERI_SORULARI, 1) if f'b_{a}' not in durum.cevap]
    geri, ileri = st.columns(2)
    if geri.button('← Geri'):
        git(durum.adim - 1)
    if ileri.button('Sonuçları göster', type='primary'):
        if eksik:
            st.warning(f'Lütfen tüm soruları yanıtlayın (eksik: {", ".join(map(str, eksik))}).')
        else:
            git(ADIM_SONUC)

# --- 5. Sonuç ----------------------------------------------------------------
else:
    ilgi = {t: ilgi_puani([durum.cevap[f'i{no}'] for no, (tt, _) in enumerate(ILGI) if tt == t])
            for t in TIPLER}
    beceri = {a: durum.cevap[f'b_{a}'] for a, _ in BECERI_SORULARI}

    baskin = sorted(ilgi, key=ilgi.get, reverse=True)[:3]
    st.subheader('Sonuçlarınız')
    st.write('Baskın ilgi tipleriniz: ' + ', '.join(f'**{TIPLER[t]} ({t})**' for t in baskin))

    for o in model_yukle().oneri_yap(ilgi, beceri, k=5):
        a = o['aciklama']
        with st.container(border=True):
            st.markdown(f"### {o['sira']}. {o['meslek']}")
            st.progress(o['uyum'] / 100, text=f"Uyum: %{o['uyum']}  ·  Holland kodu: {o['riasec_kodu']}")
            st.caption(f"İlgi uyumu %{o['ilgi_uyumu']} · Beceri uyumu %{o['beceri_uyumu']}")
            if a['eslesen_ilgiler']:
                st.markdown('✅ **Eşleşen ilgiler:** ' + ', '.join(a['eslesen_ilgiler']))
            if a['eslesen_beceriler']:
                st.markdown('✅ **Eşleşen beceriler:** ' + ', '.join(a['eslesen_beceriler']))
            if a['gelistirilecek_beceriler']:
                st.markdown('📈 **Geliştirilmesi gereken beceriler:** ' + ', '.join(a['gelistirilecek_beceriler']))

    st.divider()
    if st.button('Anketi yeniden başlat'):
        durum.cevap = {}
        for k in [k for k in durum if k.startswith('r_')]:
            del durum[k]
        git(0)
