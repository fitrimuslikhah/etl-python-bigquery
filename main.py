import os
import pandas as pd
from google.cloud import bigquery
from google.oauth2 import service_account

# 1.Menentukan Project ID dan nama file kredensial
PROJECT_ID = "windy-skyline-427713-v8"
KEY_PATH = "credentials.json"

credentials = service_account.Credentials.from_service_account_file(KEY_PATH)
client = bigquery.Client(credentials=credentials, project=PROJECT_ID)
dataset_id = "belajar_de"

# 2.Extract & Transform : Membuat Data Master Kategori & Transaksi
#Data Master Kategori
df_kategori  = pd.DataFrame({
    "id_kategori": [101, 102, 103],
    "nama_kategori": ["Laptop & Komputer", "Aksesoris HP", "Audio"]
})

# Data Transaksi Penjualan (Memakai Foreign Key: id_kategori)
df_transaksi = pd.DataFrame({
    "id_transaksi": ["TRX001", "TRX002", "TRX003","TRX004"],
    "nama_produk": ["Laptop Lenovo", "Mouse Wireless", "Headset Bluetooth", "Keyboard Mechanical"],
    "id_kategori": [101, 102, 103, 101],
    "jumlah_terjual": [1, 2, 1, 3],
    "total_harga": [8000000, 300000, 450000, 1350000 ]
})

# Proses Join di Python
# Melakukan Inner Join anatara df_transaksi dan df_kategori berdasarkan 'id_kategori'
df_joined = pd.merge(
    df_transaksi,
    df_kategori,
    on="id_kategori",
    how="inner"
)

# Pilih kolom agar rapih
df_final = df_joined[["id_transaksi", "nama_produk", "nama_kategori", "jumlah_terjual", "total_harga"]]

print("hasil join data di python")
print("df_final")
print("-------------------------")

# 3.Upload hasil join ke BigQuery
table_id = f"{PROJECT_ID}.{dataset_id}.fakta_penjualan"

# Job Config untuk memperbaharui data (WRITE_TRUNCATE = timpa jika sample sudah ada)
job_config = bigquery.LoadJobConfig(
    write_disposition=bigquery.WriteDisposition.WRITE_TRUNCATE
)

job = client.load_table_from_dataframe(df_final, table_id, job_config=job_config)
job.result()

print(f"\Berhasil, data hasil join ({len(df_final)} baris) sukses di upload ke table: {table_id}")


