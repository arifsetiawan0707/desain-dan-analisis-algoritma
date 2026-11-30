# PROGRAM SELECTION SORT
# Menampilkan tabel iterasi dan Array A setiap proses swap

data = [89, 45, 68, 90, 29, 34, 17]

print("Array awal:", data)
print()

# Header tabel
print("Iterasi\tArray A")
print("-" * 65)

n = len(data)

# Selection Sort
for i in range(n):

    # Mencari nilai terkecil
    indeks_minimum = i

    for j in range(i + 1, n):
        if data[j] < data[indeks_minimum]:
            indeks_minimum = j

    # Melakukan swap
    data[i], data[indeks_minimum] = \
        data[indeks_minimum], data[i]

    # Menampilkan hasil setiap iterasi
    print(f"{i + 1}\t", end="")

    for angka in data:
        print(angka, end="\t")

    print()

print()
print("Array setelah diurutkan:", data)