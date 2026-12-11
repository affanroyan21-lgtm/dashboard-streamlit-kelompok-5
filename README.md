# Dashboard Analitik Database

Aplikasi Streamlit untuk analisis:
1. Classicmodels: Analisis Kinerja Penjualan.
2. Sakila: Analisis Kinerja Penyewaan Film.

## Struktur
- `app.py`: halaman overview.
- `database.py`: koneksi dan pembacaan query.
- `pages/1_Classicmodels.py`: dashboard penjualan.
- `pages/2_Sakila.py`: dashboard penyewaan.
- `queries/`: query SQL analisis.
- `.streamlit/secrets.toml`: konfigurasi koneksi lokal (jangan dibagikan).

## Konfigurasi
Buat `.streamlit/secrets.toml` berdasarkan `.streamlit/secrets.toml.example`.
Isi username dan password MySQL sesuai konfigurasi lokal.

## Menjalankan aplikasi
Dari folder `source_code`:

```powershell
& "C:\Users\ACER\AppData\Local\Programs\Python\Python314\python.exe" -m streamlit run overview.py
```

Pastikan MySQL aktif dan database `classicmodels` serta `sakila` sudah tersedia.

## Catatan metrik
Classicmodels:
- Total Sales = SUM(quantityOrdered * priceEach).
- Total Orders = COUNT DISTINCT orderNumber.
- Average Order Value = Total Sales / Total Orders.

Sakila:
- Total Rentals = COUNT DISTINCT rental_id.
- Total Rental Revenue = SUM(payment.amount).
- Average Rental Duration = rata-rata selisih return_date dan rental_date untuk rental yang telah dikembalikan.

Filter tanggal Sakila menggunakan `rental_date` untuk metrik penyewaan dan `payment_date` untuk pendapatan. Kedua tanggal merepresentasikan peristiwa yang berbeda.
