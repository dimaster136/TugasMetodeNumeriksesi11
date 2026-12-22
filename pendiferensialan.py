
# TUGAS METODE NUMERIK
# Pendiferensialan Numerik (Beda Hingga)
# Estimasi Kecepatan Request Server NusaCloud

# Data waktu dan total request
t = [0, 1, 2, 3, 4, 5, 6]
y = [0.0, 1.5, 4.0, 8.5, 15.0, 24.0, 36.0]

# Menentukan titik dan langkah
t_target = 3
h = 1

# Mencari indeks waktu target
i = t.index(t_target)

# Menghitung beda maju
maju = (y[i + 1] - y[i]) / h

# Menghitung beda mundur
mundur = (y[i] - y[i - 1]) / h

# Menghitung beda tengah
tengah = (y[i + 1] - y[i - 1]) / (2 * h)

# Menampilkan hasil
print("======================================")
print("   ANALISIS REQUEST SERVER NUSACLOUD")
print("          METODE BEDA HINGGA")
print("======================================")

print("\nData yang digunakan:")
for waktu, request in zip(t, y):
    print(f"Menit {waktu}: {request:.3f} ribu request")

print("\nParameter perhitungan:")
print(f"Waktu target (t) : {t_target} menit")
print(f"Langkah (h)      : {h} menit")

print("\nHasil perhitungan:")
print(f"Beda Maju   : {maju:.3f} ribu request/menit")
print(f"Beda Mundur : {mundur:.3f} ribu request/menit")
print(f"Beda Tengah : {tengah:.3f} ribu request/menit")

print("\nKesimpulan:")
print(f"Kecepatan request pada menit ke-{t_target}")
print(f"diperkirakan sebesar {tengah:.3f} ribu request/menit")
print("======================================")
