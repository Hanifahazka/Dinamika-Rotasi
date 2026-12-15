# Simulasi dan Analisis Distribusi Energi Translasi dan Rotasi pada Yoyo

Repositori ini berisi kode sumber Python dan skrip visualisasi Gnuplot untuk mendukung artikel ilmiah berjudul **"Distribusi Energi Translasi dan Rotasi pada Yoyo dengan Variasi Jari-Jari"**.

## Deskripsi Singkat
Proyek ini memodelkan yoyo sebagai silinder pejal homogen bermassa $m = 60\text{ g}$ yang jatuh sejauh $h = 1,0\text{ m}$ ($g = 9,8\text{ m/s}^2$) dengan tali ringan, tidak mulur, dan tanpa slip. Simulasi dilakukan untuk memetakan pengaruh variasi jari-jari poros ($r$) dan jari-jari luar ($R$) terhadap momen inersia ($I$), kinematika gerak ($a, \alpha, t, \omega$), serta proporsi energi kinetik translasi ($\%E_t$) dan rotasi ($\%E_r$).

## Struktur Berkas
```text
├── simulasi_yoyo.py               # Perhitungan analitik, simulasi ODE (RK45), & validasi energi
├── plot_yoyo.gp                   # Skrip Gnuplot untuk menghasilkan Gambar 1–4
├── Readme yoyo.md                      # Dokumentasi proyek
├── data_simulasi.dat              # (Dihasilkan otomatis) Data numerik 6 variasi
├── data_teori.dat                 # (Dihasilkan otomatis) Kurva analitik kontinu R/r = 1..10
├── gambar1_percepatan.png         # (Dihasilkan otomatis) Grafik percepatan a vs R/r
├── gambar2_waktu_jatuh.png        # (Dihasilkan otomatis) Grafik waktu jatuh t vs R/r
├── gambar3_distribusi_energi.png  # (Dihasilkan otomatis) Diagram batang bertumpuk %Et & %Er
└── gambar4_fraksi_rotasi.png      # (Dihasilkan otomatis) Grafik fraksi energi rotasi vs R/r

### 1. Percepatan dan Waktu Jatuh terhadap $R/r$
![Percepatan Yoyo](gambar1_percepatan.png)
![Waktu Jatuh Yoyo](gambar2_waktu_jatuh.png)

### 2. Distribusi Energi Translasi dan Rotasi
![Distribusi Energi](gambar3_distribusi_energi.png)
![Fraksi Energi Rotasi](gambar4_fraksi_rotasi.png)