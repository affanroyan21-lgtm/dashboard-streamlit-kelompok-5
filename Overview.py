import streamlit as st
# 2. JUDUL DAN DESKRIPSI
st.title("Sales and Rental Analytics Dashboard")
st.caption("Analisis Kinerja Penjualan Transportasi dan Penyewaan Film")

st.write("""
Dashboard ini mempermudah pengguna melihat ringkasan data, memantau perkembangan kinerja, dan membandingkan hasil analisis dari masing-masing database.
""")

st.divider()

# 3. IDENTITAS PENGEMBANG
st.header("Identitas Pengembang")

col1, col2 = st.columns(2)

with col1:
    st.write("**Nama Pengembang**")
    st.write("Quinta Pascalara Dewani")
    st.write("Zulfa Jasmine Ramadhanty")
    st.write("Affan Royan Fathoni")
    st.write("Zahra Nidaul Rahma")

with col2:
    st.write("**Nomor Induk Mahasiswa**")
    st.write("25031030017")
    st.write("25031030062")
    st.write("25031030075")
    st.write("25031030056")

st.divider()


# 4. DESKRIPSI DATABASE
st.header("Database")

col1, col2 = st.columns(2)

with col1:
   with st.container(border=True):
    st.subheader("Classicmodels")
    st.write("""
    Database Classicmodels terdiri atas 8 tabel yang memuat informasi mengenai pelanggan, karyawan, produk, pesanan, dan pembayaran. Data tersebut digunakan untuk menganalisis jumlah penjualan, pola transaksi, serta produk yang paling diminati.
    """)
    if st.button("CLICK HERE!", use_container_width=True, key="btn_classicmodels"):
        st.switch_page("pages/1_ClassicModels.py")
    
with col2:
   with st.container(border=True):
    st.subheader("Sakila")
    st.write("""
    Database Sakila terdiri atas 16 tabel yang memuat informasi mengenai film, aktor, pelanggan, penyewaan, dan pembayaran. Data tersebut digunakan untuk menganalisis jumlah penyewaan, pola transaksi, serta kategori film yang paling banyak diminati.
    """)
    if st.button("CLICK HERE!", use_container_width=True, key="btn_sakila"):
        st.switch_page("pages/2_Sakila.py")

st.divider()

# 5. Tujuan Proyek
st.header("Tujuan Proyek")
st.write("""
Proyek ini bertujuan untuk menerapkan pengolahan dan analisis data dari database Classicmodels dan Sakila melalui query SQL serta visualisasi interaktif. Hasil analisis diharapkan dapat memberikan informasi mengenai kinerja penjualan dan penyewaan film sebagai bahan evaluasi dan pendukung pengambilan keputusan.
""")

st.divider()
st.caption("Proyek Akhir Basis Data Statistika 2026")