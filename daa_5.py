n = int(input("Masukkan jumlah elemen: "))

data = []

for i in range(n):
    nilai = int(input(f"Masukkan elemen ke-{i+1}: "))
    data.append(nilai)

print("\nData awal:", data)

perbandingan = 0
pertukaran = 0
pass_ke = 1

for i in range(n - 1, 0, -1):

    imaks = 0

    for j in range(1, i + 1):
        perbandingan += 1

        if data[j] > data[imaks]:
            imaks = j

    temp = data[i]
    data[i] = data[imaks]
    data[imaks] = temp

    pertukaran += 1

    print(f"Pass ke-{pass_ke}: {data}")
    pass_ke += 1

print("\n=== HASIL PENGURUTAN ===") 
print("Data terurut:", data)

print("Rumus: T(n) = n(n-1)/2")

rumus_perbandingan = n * (n - 1) // 2

print("Perhitungan:",
      n, "* (", n, "- 1 ) / 2")
print("Hasil :", rumus_perbandingan)
print("Perbandingan aktual:", perbandingan)

print("\nBest Case: T(n) = n(n-1)/2")
print("Worst Case: T(n) = n(n-1)/2")
print("Kompleksitas Best Case: O(n^2)")
print("Kompleksitas Worst Case: O(n^2)")

print("Rumus: T(n) = n - 1")

rumus_pertukaran = max(0, n - 1)

print("Perhitungan:", n, "- 1")
print("Hasil :", rumus_pertukaran)
print("Jumlah pertukaran aktual:", pertukaran)

print("Jumlah elemen:", n)
print("Jumlah perbandingan:", perbandingan)
print("Jumlah pertukaran:", pertukaran)
print("Kompleksitas waktu: O(n^2)")

