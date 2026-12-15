import numpy as np
from scipy.integrate import solve_ivp

# ==============================================================================
# 1. PARAMETER KONSTAN & SKENARIO VARIASI (Sesuai Tabel 1 & Subbab 2.3)
# ==============================================================================
m = 0.060        # massa yoyo (kg) -> 60 g
g = 9.8          # percepatan gravitasi (m/s^2)
h = 1.0          # panjang tali / jarak jatuh (m)
k = 0.5          # faktor bentuk silinder pejal (I = k * m * R^2)
E_pot = m * g * h  # energi potensial awal = 0.5880 J

# Daftar skenario: (Label, R_mm, r_mm)
variasi = [
    ("V1.1", 28.0, 3.0),
    ("V1.2", 28.0, 5.0),
    ("V1.3", 28.0, 7.0),
    ("V2.1", 20.0, 5.0),
    ("V2.2", 28.0, 5.0),
    ("V2.3", 35.0, 5.0),
]

# ==============================================================================
# 2. PERHITUNGAN ANALITIK & SIMULASI NUMERIK RK45 (Subbab 2.2, 2.4, & 3.4)
# ==============================================================================
hasil_simulasi = []
max_rel_err_energi = 0.0
max_rel_err_a = 0.0

for label, R_mm, r_mm in variasi:
    R = R_mm * 1e-3  # konversi ke meter
    r = r_mm * 1e-3  # konversi ke meter
    rasio = R / r

    # --- Perhitungan Analitik ---
    I = k * m * (R ** 2)                    # Momen inersia (kg.m^2)
    Lambda = k * (R ** 2) / (r ** 2)        # Faktor inersia tak berdimensi
    a_teori = g / (1.0 + Lambda)            # Percepatan linear (m/s^2)
    alpha_teori = a_teori / r               # Percepatan sudut (rad/s^2)
    t_teori = np.sqrt(2.0 * h / a_teori)    # Waktu tempuh jatuh (s)
    v_teori = a_teori * t_teori             # Kecepatan linear akhir (m/s)
    omega_teori = v_teori / r               # Kecepatan sudut akhir (rad/s)

    # --- Simulasi Numerik ODE (Metode RK45) ---
    # State vector y_state = [posisi_y, kecepatan_v]
    def persamaan_gerak(t, state):
        y_pos, v_vel = state
        return [v_vel, a_teori]

    def capai_dasar(t, state):
        return state[0] - h  # Berhenti tepat saat y = h (1.0 m)
    capai_dasar.terminal = True
    capai_dasar.direction = 1

    sol = solve_ivp(
        persamaan_gerak,
        t_span=(0.0, 10.0),
        y0=[0.0, 0.0],
        method="RK45",
        events=capai_dasar,
        rtol=1e-12,
        atol=1e-14
    )

    t_sim = sol.t_events[0][0]
    v_sim = sol.y_events[0][0][1]
    a_sim = (v_sim ** 2) / (2.0 * h)
    omega_sim = v_sim / r

    # --- Distribusi Energi ---
    Et = 0.5 * m * (v_sim ** 2)
    Er = 0.5 * I * (omega_sim ** 2)
    E_total = Et + Er
    persen_Et = (Et / E_total) * 100.0
    persen_Er = (Er / E_total) * 100.0

    # --- Validasi Galat Numerik ---
    rel_err_energi = abs(E_total - E_pot) / E_pot * 100.0
    rel_err_a = abs(a_sim - a_teori) / a_teori * 100.0
    max_rel_err_energi = max(max_rel_err_energi, rel_err_energi)
    max_rel_err_a = max(max_rel_err_a, rel_err_a)

    hasil_simulasi.append({
        "label": label, "R_mm": R_mm, "r_mm": r_mm, "rasio": rasio,
        "I": I, "a": a_sim, "alpha": alpha_teori, "t": t_sim,
        "v": v_sim, "omega": omega_sim,
        "Et": Et, "Er": Er, "E_total": E_total,
        "persen_Et": persen_Et, "persen_Er": persen_Er
    })

# ==============================================================================
# 3. CETAK RINGKASAN VALIDASI KE TERMINAL
# ==============================================================================
print("=== HASIL VALIDASI SIMULASI YOYO (m = 60 g, h = 1.0 m, g = 9.8 m/s^2) ===")
print(f"{'Var':<5} | {'R/r':>5} | {'I(1e-5)':>8} | {'a(m/s2)':>7} | {'t(s)':>6} | {'%Et':>6} | {'%Er':>6}")
print("-" * 60)
for d in hasil_simulasi:
    print(f"{d['label']:<5} | {d['rasio']:>5.2f} | {d['I']*1e5:>8.3f} | "
          f"{d['a']:>7.4f} | {d['t']:>6.3f} | {d['persen_Et']:>6.2f} | {d['persen_Er']:>6.2f}")

print("-" * 60)
print(f"Energi Potensial Awal (mgh)         : {E_pot:.4f} J")
print(f"Galat Relatif Maksimum Energi (%)   : {max_rel_err_energi:.2e} %")
print(f"Galat Relatif Maksimum Percepatan(%): {max_rel_err_a:.2e} %")

# ==============================================================================
# 4. EKSPOR DATA UNTUK GNUPLOT (.dat)
# ==============================================================================
# File 1: Titik simulasi pada berbagai rasio R/r (untuk Gambar 1, 2, dan 4)
with open("data_simulasi.dat", "w") as f:
    f.write("# Label  R_mm  r_mm  R_per_r  I_kgm2  a_ms2  alpha_rads2  t_s  omega_rads  Et_J  Er_J  persen_Et  persen_Er\n")
    for d in hasil_simulasi:
        f.write(f"{d['label']}  {d['R_mm']:.1f}  {d['r_mm']:.1f}  {d['rasio']:.6f}  "
                f"{d['I']:.8e}  {d['a']:.6f}  {d['alpha']:.6f}  {d['t']:.6f}  "
                f"{d['omega']:.6f}  {d['Et']:.6f}  {d['Er']:.6f}  {d['persen_Et']:.4f}  {d['persen_Er']:.4f}\n")

# File 2: Kurva kontinu teori untuk R/r dari 1.0 hingga 10.0 (untuk Gambar 1, 2, dan 4)
rasio_grid = np.linspace(1.0, 10.0, 500)
with open("data_teori.dat", "w") as f:
    f.write("# R_per_r  a_teori  t_teori  persen_Er_teori\n")
    for x in rasio_grid:
        lam = k * (x ** 2)
        a_th = g / (1.0 + lam)
        t_th = np.sqrt(2.0 * h / a_th)
        fr_th = (lam / (1.0 + lam)) * 100.0
        f.write(f"{x:.6f}  {a_th:.6f}  {t_th:.6f}  {fr_th:.6f}\n")

print("\nFile 'data_simulasi.dat' dan 'data_teori.dat' berhasil dibuat.")
