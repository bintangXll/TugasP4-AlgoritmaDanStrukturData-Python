# Input
total_hari = int(input("Masukkan jumlah hari: "))

# Hitung tahun
tahun = total_hari // 365
sisa_hari_setelah_tahun = total_hari % 365

# Hitung bulan dari sisa hari
bulan = sisa_hari_setelah_tahun // 30
hari = sisa_hari_setelah_tahun % 30

# hasil
print(f"Hasil: {tahun} Tahun, {bulan} Bulan, {hari} Hari")