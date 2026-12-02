import streamlit as st
import pandas as pd

st.set_page_config(page_title="AI Prediksi Bola", page_icon="⚽")
st.title("⚽ AI Prediksi Match Sepak Bola")
st.write("Simulasi probabilitas hasil pertandingan (**Home**, **Draw**, atau **Away**).")

col1, col2 = st.columns(2)

with col1:
        tim_home = st.text_input("Tim Tuan Rumah (Home)", "Arsenal")
            xg_home = st.slider("Rata-rata xG Home (5 laga)", 0.0, 4.0, 1.8, 0.1)
                form_home = st.slider("Poin 5 Laga Kandang (Max 15)", 0, 15, 11)

                with col2:
                        tim_away = st.text_input("Tim Tamu (Away)", "Chelsea")
                            xg_away = st.slider("Rata-rata xG Away (5 laga)", 0.0, 4.0, 1.4, 0.1)
                                form_away = st.slider("Poin 5 Laga Tandang (Max 15)", 0, 15, 8)

                                if st.button("Hitung Probabilitas Kemenangan", type="primary"):
                                        # Kombinasi bobot xG dan performa 5 laga terakhir + faktor kandang
                                            kekuatan_home = (xg_home * 1.15) + (form_home / 15)
                                                kekuatan_away = xg_away + (form_away / 15)
                                                    faktor_seri = 0.85

                                                        total = kekuatan_home + kekuatan_away + faktor_seri
                                                            prob_home = round((kekuatan_home / total) * 100, 1)
                                                                prob_away = round((kekuatan_away / total) * 100, 1)
                                                                    prob_draw = round(100 - (prob_home + prob_away), 1)

                                                                        st.subheader("Hasil Prediksi AI:")
                                                                            c1, c2, c3 = st.columns(3)
                                                                                c1.metric(f"Home ({tim_home})", f"{prob_home}%")
                                                                                    c2.metric("Draw (Seri)", f"{prob_draw}%")
                                                                                        c3.metric(f"Away ({tim_away})", f"{prob_away}%")

                                                                                            # Grafik batang probabilitas
                                                                                                df_prob = pd.DataFrame({
                                                                                                            "Hasil": [f"Home ({tim_home})", "Draw", f"Away ({tim_away})"],
                                                                                                                    "Probabilitas (%)": [prob_home, prob_draw, prob_away]
                                                                                                })
                                                                                                    st.bar_chart(df_prob.set_index("Hasil"))
                                                                                                    import streamlit as st
                                                                                                    import pandas as pd

                                                                                                    st.set_page_config(page_title="AI Prediksi Bola", page_icon="⚽")
                                                                                                    st.title("⚽ AI Prediksi Match Sepak Bola")
                                                                                                    st.write("Simulasi probabilitas hasil pertandingan (**Home**, **Draw**, atau **Away**).")

                                                                                                    col1, col2 = st.columns(2)

                                                                                                    with col1:
                                                                                                            tim_home = st.text_input("Tim Tuan Rumah (Home)", "Arsenal")
                                                                                                                xg_home = st.slider("Rata-rata xG Home (5 laga)", 0.0, 4.0, 1.8, 0.1)
                                                                                                                    form_home = st.slider("Poin 5 Laga Kandang (Max 15)", 0, 15, 11)

                                                                                                                    with col2:
                                                                                                                            tim_away = st.text_input("Tim Tamu (Away)", "Chelsea")
                                                                                                                                xg_away = st.slider("Rata-rata xG Away (5 laga)", 0.0, 4.0, 1.4, 0.1)
                                                                                                                                    form_away = st.slider("Poin 5 Laga Tandang (Max 15)", 0, 15, 8)

                                                                                                                                    if st.button("Hitung Probabilitas Kemenangan", type="primary"):
                                                                                                                                            # Kombinasi bobot xG dan performa 5 laga terakhir + faktor kandang
                                                                                                                                                kekuatan_home = (xg_home * 1.15) + (form_home / 15)
                                                                                                                                                    kekuatan_away = xg_away + (form_away / 15)
                                                                                                                                                        faktor_seri = 0.85

                                                                                                                                                            total = kekuatan_home + kekuatan_away + faktor_seri
                                                                                                                                                                prob_home = round((kekuatan_home / total) * 100, 1)
                                                                                                                                                                    prob_away = round((kekuatan_away / total) * 100, 1)
                                                                                                                                                                        prob_draw = round(100 - (prob_home + prob_away), 1)

                                                                                                                                                                            st.subheader("Hasil Prediksi AI:")
                                                                                                                                                                                c1, c2, c3 = st.columns(3)
                                                                                                                                                                                    c1.metric(f"Home ({tim_home})", f"{prob_home}%")
                                                                                                                                                                                        c2.metric("Draw (Seri)", f"{prob_draw}%")
                                                                                                                                                                                            c3.metric(f"Away ({tim_away})", f"{prob_away}%")

                                                                                                                                                                                                # Grafik batang probabilitas
                                                                                                                                                                                                    df_prob = pd.DataFrame({
                                                                                                                                                                                                                "Hasil": [f"Home ({tim_home})", "Draw", f"Away ({tim_away})"],
                                                                                                                                                                                                                        "Probabilitas (%)": [prob_home, prob_draw, prob_away]
                                                                                                                                                                                                    })
                                                                                                                                                                                                        st.bar_chart(df_prob.set_index("Hasil"))
                                                                                                                                                
                                                                                                })