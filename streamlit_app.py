import streamlit as st
import requests
import pandas as pd

st.set_page_config(page_title="AI Prediksi Bola", page_icon="⚽")
st.title("⚽ AI Prediksi Match")
st.caption("Pilih liga dan tim untuk melihat peluang Home, Draw, atau Away.")

@st.cache_data(ttl=3600)
def muat_data_liga(kode_file):
    url = f"https://githubusercontent.com{kode_file}.json"
    data = requests.get(url).json()
    rows = []
    for m in data.get("matches", []):
        if "score" in m and "ft" in m["score"]:
            rows.append({
                "HomeTeam": m["team1"],
                "AwayTeam": m["team2"],
                "FTHG": m["score"]["ft"][0],
                "FTAG": m["score"]["ft"][1]
            })
    return pd.DataFrame(rows)

liga_dict = {
    "Liga Inggris (Premier League)": "en.1",
    "Liga Spanyol (La Liga)": "es.1",
    "Liga Italia (Serie A)": "it.1",
    "Liga Jerman (Bundesliga)": "de.1",
    "Liga Prancis (Ligue 1)": "fr.1"
}

liga = st.selectbox("Pilih Liga:", list(liga_dict.keys()))

try:
    df = muat_data_liga(liga_dict[liga])
    tim_list = sorted(df['HomeTeam'].unique())

    home = st.selectbox("Tim Tuan Rumah (Home):", tim_list, index=0)
    away = st.selectbox("Tim Tamu (Away):", tim_list, index=1)

    if st.button("Prediksi Hasil Match", type="primary", use_container_width=True):
        if home == away:
            st.warning("Pilih dua tim yang berbeda.")
        else:
            laga_h = df[(df['HomeTeam'] == home) | (df['AwayTeam'] == home)].tail(5)
            laga_a = df[(df['HomeTeam'] == away) | (df['AwayTeam'] == away)].tail(5)

            gol_h = laga_h.apply(lambda r: r['FTHG'] if r['HomeTeam'] == home else r['FTAG'], axis=1).mean()
            keb_h = laga_h.apply(lambda r: r['FTAG'] if r['HomeTeam'] == home else r['FTHG'], axis=1).mean()

            gol_a = laga_a.apply(lambda r: r['FTHG'] if r['HomeTeam'] == away else r['FTAG'], axis=1).mean()
            keb_a = laga_a.apply(lambda r: r['FTAG'] if r['HomeTeam'] == away else r['FTHG'], axis=1).mean()

            skor_h = ((gol_h + keb_a) / 2) * 1.15 + 0.2
            skor_a = ((gol_a + keb_h) / 2) + 0.2
            seri = 0.85

            total = skor_h + skor_a + seri
            p_home = round((skor_h / total) * 100, 1)
            p_away = round((skor_a / total) * 100, 1)
            p_draw = round(100 - (p_home + p_away), 1)

            st.divider()
            c1, c2, c3 = st.columns(3)
            c1.metric("🏠 Home", f"{p_home}%")
            c2.metric("🤝 Draw", f"{p_draw}%")
            c3.metric("✈️ Away", f"{p_away}%")
except Exception as e:
    st.error("Gagal memuat data dari GitHub. Coba muat ulang halaman.")
