import streamlit as st
from database import test_connection
databases = ["classicmodels", "sakila"]
st.title("Pengujian Koneksi Database")
for database in databases:
    try:
        if test_connection(database):
            st.success(f"{database}: Berhasil terhubung!")
    except Exception as e:
        st.error(f"{database}: Gagal terhubung!")
        st.code(str(e))