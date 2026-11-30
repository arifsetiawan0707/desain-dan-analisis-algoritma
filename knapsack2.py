
# Program Knapsack menggunakan Algoritma Greedy

print("=== PROGRAM KNAPSACK GREEDY ===")

# Input jumlah peti kemas
n = int(input("Masukkan jumlah peti kemas: "))

# Input berat setiap peti kemas
w = []

for i in range(n):
    berat = int(input(f"Masukkan berat peti ke-{i+1}: "))
    w.append(berat)

# Input kapasitas kapal
C = int(input("Masukkan kapasitas kapal: "))

# Mengurutkan berat dari terkecil
data = sorted(enumerate(w, start=1), key=lambda x: x[1])

total_berat = 0
jumlah_peti = 0
peti_terpilih = []

print("\n=== PROSES PEMILIHAN ===")

for nomor, berat in data:
    if total_berat + berat <= C:
        total_berat += berat
        jumlah_peti += 1
        peti_terpilih.append(nomor)

        print(f"Peti {nomor} ({berat} kg) -> Dipilih")
    else:
        print(f"Peti {nomor} ({berat} kg) -> Tidak dipilih")

# Hasil akhir
print("\n=== HASIL AKHIR ===")
print("Peti yang dipilih:", peti_terpilih)
print("Jumlah peti terpilih:", jumlah_peti)
print("Total berat:", total_berat, "kg")
print("Sisa kapasitas:", C - total_berat, "kg")
