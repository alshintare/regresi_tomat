import streamlit as st
import pandas as pd
import joblib

st.set_page_config(
	page_title = "Regresi Tomat",
	page_icon = "🍅"
)

model = joblib.load("model.joblib")

st.title("Regresi Tomat 🍅")
st.markdown("Aplikasi Machine Learning Prediksi Penjualan")

st.sidebar.title("Prediksi Total Penjualan Tomat")
st.sidebar.info(
	"Aplikasi ini dibuat untuk dapat memprediksi total penjualan tomat berdasarkan data."
)

Harga = st.slider("Harga", 6000, 14000, 9000)
Hari = st.pills("Hari",["Senin","Selasa","Rabu","Kamis","Jumat","Sabtu","Minggu"], default="Minggu")
Cuaca = st.pills("Bimbel",["Cerah", "Berawan", "Mendung", "Hujan"], default="Cerah")
Promo = st.pills("Promo",["Ya", "Tidak"], default="Ya")

if st.button("Prediksi", type="primary"):
	data_baru = pd.DataFrame([[Harga,Hari,Cuaca,Promo]],
            columns=["Harga","Hari","Cuaca","Promo"])
	prediksi = model.predict(data_baru)[0]
	st.success(f"Model memprediksi total penjualan : {prediksi:.0f}")
	st.balloons()

st.divider()
st.caption("Dibuat dengan 🍅 oleh Alshintaree")
