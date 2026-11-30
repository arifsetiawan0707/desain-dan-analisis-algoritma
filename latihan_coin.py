
# SOAL 1: COIN ROW

print("===== PROGRAM COIN ROW =====")

n = int(input("Masukkan jumlah koin: "))

koin = []
for i in range(n):
    nilai = int(input(f"Masukkan nilai koin ke-{i+1}: "))
    koin.append(nilai)

F = [0] * (n + 1)

if n >= 1:
    F[1] = koin[0]

for i in range(2, n + 1):
    F[i] = max(koin[i-1] + F[i-2], F[i-1])

# Mencari koin terpilih
pilihan = []
i = n

while i >= 1:
    if i == 1:
        if F[i] > 0:
            pilihan.append(koin[0])
        break

    if koin[i-1] + F[i-2] > F[i-1]:
        pilihan.append(koin[i-1])
        i -= 2
    else:
        i -= 1

pilihan.reverse()

print("\nTabel DP:", F)
print("Koin terpilih:", pilihan)
print("Nilai maksimum:", F[n])
