#Import Library
import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path


#Pengaturan Halaman
st.set_page_config(page_title="Dashboard Penjualan",layout="wide")
st.title("Dashboard Penjualan")
st.caption("Sales Performance Analysis | Januari-Juni 2026")


#Membaca data excel
file = Path(__file__).parent / "13. Data Penjualan (Latihan).xlsx"
@st.cache_data
def load_data():
    waktu = pd.read_excel(file, sheet_name="Dimensi_Waktu")

produk = pd.read_excel(file, sheet_name="Dimensi Produk")
    cabang = pd.read_excel(file, sheet_name="Dimensi Cabang")
    fakta = pd.read_excel(file, sheet_name="Fakta Penjualan")
    #Menggabungkan Tabel
    data = fakta.merge(waktu, on="ID Waktu", validate="many_to_one")
    data = data.merge(produk, on="ID Produk", validate="many_to_one")
    data = data.merge(cabang, on="ID Cabang", validate="many_to_one")
    return data
data = load_data()


