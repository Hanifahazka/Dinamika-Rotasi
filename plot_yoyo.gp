set terminal pngcairo size 800,450 enhanced font "Arial,11" rounded

set style line 1 lc rgb "#2b6cb0" lw 2
set style line 2 lc rgb "#dd6b20" pt 7 ps 1.4

# GAMBAR 1
set output "gambar1_percepatan.png"
set title "Percepatan jatuh yoyo terhadap R/r"
set xlabel "R/r"
set ylabel "Percepatan a (m/s^2)"
set xrange [1:10]
set yrange [0:7]
set xtics 1
set ytics 1
set grid lt 0 lc rgb "#cccccc"
set key top right
plot "data_teori.dat" using 1:2 with lines ls 1 title "Teori", \
     "data_simulasi.dat" using 4:6 with points ls 2 title "Simulasi"

# GAMBAR 2
set output "gambar2_waktu_jatuh.png"
set title "Waktu jatuh yoyo terhadap R/r (h = 1.00 m)"
set xlabel "R/r"
set ylabel "Waktu jatuh t (s)"
set xrange [1:10]
set yrange [0:3.5]
set xtics 1
set ytics 0.5
set grid lt 0 lc rgb "#cccccc"
set key top left
plot "data_teori.dat" using 1:3 with lines ls 1 title "Teori", \
     "data_simulasi.dat" using 4:8 with points ls 2 title "Simulasi"

# GAMBAR 3
set output "gambar3_distribusi_energi.png"
set title "Distribusi Energi Translasi dan Rotasi Yoyo"
set xlabel "Variasi (lihat Tabel 4)"
set ylabel "Persentase energi (%)"
set xrange [-0.6:5.6]
set yrange [0:100]
unset xtics
set xtics nomirror
set ytics 20
set grid y lt 0 lc rgb "#cccccc"
set style data histograms
set style histogram rowstacked
set style fill solid 0.85 border -1
set boxwidth 0.48
set key outside top center horizontal samplen 2
plot "data_simulasi.dat" using 12:xtic(1) lc rgb "#3182ce" title "Translasi (%)", \
     "" using 13 lc rgb "#ed8936" title "Rotasi (%)"

# GAMBAR 4
set output "gambar4_fraksi_rotasi.png"
set title "Fraksi energi rotasi terhadap R/r"
set xlabel "R/r"
set ylabel "Energi rotasi (% dari energi total)"
set xrange [1:10]
set yrange [0:105]
set xtics 1
set ytics 20
set grid lt 0 lc rgb "#cccccc"
set key bottom right
plot "data_teori.dat" using 1:4 with lines ls 1 title "Teori", \
     "data_simulasi.dat" using 4:13 with points ls 2 title "Simulasi"

unset output
