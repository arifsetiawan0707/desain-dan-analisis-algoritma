print("======================================")
print("       PROGRAM SEQUENTIAL SEARCH")
print("======================================")

n = int(input("Masukkan jumlah data: "))

data = []

for i in range(n):
    nilai = int(input(f"Masukkan nilai ke-{i + 1}: "))
    data.append(nilai)

print("\nData yang tersedia:", data)

cari = int(input("\nMasukkan nilai yang ingin dicari: "))

perbandingan = 0
ditemukan = False
posisi = -1

for i in range(n):
    perbandingan += 1

    print(f"Membandingkan {cari} dengan data[{i}] = {data[i]}")

    if data[i] == cari:
        ditemukan = True
        posisi = i
        break

print("\n======================================")
print("          HASIL PENCARIAN")
print("======================================")

if ditemukan:
    print(f"Data {cari} ditemukan!")
    print(f"Posisi array = {posisi}")
    print(f"Urutan ke = {posisi + 1}")
else:
    print(f"Data {cari} tidak ditemukan!")

print("\n======================================")
print("         KOMPLEKSITAS WAKTU")
print("======================================")
print(f"Jumlah data (n) = {n}")
print(f"Jumlah perbandingan aktual = {perbandingan}")
print(f"T(n) aktual = {perbandingan}")

print("\nBest Case    = O(1)")
print("Average Case = O(n)")
print("Worst Case   = O(n)")