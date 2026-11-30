print("==============================================")
print("   PROGRAM BRUTE FORCE STRING MATCHING")
print("==============================================")

text = input("Masukkan teks: ")
pattern = input("Masukkan pattern yang dicari: ")

text = text.upper()
pattern = pattern.upper()

n = len(text)
m = len(pattern)

perbandingan = 0

ditemukan = False
posisi = -1

print("\n==============================================")
print("        PROSES PENCARIAN PATTERN")
print("==============================================")

for i in range(n - m + 1):

    cocok = True

    print(f"\nPosisi ke-{i + 1}")

    for j in range(m):

        perbandingan += 1

        print(
            f"Perbandingan ke-{perbandingan}: "
            f"{text[i + j]} dengan {pattern[j]}"
        )

        if text[i + j] != pattern[j]:
            cocok = False
            print("Tidak cocok!")
            break
        else:
            print("Cocok!")

    if cocok:
        ditemukan = True
        posisi = i
        break

print("\n==============================================")
print("             HASIL PENCARIAN")
print("==============================================")

if ditemukan:
    print(f"Pattern '{pattern}' ditemukan!")
    print(f"Posisi ditemukan = {posisi}")
    print(f"Urutan karakter ke = {posisi + 1}")
else:
    print(f"Pattern '{pattern}' tidak ditemukan.")

jumlah_posisi = n - m + 1

print("\n==============================================")
print("          KOMPLEKSITAS WAKTU")
print("==============================================")

print(f"Panjang teks (n) = {n}")
print(f"Panjang pattern (m) = {m}")
print(f"Jumlah posisi yang diperiksa = {jumlah_posisi}")
print(f"Jumlah perbandingan aktual = {perbandingan}")

tn_maksimum = jumlah_posisi * m

print(f"\nT(n) maksimum = (n - m + 1) x m")
print(f"T(n) maksimum = ({n} - {m} + 1) x {m}")
print(f"T(n) maksimum = {tn_maksimum}")

print("\nWorst Case = O(n x m)")
print("Jika m mendekati n, maka kompleksitas dapat menjadi O(n^2)")