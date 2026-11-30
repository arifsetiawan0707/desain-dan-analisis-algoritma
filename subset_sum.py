print("================================")
print("       PROGRAM SUBSET SUM")
print("================================")

n = int(input("Masukkan jumlah elemen: "))

A = []
for i in range(n):
    nilai = int(input(f"Masukkan elemen ke-{i+1}: "))
    A.append(nilai)

target = int(input("Masukkan target: "))

hasil = []
cabang_dipangkas = []

# Fungsi pencarian dan pohon ruang keadaan
def subset_sum(index, jumlah, pilihan, level):

    indent = "   " * level

    if jumlah == target:
        print(indent + f"--> {pilihan} = {jumlah} [SOLUSI]")
        hasil.append(pilihan.copy())
        return

    if jumlah > target:
        print(indent + f"--> {pilihan} = {jumlah} [DIPANGKAS]")
        cabang_dipangkas.append(pilihan.copy())
        return

    if index == n:
        print(indent + f"--> {pilihan} = {jumlah} [SELESAI]")
        return

    print(indent + f"Ambil {A[index]}")
    pilihan.append(A[index])

    subset_sum(
        index + 1,
        jumlah + A[index],
        pilihan,
        level + 1
    )

    pilihan.pop()
    print(indent + f"Tidak ambil {A[index]}")

    subset_sum(
        index + 1,
        jumlah,
        pilihan,
        level + 1
    )

print("\n===== POHON RUANG KEADAAN =====")

subset_sum(0, 0, [], 0)
print("\n===== HASIL SUBSET SUM =====")
print("Data:", A)
print("Target:", target)
print("\nKombinasi yang ditemukan:")
for kombinasi in hasil:
    print(kombinasi, "=", sum(kombinasi))

print("\nJumlah solusi:", len(hasil))
print("Jumlah cabang dipangkas:", len(cabang_dipangkas))
