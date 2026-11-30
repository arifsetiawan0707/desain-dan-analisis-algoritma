
print("=== ANALISIS T(n) MATRIKS ===")
print("Analisis Tmin, Tmax, dan Tavg")

MIN_N = 1
MAX_N = 100

n = int(input(f"Masukkan ukuran matriks n ({MIN_N}-{MAX_N}): "))

if n < MIN_N or n > MAX_N:
    print(f"Nilai n harus antara {MIN_N} sampai {MAX_N}.")

else:
    A = []
    B = []

    # Input matriks A
    print("\nMasukkan elemen matriks A:")
    for i in range(n):
        baris = []
        for j in range(n):
            nilai = int(input(f"A[{i+1}][{j+1}]: "))
            baris.append(nilai)
        A.append(baris)

    # Input matriks B
    print("\nMasukkan elemen matriks B:")
    for i in range(n):
        baris = []
        for j in range(n):
            nilai = int(input(f"B[{i+1}][{j+1}]: "))
            baris.append(nilai)
        B.append(baris)

    # Membandingkan matriks
    perbandingan = 0
    sama = True

    for i in range(n):
        for j in range(n):
            perbandingan += 1

            if A[i][j] != B[i][j]:
                sama = False
                break

        if not sama:
            break

    # Analisis Tmin, Tmax, dan Tavg
    Tmin = 1
    Tmax = n * n
    Tavg = (Tmin + Tmax) / 2

    print("\n=== HASIL PERBANDINGAN ===")
    print("Matriks A:", A)
    print("Matriks B:", B)

    if sama:
        print("Hasil: Kedua matriks SAMA")
    else:
        print("Hasil: Kedua matriks BERBEDA")

    print("Jumlah perbandingan aktual:", perbandingan)

    print("\n=== ANALISIS T(n) ===")

    print("\n1. Tmin (Best Case)")
    print("Rumus: Tmin(n) = 1")
    print(f"Tmin({n}) = 1")
    print("Kompleksitas: O(1)")

    print("\n2. Tmax (Worst Case)")
    print("Rumus: Tmax(n) = n^2")
    print(f"Tmax({n}) = {n}^2 = {Tmax}")
    print("Kompleksitas: O(n^2)")

    print("\n3. Tavg (Average Case)")
    print("Asumsi: posisi pertama yang berbeda")
    print("memiliki peluang yang sama.")
    print("Rumus: Tavg(n) = (1 + n^2) / 2")
    print(f"Tavg({n}) = (1 + {n}^2) / 2")
    print(f"Tavg({n}) = {Tavg:.2f}")
    print("Kompleksitas: Theta(n^2)")

    print("\n=== KESIMPULAN ===")
    print(f"Tmin = {Tmin}")
    print(f"Tmax = {Tmax}")
    print(f"Tavg = {Tavg:.2f}")
    print("Best Case  : O(1)")
    print("Worst Case : O(n^2)")
    print("Average    : Theta(n^2)")
