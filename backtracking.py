n = int(input("Masukkan jumlah elemen: "))

A = []
for i in range(n):
    angka = int(input(f"Masukkan elemen ke-{i+1}: "))
    A.append(angka)

target = int(input("Masukkan nilai target: "))

hasil = []

print("\nPohon Ruang Backtracking:")
print("")

def backtracking(index, jumlah, pilihan, prefix=""):
    # Jika jumlah sama dengan target
    if jumlah == target:
        print(prefix + f"-> {pilihan} = {jumlah} [SOLUSI]")
        hasil.append(pilihan.copy())
        return

    # Jika jumlah melebihi target, cabang dihentikan
    if jumlah > target:
        print(prefix + f"-> {pilihan} = {jumlah} [DIPANGKAS]")
        return

    if index == n:
        print(prefix + f"-> {pilihan} = {jumlah} [SELESAI]")
        return

    print(prefix + f"Ambil {A[index]}")
    pilihan.append(A[index])

    backtracking(
        index + 1,
        jumlah + A[index],
        pilihan,
        prefix + "    "
    )
    pilihan.pop()

    print(prefix + f"Tidak ambil {A[index]}")

    backtracking(
        index + 1,
        jumlah,
        pilihan,
        prefix + "    "
    )
backtracking(0, 0, [])
print("\nHasil Pencarian:")
if hasil:
    for i, solusi in enumerate(hasil, start=1):
        print(f"Solusi {i}: {solusi} = {sum(solusi)}")
else:
    print("Tidak ditemukan subset yang sesuai.")
print("\nJumlah solusi ditemukan:", len(hasil))
