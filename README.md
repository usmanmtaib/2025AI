# Dashboard Monitoring Sungai

Kumpulan dashboard Streamlit untuk memantau arus sungai, menghitung debit, dan melihat kualitas air.

## Fitur

- Dashboard utama monitoring sungai
- Dashboard khusus arus untuk perhitungan lebih fokus
- Versi Streamlit sederhana untuk input cepat
- Navigasi launcher di `main.py`
- Logika perhitungan dipusatkan di `air_helpers.py`

## Struktur Proyek

- `main.py` - launcher utama
- `dashboard_sungai.py` - dashboard lengkap monitoring sungai
- `dashboard_arus.py` - dashboard khusus arus
- `monitoring_air.py` - versi Streamlit sederhana
- `air_helpers.py` - helper logika perhitungan
- `requirements.txt` - dependensi Python

## Menjalankan Secara Lokal

```powershell
python -m streamlit run main.py
```

Kalau ingin langsung membuka dashboard tertentu:

```powershell
python -m streamlit run dashboard_sungai.py
python -m streamlit run dashboard_arus.py
python -m streamlit run monitoring_air.py
```

## Deploy ke Streamlit Community Cloud

1. Push project ini ke GitHub.
2. Buka [Streamlit Community Cloud](https://share.streamlit.io).
3. Login dengan akun GitHub.
4. Klik **Create app**.
5. Pilih repository dan branch yang berisi project ini.
6. Set entrypoint ke `main.py`.
7. Klik **Deploy**.

## Dependencies

Dependensi utama ada di `requirements.txt`:

- streamlit
- pandas
- numpy
- plotly

## Catatan

- Pastikan `main.py` berada di root repository agar mudah dipakai sebagai launcher.
- Jika ingin tampilan yang lebih konsisten di Cloud, atur file `.streamlit/config.toml`.

