import math

n = int(input("Masukkan jumlah elemen: "))

data = []

for i in range(n):
    nilai = int(input(f"Masukkan elemen ke-{i+1}: "))
    data.append(nilai)

data.sort()

print("\nData setelah diurutkan:", data)

x = int(input("Masukkan nilai yang dicari: "))

low = 0
high = n - 1
perbandingan = 0
ketemu = False

print("\n=== PROSES BINARY SEARCH ===")

while low <= high:
    mid = (low + high) // 2

    perbandingan += 1

    print(f"\nRumus mid = (low + high) // 2")
    print(f"mid = ({low} + {high}) // 2 = {mid}")
    print("Nilai tengah:", data[mid])

    if data[mid] == x:
        ketemu = True
        print("Nilai ditemukan!")
        print("Posisi data:", mid + 1)
        break

    elif data[mid] < x:
        print("Nilai tengah lebih kecil.")
        print("Pencarian dilanjutkan ke kanan.")
        low = mid + 1

    else:
        print("Nilai tengah lebih besar.")
        print("Pencarian dilanjutkan ke kiri.")
        high = mid - 1

if ketemu:
    print("\nHasil: Data ditemukan.")
else:
    print("\nHasil: Data tidak ditemukan.")

print("Jumlah perbandingan:", perbandingan)

print("\n=== ANALISIS KOMPLEKSITAS ===")

print("\nBest Case:")
print("Tmin(n) = 1")
print("Big-O = O(1)")

print("\nWorst Case:")
print("Tmax(n) <= ceil(log2(n + 1))")
print("Big-O = O(log n)")

if n > 0:
    worst_case = math.ceil(math.log2(n + 1))
    print("Batas perbandingan terburuk untuk n =", n, ":", worst_case)
