x = int(input("Masukkan nilai x: "))
n = int(input("Masukkan n (pangkat 2, misalnya 8): "))

if n < 1 or (n & (n - 1)) != 0:
    print("n harus berupa pangkat dua positif.")
else:
    j = n
    jumlah_operasi = 0

    while j >= 1:
        print(f"\nj = {j}")

        for i in range(1, j + 1):
            x = x * i
            jumlah_operasi += 1

        j = j // 2

    print("\nHasil perkalian:", x)
    print("Jumlah operasi perkalian:", jumlah_operasi)

    print("Rumus untuk n pangkat dua: T(n) = 2n - 1")
    print("Kompleksitas waktu: O(n)")
    
print("\n=== ANALISIS KOMPLEKSITAS ===")

hasil_rumus = 2 * n - 1

print("Rumus: T(n) = n + n/2 + n/4 + ... + 1")
print("Untuk n pangkat dua: T(n) = 2n - 1")
print(
    f"Perhitungan: T({n}) = 2 * {n} - 1"
)
print(f"Hasil rumus: T({n}) = {hasil_rumus}")
print(f"Operasi aktual: {jumlah_operasi}")
print("Kompleksitas: O(n)")

