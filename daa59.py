
MIN_N = 1
MAX_N = 100

print("=== ANALISIS KOMPLEKSITAS HALAMAN 59 ===")

n = int(input(f"Masukkan nilai n ({MIN_N}-{MAX_N}): "))

if n < MIN_N or n > MAX_N:
    print(f"Nilai n harus antara {MIN_N} sampai {MAX_N}.")

else:
    operasi = 0

    # Menghitung jumlah operasi aktual
    for i in range(1, n + 1):
        for j in range(1, n + 1):
            for k in range(1, j + 1):
                operasi += 1

    # Rumus jumlah operasi
    T = n * n * (n + 1) // 2

    # Analisis Tmin, Tmax, dan Tavg
    Tmin = T
    Tmax = T
    Tavg = T

    print("\n=== HASIL PERHITUNGAN ===")
    print("Rumus: T(n) = n^2(n + 1) / 2")
    print(f"T({n}) = {n}^2({n} + 1) / 2")
    print(f"Hasil rumus T({n}) = {T}")
    print("Jumlah operasi aktual:", operasi)

    print("\n=== ANALISIS T(n) ===")

    print("\n1. Tmin (Best Case)")
    print("Rumus: Tmin(n) = n^2(n + 1) / 2")
    print(f"Tmin({n}) = {Tmin}")
    print("Kompleksitas: Theta(n^3)")

    print("\n2. Tmax (Worst Case)")
    print("Rumus: Tmax(n) = n^2(n + 1) / 2")
    print(f"Tmax({n}) = {Tmax}")
    print("Kompleksitas: Theta(n^3)")

    print("\n3. Tavg (Average Case)")
    print("Rumus: Tavg(n) = n^2(n + 1) / 2")
    print(f"Tavg({n}) = {Tavg}")
    print("Kompleksitas: Theta(n^3)")

    print("\n=== PEMBUKTIAN BIG THETA ===")
    print("T(n) = (n^3 + n^2) / 2")

    batas_bawah = n**3 / 2
    batas_atas = n**3

    print(f"Batas bawah (1/2)n^3 = {batas_bawah:.2f}")
    print(f"T({n}) = {T}")
    print(f"Batas atas n^3 = {batas_atas}")

    if batas_bawah <= T <= batas_atas:
        print("Batas terpenuhi untuk n >= 1.")
        print("Big Theta = Theta(n^3)")
    else:
        print("Batas tidak terpenuhi.")