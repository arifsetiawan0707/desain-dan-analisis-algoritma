print("======================================")
print("       PROGRAM SELECTION SORT")
print("======================================")

n = int(input("Masukkan jumlah data: "))

data = []

for i in range(n):
    nilai = int(input(f"Masukkan nilai ke-{i + 1}: "))
    data.append(nilai)

print("\nArray awal:", data)

perbandingan = 0

print("\n==============================================")
print("Iterasi\t\tArray A")
print("==============================================")

for i in range(n - 1):

    indeks_minimum = i

    for j in range(i + 1, n):
        perbandingan += 1

        if data[j] < data[indeks_minimum]:
            indeks_minimum = j

    data[i], data[indeks_minimum] = \
        data[indeks_minimum], data[i]
    
    print(f"{i + 1}\t\t", end="")

    for nilai in data:
        print(nilai, end="\t")

    print()

print("==============================================")
print("Array setelah diurutkan:", data)

tn = n * (n - 1) // 2

print("\n==============================================")
print("         KOMPLEKSITAS WAKTU")
print("==============================================")
print(f"Jumlah data (n) = {n}")
print(f"Jumlah perbandingan aktual = {perbandingan}")
print(f"T({n}) = {n} x ({n} - 1) / 2")
print(f"T({n}) = {tn}")
print("Kompleksitas waktu = O(n^2)")
print("Best Case    = O(n^2)")
print("Average Case = O(n^2)")
print("Worst Case   = O(n^2)")