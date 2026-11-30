print("======================================")
print("         PROGRAM BUBBLE SORT")
print("======================================")

# Input jumlah data
n = int(input("Masukkan jumlah data: "))

# Membuat array kosong
data = []

# Input setiap nilai
for i in range(n):
    nilai = int(input(f"Masukkan nilai ke-{i + 1}: "))
    data.append(nilai)

print("\nArray awal:", data)

# Variabel untuk menghitung perbandingan
perbandingan = 0

# Header tabel
print("\n==============================================")
print("Iterasi\t\tArray A")
print("==============================================")

# Proses Bubble Sort
for i in range(n - 1):

    # Perbandingan elemen yang bersebelahan
    for j in range(n - 1 - i):
        perbandingan += 1

        # Jika elemen kiri lebih besar, lakukan pertukaran
        if data[j] > data[j + 1]:
            data[j], data[j + 1] = data[j + 1], data[j]

    # Menampilkan hasil setiap iterasi
    print(f"{i + 1}\t\t", end="")

    for nilai in data:
        print(nilai, end="\t")

    print()

# Menampilkan hasil akhir
print("==============================================")
print("Array setelah diurutkan:", data)

# Menghitung T(n)
tn = n * (n - 1) // 2

# Menampilkan kompleksitas waktu
print("\n==============================================")
print("         KOMPLEKSITAS WAKTU")
print("==============================================")
print(f"Jumlah data (n) = {n}")
print(f"Jumlah perbandingan aktual = {perbandingan}")
print(f"T({n}) = {n} x ({n} - 1) / 2")
print(f"T({n}) = {tn}")
print("Kompleksitas waktu = O(n^2)")
print("Worst Case = O(n^2)")
print("Average Case = O(n^2)")
