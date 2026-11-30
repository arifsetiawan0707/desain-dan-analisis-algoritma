print("=== CONTOH 7: T(n) = 2n^2 + 6n + 1 ===")

n = int(input("Masukkan nilai n (minimal 1): "))

if n < 1:
    print("n harus minimal 1.")
else:
    T = 2 * n**2 + 6 * n + 1
    C = 9
    batas = C * n**2

    print("\nRumus: T(n) = 2n^2 + 6n + 1")
    print(
        f"Perhitungan: T({n}) = "
        f"2({n})^2 + 6({n}) + 1"
    )
    print(f"Hasil: T({n}) = {T}")

    print("\nPembuktian Big-O:")
    print("T(n) <= 9n^2")
    print(
        f"Perhitungan batas: 9({n})^2 = {batas}"
    )
    print(f"Hasil batas atas: {batas}")
    print(f"Apakah {T} <= {batas}? {T <= batas}")

    print("\nKonstanta C = 9")
    print("n0 = 1")
    print("Kesimpulan: T(n) = O(n^2)")
