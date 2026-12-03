"""Meslek Öneri Sistemi — Streamlit arayüzü.

Çalıştırma (depo kök klasöründen):
    streamlit run src/web/app.py
"""
import os
import sys
import time
from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

KOK = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(KOK / 'src'))
sys.path.insert(0, str(KOK / 'src' / 'web'))

from algorithm.oneri import BECERI_ADLARI, OneriModeli, TIPLER  # noqa: E402
from algorithm.veri_yonetimi import (  # noqa: E402
    esitlik_kontrol,
    meslek_ekle,
    meslek_guncelle,
    meslek_listele,
    model_paketini_esitle,
    yedek_al,
)
from ilanlar import ilan_linkleri  # noqa: E402
from kayit import (  # noqa: E402
    MEMNUNIYET_OLCEK,
    MEMNUNIYET_SORULARI,
    VARSAYILAN_KAYIT_YOLU,
    oturum_kaydet,
)
from sorular import (BECERI_OLCEK, BECERI_SORULARI, ILGI_OLCEK,  # noqa: E402
                     ilgi_puani, ilgi_sirasi)

MODEL_YOLU = os.environ.get('MODEL_YOLU', str(KOK / 'models' / 'meslek_oneri_modeli.joblib'))
YONETICI_SIFRE = os.environ.get('YONETICI_SIFRE', 'admin123')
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
durum.setdefault('uygunluk', {})
durum.setdefault('memnuniyet', {})
durum.setdefault('kaydedildi', False)


def git(adim):
    """Sayfa değiştirir; yeni sayfa en üstten açılır ve eski boş soru işaretleri temizlenir."""
    durum.adim = adim
    durum.eksikler = set()
    durum.kaydir = 'ust'
    st.rerun()


def eksikleri_goster(eksik_anahtarlar):
    """Boş soruları işaretler ve sayfayı ilk boş soruya kaydırır."""
    durum.eksikler = set(eksik_anahtarlar)
    durum.kaydir = f'soru-{eksik_anahtarlar[0]}'
    st.rerun()


def capa(anahtar):
    """Sayfanın kaydırılabileceği görünmez işaret (boş soruya gitmek için)."""
    st.markdown(f'<div id="soru-{anahtar}"></div>', unsafe_allow_html=True)


def eksik_isareti(anahtar, dolu, metin='Bu soru boş, lütfen bir seçenek işaretleyin.'):
    if not dolu and anahtar in durum.get('eksikler', set()):
        st.markdown(f':red[⚠️ **{metin}**]')


def kaydirma_uygula():
    """İstenen kaydırmayı tarayıcıda yapar: 'ust' = sayfa başı, 'soru-..' = ilgili soru."""
    hedef = durum.pop('kaydir', None)
    if not hedef:
        return
    durum.kaydirma_no = durum.get('kaydirma_no', 0) + 1
    betik = f"""
        <script>
        // {durum.kaydirma_no}
        const d = window.parent.document;
        function kaydir() {{
            if ('{hedef}' === 'ust') {{
                ['[data-testid="stMain"]', 'section.main', '[data-testid="stAppViewContainer"]']
                    .forEach(s => {{ const e = d.querySelector(s); if (e) e.scrollTo(0, 0); }});
                window.parent.scrollTo(0, 0);
            }} else {{
                const e = d.getElementById('{hedef}');
                if (e) e.scrollIntoView({{block: 'center'}});
            }}
        }}
        setTimeout(kaydir, 150);
        setTimeout(kaydir, 600);
        </script>"""
    if hasattr(st, 'iframe'):          # yeni Streamlit sürümleri
        st.iframe(betik, height=1)
    else:                              # eski sürümler
        components.html(betik, height=0)


def soru(anahtar, metin, olcek):
    capa(anahtar)
    secili = durum.cevap.get(anahtar)
    deger = st.radio(metin, list(olcek), index=None if secili is None else secili - 1,
                     format_func=lambda d: f'{d} · {olcek[d]}', horizontal=True, key=f'r_{anahtar}')
    if deger is not None:
        durum.cevap[anahtar] = deger
    eksik_isareti(anahtar, deger is not None)


def eksik_mesaji(baslik, numaralar):
    """Butonun üstünde, hangi numaraların boş olduğunu söyleyen mesaj."""
    if numaralar:
        st.error(f"⚠️ {baslik}: **{', '.join(map(str, numaralar))}**. "
                 "Boş olanlar kırmızıyla işaretlendi; doldurduktan sonra tekrar deneyin.")


def ilerleme():
    toplam = len(ILGI) + len(BECERI_SORULARI)
    st.progress(len(durum.cevap) / toplam, text=f'{len(durum.cevap)} / {toplam} soru')


def yonetici_paneli_ciz():
    with st.sidebar.expander('🔐 Yönetici Paneli (FG-7)', expanded=False):
        sifre = st.text_input('Yönetici şifresi', type='password', key='yon_sifre')
        if not sifre:
            st.caption('Meslek yönetimi ve kayıt indirme için yönetici şifresini girin.')
            return
        if sifre != YONETICI_SIFRE:
            st.error('Yetkisiz erişim: Şifre hatalı.')
            return

        kontrol = esitlik_kontrol()
        st.success(f"Aktif meslek: {kontrol['model_sayisi']} · Eşitlik: {'✅' if kontrol['esit_mi'] else '⚠️'}")
        sekme = st.selectbox('İşlem seçin', ['Meslek Listesi', 'Yeni Meslek Ekle', 'Meslek Güncelle', 'Yedek ve Kayıtlar'])

        if sekme == 'Meslek Listesi':
            st.dataframe(meslek_listele(), use_container_width=True, hide_index=True)
        elif sekme == 'Yeni Meslek Ekle':
            y_kod = st.text_input('Meslek Kodu (örn. TR-0001.00)')
            y_ad = st.text_input('Türkçe Meslek Adı')
            y_ing = st.text_input('İngilizce Ad / Başlık (isteğe bağlı)')
            st.caption('İlgi Puanları (1,0 – 7,0)')
            y_ilgi = {f'ilgi_{t}': st.slider(f'{TIPLER[t]} ({t})', 1.0, 7.0, 4.0, 0.1, key=f'yi_{t}') for t in TIPLER}
            st.caption('Beceri Düzeyleri (1,0 – 5,0)')
            y_bec = {f'beceri_{k}': st.slider(v, 1.0, 5.0, 3.0, 0.1, key=f'yb_{k}') for k, v in BECERI_ADLARI.items()}
            if st.button('Mesleği Kaydet ve Eşitle'):
                try:
                    yedek_al()
                    meslek_ekle({'O*NET-SOC Code': y_kod, 'meslek_adi_tr': y_ad, 'Title': y_ing or y_ad, **y_ilgi, **y_bec})
                    model_paketini_esitle()
                    model_yukle.clear()
                    st.success(f'{y_ad} başarıyla eklendi ve modelle eşitlendi.')
                except Exception as exc:
                    st.error(str(exc))
        elif sekme == 'Meslek Güncelle':
            df_m = meslek_listele()
            secilen_kod = st.selectbox('Güncellenecek meslek', list(df_m['O*NET-SOC Code']))
            mevcut_ad = df_m.loc[df_m['O*NET-SOC Code'] == secilen_kod, 'meslek_adi_tr'].iloc[0]
            guncel_ad = st.text_input('Yeni Türkçe Ad', value=mevcut_ad)
            if st.button('Güncellemeyi Uygula'):
                try:
                    yedek_al()
                    meslek_guncelle(secilen_kod, {'meslek_adi_tr': guncel_ad})
                    model_paketini_esitle()
                    model_yukle.clear()
                    st.success('Meslek güncellendi ve model paketi eşitlendi.')
                except Exception as exc:
                    st.error(str(exc))
        else:
            if st.button('Manuel Yedek Al'):
                yol = yedek_al()
                st.info(f'Yedek oluşturuldu: {yol.name}')
            if VARSAYILAN_KAYIT_YOLU.exists():
                st.download_button(
                    'Test Kayıtlarını İndir (.jsonl)',
                    data=VARSAYILAN_KAYIT_YOLU.read_bytes(),
                    file_name='geri_bildirimler.jsonl',
                    mime='application/jsonl',
                )


yonetici_paneli_ciz()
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
                 'Anket yanıtlarınız ve geri bildirimleriniz yalnızca bu proje kapsamında, anonim '
                 'bir oturum kimliğiyle değerlendirilir ve üçüncü taraflarla paylaşılmaz.')
    katilimci = st.text_input('Katılımcı kodu (size bir kod verildiyse yazın, örn. K03; yoksa boş bırakın)',
                              max_chars=3, key='katilimci_girdi')
    onay = st.checkbox('Bilgilendirmeyi okudum, anonim olarak katılmayı kabul ediyorum.')
    if st.button('Ankete başla', type='primary', disabled=not onay):
        durum.baslangic_zamani = time.time()
        durum.katilimci_kodu = katilimci.strip().upper()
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
    eksik_mesaji('Şu sorular boş', [no + 1 for no in eksik if f'i{no}' in durum.get('eksikler', set())])
    geri, ileri = st.columns(2)
    if geri.button('← Geri'):
        git(durum.adim - 1)
    if ileri.button('İleri →', type='primary'):
        if eksik:
            eksikleri_goster([f'i{no}' for no in eksik])
        else:
            git(durum.adim + 1)

# --- 4. Beceri anketi --------------------------------------------------------
elif durum.adim == ADIM_BECERI:
    st.subheader('Beceriler')
    st.caption('Aşağıdaki ifadelerde kendinizi ne kadar yeterli görüyorsunuz?')
    ilerleme()
    for no, (anahtar, metin) in enumerate(BECERI_SORULARI, 1):
        soru(f'b_{anahtar}', f'{no}. {metin}', BECERI_OLCEK)
    eksik = [(no, f'b_{a}') for no, (a, _) in enumerate(BECERI_SORULARI, 1) if f'b_{a}' not in durum.cevap]
    eksik_mesaji('Şu sorular boş', [no for no, k in eksik if k in durum.get('eksikler', set())])
    geri, ileri = st.columns(2)
    if geri.button('← Geri'):
        git(durum.adim - 1)
    if ileri.button('Sonuçları göster', type='primary'):
        if eksik:
            eksikleri_goster([k for _, k in eksik])
        else:
            if 'anket_suresi_sn' not in durum:
                bas = durum.get('baslangic_zamani', time.time())
                durum.anket_suresi_sn = round(max(1.0, time.time() - bas), 1)
            git(ADIM_SONUC)

# --- 5. Sonuç ve Geri Bildirim (FG-4, FG-5, FG-6, FG-8) ----------------------
else:
    ilgi = {t: ilgi_puani([durum.cevap[f'i{no}'] for no, (tt, _) in enumerate(ILGI) if tt == t])
            for t in TIPLER}
    beceri = {a: durum.cevap[f'b_{a}'] for a, _ in BECERI_SORULARI}

    if 'oneriler' not in durum:
        t0 = time.perf_counter()
        durum.oneriler = model_yukle().oneri_yap(ilgi, beceri, k=5, ce_duzeltme=True)
        durum.yanit_suresi_sn = round(time.perf_counter() - t0, 4)

    if not durum.get('oturum_otomatik_kaydedildi'):
        oto_kayit = oturum_kaydet(
            ilgi=ilgi,
            beceri=beceri,
            oneriler=durum.oneriler,
            uygunluk={},
            memnuniyet={},
            anket_suresi_sn=durum.get('anket_suresi_sn', 0.0),
            yanit_suresi_sn=durum.get('yanit_suresi_sn', 0.0),
            katilimci_kodu=durum.get('katilimci_kodu', ''),
        )
        durum.oturum_kodu = oto_kayit['oturum_id']
        durum.oturum_tarih = oto_kayit['tarih']
        durum.uzak_kayit = oto_kayit['uzak_kayit_basarili']
        durum.oturum_otomatik_kaydedildi = True

    baskin = sorted(ilgi, key=ilgi.get, reverse=True)[:3]
    st.subheader('Sonuçlarınız')
    st.write('Baskın ilgi tipleriniz: ' + ', '.join(f'**{TIPLER[t]} ({t})**' for t in baskin))
    st.caption(f"Anket tamamlama süresi: {durum.get('anket_suresi_sn', 0):.0f} sn · "
               f"Öneri hesaplama süresi: {durum.get('yanit_suresi_sn', 0) * 1000:.1f} ms · "
               f"Oturum Kodu: {durum.get('oturum_kodu', '-')}")

    for o in durum.oneriler:
        sira = o['sira']
        a = o['aciklama']
        with st.container(border=True):
            st.markdown(f"### {sira}. {o['meslek']}")
            st.progress(o['uyum'] / 100, text=f"Uyum: %{o['uyum']}  ·  Holland kodu: {o['riasec_kodu']}")
            st.caption(f"İlgi uyumu %{o['ilgi_uyumu']} · Beceri uyumu %{o['beceri_uyumu']}")
            if a.get('ozet_metin'):
                st.caption(f"💡 {a['ozet_metin']}")
            if a['eslesen_ilgiler']:
                st.markdown('✅ **Eşleşen ilgiler:** ' + ', '.join(a['eslesen_ilgiler']))
            if a['eslesen_beceriler']:
                st.markdown('✅ **Eşleşen beceriler:** ' + ', '.join(a['eslesen_beceriler']))
            if a['gelistirilecek_beceriler']:
                st.markdown('📈 **Geliştirilmesi gereken beceriler:** ' + ', '.join(a['gelistirilecek_beceriler']))

            st.markdown('💼 **Bu meslek için iş ilanlarına bakın:**')
            for kolon, (site, link) in zip(st.columns(3), ilan_linkleri(o['meslek'], o.get('meslek_en')).items()):
                kolon.link_button(f"🔗 {site}", link)

            capa(f'uyg_{sira}')
            secim = st.radio(
                f"{sira}. öneri değerlendirmeniz:",
                options=['Uygun', 'Uygun değil'],
                index=None if sira not in durum.uygunluk else (0 if durum.uygunluk[sira] else 1),
                horizontal=True,
                key=f'uyg_{sira}',
                disabled=durum.kaydedildi,
            )
            if secim is not None:
                durum.uygunluk[sira] = (secim == 'Uygun')
            eksik_isareti(f'uyg_{sira}', secim is not None,
                          'Bu öneriyi "Uygun" veya "Uygun değil" olarak işaretleyin.')

    st.divider()
    st.subheader('Geri Bildirim ve Memnuniyet Formu')
    st.caption('Sistemin değerlendirilmesi için lütfen önerileri yukarıda "Uygun / Uygun değil" olarak '
               'işaretleyip aşağıdaki 5 soruyu yanıtlayın.')

    for no, (m_anahtar, m_metin) in enumerate(MEMNUNIYET_SORULARI, 1):
        secili_m = durum.memnuniyet.get(m_anahtar)
        capa(f'mem_{m_anahtar}')
        m_deger = st.radio(
            f'{no}. {m_metin}',
            list(MEMNUNIYET_OLCEK),
            index=None if secili_m is None else secili_m - 1,
            format_func=lambda d: f'{d} · {MEMNUNIYET_OLCEK[d]}',
            horizontal=True,
            key=f'mem_{m_anahtar}',
            disabled=durum.kaydedildi,
        )
        if m_deger is not None:
            durum.memnuniyet[m_anahtar] = m_deger
        eksik_isareti(f'mem_{m_anahtar}', m_deger is not None)

    yorum = st.text_area('Ek görüş veya öneriniz (isteğe bağlı):', key='yorum_metni', disabled=durum.kaydedildi)

    if durum.kaydedildi:
        st.success(f"Geri bildiriminiz anonim olarak kaydedildi (Oturum Kodu: `{durum.oturum_kodu}`). "
                   "Katkınız için teşekkür ederiz!")
        if os.environ.get('GITHUB_TOKEN') and not durum.get('uzak_kayit'):
            st.warning('Kaydınız kalıcı depoya aktarılamadı. Lütfen oturum kodunuzu test koordinatörüne bildirin.')
    else:
        eksik_oneri = [o['sira'] for o in durum.oneriler if o['sira'] not in durum.uygunluk]
        eksik_mem = [(no, k) for no, (k, _) in enumerate(MEMNUNIYET_SORULARI, 1) if k not in durum.memnuniyet]
        isaretli = durum.get('eksikler', set())
        eksik_mesaji('Değerlendirilmeyen öneriler', [s for s in eksik_oneri if f'uyg_{s}' in isaretli])
        eksik_mesaji('Boş memnuniyet soruları', [no for no, k in eksik_mem if f'mem_{k}' in isaretli])
        if st.button('Geri bildirimi gönder', type='primary'):
            if eksik_oneri or eksik_mem:
                eksikleri_goster([f'uyg_{s}' for s in eksik_oneri] + [f'mem_{k}' for _, k in eksik_mem])
            else:
                kayit = oturum_kaydet(
                    ilgi=ilgi,
                    beceri=beceri,
                    oneriler=durum.oneriler,
                    uygunluk=durum.uygunluk,
                    memnuniyet=durum.memnuniyet,
                    anket_suresi_sn=durum.get('anket_suresi_sn', 0.0),
                    yanit_suresi_sn=durum.get('yanit_suresi_sn', 0.0),
                    yorum=yorum,
                    oturum_id=durum.get('oturum_kodu'),
                    tarih=durum.get('oturum_tarih'),
                    katilimci_kodu=durum.get('katilimci_kodu', ''),
                )
                durum.kaydedildi = True
                durum.oturum_kodu = kayit['oturum_id']
                durum.uzak_kayit = kayit['uzak_kayit_basarili']
                st.rerun()

    st.divider()
    if st.button('Anketi yeniden başlat'):
        durum.cevap = {}
        durum.uygunluk = {}
        durum.memnuniyet = {}
        durum.kaydedildi = False
        for alan in ['oneriler', 'anket_suresi_sn', 'yanit_suresi_sn', 'baslangic_zamani', 'oturum_kodu',
                     'oturum_tarih', 'oturum_otomatik_kaydedildi', 'katilimci_kodu', 'uzak_kayit', 'eksikler']:
            durum.pop(alan, None)
        for k in [k for k in list(durum.keys()) if k.startswith(('r_', 'uyg_', 'mem_', 'yorum_', 'katilimci_girdi'))]:
            del durum[k]
        git(0)

kaydirma_uygula()