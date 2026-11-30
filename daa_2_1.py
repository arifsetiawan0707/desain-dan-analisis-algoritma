n = int(input("Masukkan jumlah elemen: "))

array = []

for i in range(n):
    nilai = int(input(f"Masukkan elemen ke-{i+1}: "))
    array.append(nilai)

if n <= 0:
    print("Jumlah elemen harus lebih dari 0!")

else:
    maks = array[0]
    k = 1
    perbandingan = 0
    perubahan = 0

    while k < n:
        perbandingan += 1

        if array[k] > maks:
            maks = array[k]
            perubahan += 1

        k = k + 1

    print("\nIsi array:", array)
    print("Elemen terbesar:", maks)

    print("\n=== KOMPLEKSITAS WAKTU ===")

    print("Best Case:")
    print("Terjadi jika elemen pertama adalah nilai terbesar")
    print("T(n) = n - 1 =", n - 1)
    print("Kompleksitas: O(n)")

    print("\nAverage Case:")
    print("Terjadi pada kondisi rata-rata data")
    print("Jumlah perbandingan =", perbandingan)
    print("T(n) = n - 1 =", n - 1)
    print("Kompleksitas: O(n)")

    print("\nWorst Case:")
    print("Terjadi jika elemen terbesar berada di akhir")
    print("T(n) = n - 1 =", n - 1)
    print("Kompleksitas: O(n)")

    print("\nJumlah perbandingan aktual:", perbandingan)
    print("Jumlah perubahan nilai maksimum:", perubahan)
