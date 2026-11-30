
# KASUS 3: KNAPSACK 0/1
# DYNAMIC PROGRAMMING

print("================================")
print("       PROGRAM KNAPSACK 0/1")
print("================================")

# Input jumlah barang
n = int(input("Masukkan jumlah barang: "))

berat = []
nilai = []

# Input berat dan keuntungan barang
for i in range(n):
    print(f"\nBarang ke-{i+1}")

    w = int(input("Masukkan berat barang: "))
    v = int(input("Masukkan nilai keuntungan: "))

    berat.append(w)
    nilai.append(v)

# Input kapasitas tas
W = int(input("\nMasukkan kapasitas tas: "))

# Validasi data
if n <= 0 or W < 0 or any(w <= 0 for w in berat) or any(v < 0 for v in nilai):
    print("Input tidak valid!")

else:
    # Membuat tabel Dynamic Programming
    dp = [[0] * (W + 1) for _ in range(n + 1)]

    # Proses Dynamic Programming
    for i in range(1, n + 1):
        for j in range(W + 1):

            if berat[i-1] <= j:
                dp[i][j] = max(
                    dp[i-1][j],
                    nilai[i-1] + dp[i-1][j-berat[i-1]]
                )
            else:
                dp[i][j] = dp[i-1][j]

    # Mencari barang yang dipilih
    barang_dipilih = []
    j = W

    for i in range(n, 0, -1):
        if dp[i][j] != dp[i-1][j]:
            barang_dipilih.append(i)
            j -= berat[i-1]

    barang_dipilih.reverse()

    # Menghitung total berat dan keuntungan
    total_berat = sum(berat[i-1] for i in barang_dipilih)
    total_nilai = sum(nilai[i-1] for i in barang_dipilih)

    # Menampilkan tabel DP
    print("\n================================")
    print("       TABEL DYNAMIC PROGRAMMING")
    print("================================")

    print("Kapasitas:", list(range(W + 1)))

    for i in range(n + 1):
        print(f"Barang {i}:", dp[i])

    # Menampilkan hasil
    print("\n================================")
    print("          HASIL KNAPSACK")
    print("================================")

    print("Jumlah barang:", n)
    print("Berat barang:", berat)
    print("Nilai barang:", nilai)
    print("Kapasitas tas:", W)

    print("Barang terpilih:", barang_dipilih)
    print("Total berat:", total_berat)
    print("Total keuntungan:", total_nilai)

    print("================================")
