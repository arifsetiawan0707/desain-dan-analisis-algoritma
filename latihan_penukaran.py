
# SOAL 2: COIN CHANGE

print("===== PROGRAM COIN CHANGE =====")

jumlah = int(input("Masukkan jumlah jenis koin: "))

koin = []
for i in range(jumlah):
    nilai = int(input(f"Masukkan nilai koin ke-{i+1}: "))
    koin.append(nilai)

n = int(input("Masukkan nilai target: "))

if any(c <= 0 for c in koin) or n < 0:
    print("Input harus menggunakan koin positif dan target tidak negatif.")

else:
    F = [float('inf')] * (n + 1)
    F[0] = 0

    for i in range(1, n + 1):
        for c in koin:
            if c <= i:
                F[i] = min(F[i], F[i-c] + 1)

    # Penelusuran hasil DP
    pilihan = []
    sisa = n

    while sisa > 0:
        for c in koin:
            if c <= sisa and F[sisa] == F[sisa-c] + 1:
                pilihan.append(c)
                sisa -= c
                break

    # Perhitungan Greedy
    greedy = []
    sisa = n

    for c in sorted(koin, reverse=True):
        while sisa >= c:
            greedy.append(c)
            sisa -= c

    print("\nTabel DP:", F)

    if F[n] == float('inf'):
        print("Target tidak dapat ditukarkan.")
    else:
        print("Hasil DP:", pilihan)
        print("Jumlah minimum:", len(pilihan))

    if sisa == 0:
        print("Hasil Greedy:", greedy)
        print("Jumlah koin Greedy:", len(greedy))
    else:
        print("Greedy tidak dapat menukarkan target.")
