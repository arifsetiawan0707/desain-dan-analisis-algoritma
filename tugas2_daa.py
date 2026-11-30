data = [68, 77, 59, 87, 92, 99, 43]

data.sort()

print("Data setelah diurutkan:", data)

cari = int(input("Masukkan nilai yang dicari: "))

kiri = 0
kanan = len(data) - 1
ditemukan = False

while kiri <= kanan:
    tengah = (kiri + kanan) // 2

    if data[tengah] == cari:
        ditemukan = True
        break
    elif data[tengah] < cari:
        kiri = tengah + 1
    else:
        kanan = tengah - 1

if ditemukan:
    print("Nilai", cari, "ditemukan pada indeks", tengah)
else:
    print("Nilai", cari, "tidak ditemukan")