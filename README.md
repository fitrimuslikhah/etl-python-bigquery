# Python to BigQuery Data Pipeline (ETL)

Pipeline data berbasis Python untuk mengolah data transaksi dan kategori produk secara otomatis sebelum disimpan ke Google Cloud BigQuery

## Tech Stack
- **Language:** Python
- **Libraries:** Pandas, PyArrow, Google Cloud BigQuery Client
- **Data Warehouse:** Google Cloud BigQuery

## Alur ETL
1. **Extract:** Mengambil data mentah transaksi dan kategori produk.
2. **Transform:** Melakukan penggabungan data (*INNER JOIN*) menggunakan `pandas.merge()` untuk menyatukan detail kategori ke dalam data transaksi.
3. **Load:** Mengirimkan *dataframe* hasil transformasi secara otomatis ke tabel `fakta_penjualan` di BigQuery.

## Cara Menjalankan
1. Clone repository ini:
   ```bash
   git clone https://github.com/fitri-muslikhah/etl-python-bigquery.git