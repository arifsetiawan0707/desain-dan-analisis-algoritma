n = int(input("Masukkan jumlah elemen: "))

data = []

for i in range(n):
    nilai = int(input(f"Masukkan elemen ke-{i+1}: "))
    data.append(nilai)

x = int(input("Masukkan nilai yang dicari: "))

k = 0
perbandingan = 0
ketemu = False

while k < n and not ketemu:
    perbandingan += 1

    if data[k] == x:
        ketemu = True
    else:
        k += 1

if ketemu:
    print("Data ditemukan pada posisi:", k + 1)
else:
    print("Data tidak ditemukan.")

print("Jumlah perbandingan:", perbandingan)

print("\nBest Case: T(n) = 1")
print("Worst Case: T(n) = n")
print("Kompleksitas: O(n)")

print("\n=== ANALISIS KOMPLEKSITAS ===")

print("Best Case:")
print("Rumus: Tmin(n) = 1")
print("Hasil: Tmin(n) = 1 perbandingan")
print("Kompleksitas: O(1)")

print("\nWorst Case:")
print("Rumus: Tmax(n) = n")
print(f"Perhitungan: Tmax({n}) = {n}")
print(f"Hasil: Tmax({n}) = {n} perbandingan")
print("Kompleksitas: O(n)")

print("\nAverage Case:")
print("Rumus: Tavg(n) = (n + 1) / 2")
print(f"Perhitungan: Tavg({n}) = ({n} + 1) / 2")
print(f"Hasil: Tavg({n}) = {(n + 1) / 2:g} perbandingan")
