print("===================================")
print("       PROGRAM COIN ROW")
print("===================================")

n = int(input("Masukkan jumlah koin: "))

coin = []
for i in range(n):
    nilai = int(input(f"Masukkan nilai koin ke-{i+1}: "))
    coin.append(nilai)

F = [0] * (n + 1)

if n >= 1:
    F[1] = coin[0]

for i in range(2, n + 1):
    F[i] = max(coin[i-1] + F[i-2], F[i-1])

print("\nTabel Dynamic Programming:")
print("i  :", list(range(n + 1)))
print("F(i):", F)

hasil = []
i = n

while i >= 1:
    if i == 1:
        if F[i] > 0:
            hasil.append(coin[i-1])
        break

    if coin[i-1] + F[i-2] > F[i-1]:
        hasil.append(coin[i-1])
        i -= 2
    else:
        i -= 1

hasil.reverse()

print("\n===================================")
print("HASIL PERHITUNGAN COIN ROW")
print("===================================")
print("Nilai semua koin :", coin)
print("Koin yang diambil:", hasil)
print("Jumlah maksimum :", F[n])
print("===================================")
