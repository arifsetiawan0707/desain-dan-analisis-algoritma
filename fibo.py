n = int(input("Masukkan jumlah bilangan Fibonacci: "))

if n <= 0:
    print("n harus lebih dari 0")
else:
    a = 0
    b = 1
    jumlah_operasi = 0

    print("\n=== BILANGAN FIBONACCI ===")

    for i in range(n):
        print(f"F({i}) = {a}")
        c = a + b
        jumlah_operasi += 1
        a = b
        b = c

    print("\n=== ANALISIS KOMPLEKSITAS WAKTU ===")
    print(f"Nilai n = {n}")
    print(f"Jumlah perulangan = {n}")
    print(f"Jumlah operasi penjumlahan = {jumlah_operasi}")

    print("\n=== BEST CASE ===")
    print("Tmin(n) = 1 + 4n")
    print(f"Tmin({n}) = 1 + 4*{n} = {1 + 4*n}")
    print("O(n) = O(n)")

    print("\n=== AVERAGE CASE ===")
    print("Tavg(n) = 1 + 4n")
    print(f"Tavg({n}) = 1 + 4*{n} = {1 + 4*n}")
    print("Theta(n) = Θ(n)")

    print("\n=== WORST CASE ===")
    print("Tmax(n) = 1 + 4n")
    print(f"Tmax({n}) = 1 + 4*{n} = {1 + 4*n}")
    print("Omega(n) = Ω(n)")
    print("Kompleksitas waktu = O(n)")