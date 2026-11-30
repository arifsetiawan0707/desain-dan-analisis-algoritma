
# KASUS 2: PENUKARAN KOIN
# DYNAMIC PROGRAMMING DAN GREEDY

print("================================")
print("       PROGRAM PENUKARAN KOIN")
print("================================")

# Input jumlah jenis koin
jumlah = int(input("Masukkan jumlah jenis koin: "))

# Input nilai setiap koin
koin = []

for i in range(jumlah):
    nilai = int(input(f"Masukkan nilai koin ke-{i+1}: "))
    koin.append(nilai)

# Input nilai target
target = int(input("\nMasukkan nilai target penukaran: "))

# Validasi input
if jumlah <= 0 or target < 0 or any(c <= 0 for c in koin):
    print("Input tidak valid!")

else:
    # DYNAMIC PROGRAMMING
    F = [float('inf')] * (target + 1)
    F[0] = 0

    for i in range(1, target + 1):
        for c in koin:
            if c <= i:
                F[i] = min(F[i], F[i-c] + 1)

    # Mencari koin yang digunakan
    pilihan = []
    sisa = target

    if F[target] != float('inf'):
        while sisa > 0:
            for c in koin:
                if c <= sisa and F[sisa] == F[sisa-c] + 1:
                    pilihan.append(c)
                    sisa -= c
                    break

    # ALGORITMA GREEDY
    greedy = []
    sisa_greedy = target

    for c in sorted(koin, reverse=True):
        while sisa_greedy >= c:
            greedy.append(c)
            sisa_greedy -= c

    # MENAMPILKAN HASIL
    print("\n================================")
    print("       HASIL PERHITUNGAN")
    print("================================")

    print("Jenis koin:", koin)
    print("Target:", target)

    print("\n--- DYNAMIC PROGRAMMING ---")
    print("Tabel F(n):", F)

    if F[target] == float('inf'):
        print("Target tidak dapat ditukarkan.")
    else:
        print("Koin terpilih:", pilihan)
        print("Jumlah minimum:", len(pilihan))

    print("\n--- ALGORITMA GREEDY ---")

    if sisa_greedy == 0:
        print("Koin terpilih:", greedy)
        print("Jumlah koin:", len(greedy))
    else:
        print("Target tidak dapat ditukarkan dengan Greedy.")

    print("================================")
