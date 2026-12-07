# Simulasi Gate Parkir

## 1. Deskripsi Proyek

Proyek ini merupakan simulasi sistem gate parkir yang menggunakan Python untuk memproses data kendaraan masuk dan keluar melalui empat gate. Sistem ini menerapkan multiprocessing untuk membandingkan kinerja pemrosesan Sequential dan Parallel berdasarkan waktu eksekusi, penggunaan CPU, penggunaan RAM, dan throughput.

## 2. Fitur Sistem

1. **Simulasi Gate Parkir**  
   Mensimulasikan kendaraan mobil dan motor yang masuk dan keluar melalui empat gate.

2. **Analisis Data Kendaraan**  
   Menganalisis data kedatangan kendaraan, penolakan kendaraan, pendapatan parkir, dan kapasitas parkir.

3. **Eksperimen Multiprocessing**  
   Membandingkan pemrosesan Sequential dengan multiprocessing menggunakan 1, 2, dan 4 worker.

4. **Monitoring Kinerja**  
   Mengukur waktu eksekusi, penggunaan CPU, penggunaan RAM, peak RAM, dan throughput.

5. **Dashboard Visualisasi**  
   Menampilkan grafik perbandingan kinerja dari hasil eksperimen.

## 3. Persyaratan

- Pyhton
- Vs Code
- Library sudah tercantum dalam `requirements.txt`

## 4. Instalasi

Sebelum menjalankan program, pastikan seluruh file proyek sudah berada dalam satu folder.

### Membuat Virtual Environment

python -m venv .venv

### Mengaktifkan Virtual Environment

Jalankan perintah ini melalui terminal:

Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
.\.venv\Scripts\Activate.ps1


Jika berhasil, akan muncul tulisan `(.venv)` di awal terminal.

### Install Library

python -m pip install -r requirements.txt


## 5. Menjalankan Program

Pastikan terminal berada di folder utama proyek dan virtual environment sudah aktif.

Jalankan program:

**Membuat Data Kendaraan**
python -m data.data_generator


**Menjalankan Simulasi Parkir**
python -m simulation.parking_simulator


**Menjalankan Eksperimen Multiprocessing**
python -m parallel.parallel_processor

**Menjalankan Dashboard**
python -m dashboard.dashboard_performance

## 6. Skenario Eksperimen

Eksperimen dilakukan menggunakan empat skenario:

1. Sequential (tanpa multiprocessing).
2. Multiprocessing dengan 1 worker.
3. Multiprocessing dengan 2 worker.
4. Multiprocessing dengan 4 worker.

Setiap skenario dijalankan sebanyak tiga kali menggunakan dataset yang sama. Hasil pengujian dirangkum menggunakan nilai tengah (median).

## 7. Hasil Pengujian

Data hasil simulasi dan eksperimen disimpan dalam folder:

`data/generated/`

File hasil yang dihasilkan antara lain:

- `vehicle_data.csv` — data kendaraan yang dibuat.
- `simulation_log.csv` — catatan hasil simulasi parkir.
- `performance_results.csv` — hasil pengukuran kinerja setiap pengujian.
- `dashboard_performance.png` — hasil visualisasi kinerja.

## 8. Catatan

Pastikan data kendaraan dan hasil simulasi sudah dibuat sebelum menjalankan eksperimen multiprocessing. Dashboard dijalankan setelah hasil eksperimen tersedia.