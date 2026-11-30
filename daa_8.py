print("=== CONTOH 8: T(n) = 3n + 2 ===")

n = int(input("Masukkan nilai n (minimal 1): "))

if n < 1:
    print("n harus minimal 1.")
else:
    T = 3 * n + 2
    C = 5
    batas = C * n

    print("\nRumus: T(n) = 3n + 2")
    print(f"Perhitungan: T({n}) = 3({n}) + 2")
    print(f"Hasil: T({n}) = {T}")

    print("\nPembuktian Big-O:")
    print("T(n) <= 5n")
    print(f"Perhitungan batas: 5({n}) = {batas}")
    print(f"Hasil batas atas: {batas}")
    print(f"Apakah {T} <= {batas}? {T <= batas}")

    print("\nKonstanta C = 5")
    print("n0 = 1")
    print("Kesimpulan: T(n) = O(n)")
