
MIN_N = 1
MAX_N = 100

n = int(input(f"Masukkan nilai n ({MIN_N}-{MAX_N}): "))

if n < MIN_N or n > MAX_N:
    print(f"Nilai n harus antara {MIN_N} sampai {MAX_N}.")

else:
    operasi = 0

    for i in range(1, n + 1):
        for j in range(1, i + 1):
            for k in range(j, n + 1):
                operasi += 1

    T = n * (n + 1) * (2 * n + 1) // 6

    print("\n=== HASIL PERHITUNGAN ===")
    print("Rumus: T(n) = n² + (n-1)² + ... + 1")
    print(f"Perhitungan: T({n}) = {T}")
    print("Jumlah operasi aktual:", operasi)

    print("\n=== PEMBUKTIAN KOMPLEKSITAS ===")
    print("Rumus umum: T(n) = n(n+1)(2n+1) / 6")
    print(f"T({n}) = {n}({n}+1)(2*{n}+1) / 6")
    print(f"T({n}) = {T}")

    print("\nBatas atas:")
    print("T(n) <= n³")
    print(f"{T} <= {n**3}")
    print("O(n³)")

    print("\nBatas bawah:")
    print("T(n) >= (1/3)n³ untuk n >= 1")
    print(f"{T} >= {n**3 / 3:.2f}")
    print("Omega(n³)")

    print("\nKesimpulan:")
    print("O(n³), Omega(n³), dan Theta(n³)")
    print("Kompleksitas waktu: Theta(n³)")
