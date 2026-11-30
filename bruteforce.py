print("======================================")
print("   PROGRAM BRUTE FORCE STRING MATCHING")
print("======================================")

text = input("Masukkan text: ")
pattern = input("Masukkan pattern yang dicari: ")

text = text.lower()
pattern = pattern.lower()

n = len(text)
m = len(pattern)

perbandingan = 0
ditemukan = False
posisi = -1

for i in range(n - m + 1):

    cocok = True

    print(f"\nPercobaan posisi ke-{i}")

    for j in range(m):
        perbandingan += 1

        print(f"Membandingkan text[{i + j}] = '{text[i + j]}' "
              f"dengan pattern[{j}] = '{pattern[j]}'")

        # Jika karakter tidak sama
        if text[i + j] != pattern[j]:
            cocok = False
            break

    if cocok:
        ditemukan = True
        posisi = i
        break

print("\n======================================")
print("             HASIL PENCARIAN")
print("======================================")

if ditemukan:
    print(f"Pattern '{pattern}' ditemukan!")
    print(f"Posisi ditemukan = {posisi}")
else:
    print(f"Pattern '{pattern}' tidak ditemukan!")

tn_max = (n - m + 1) * m

print("\n======================================")
print("         KOMPLEKSITAS WAKTU")
print("======================================")
print(f"Panjang text (n) = {n}")
print(f"Panjang pattern (m) = {m}")
print(f"Jumlah perbandingan aktual = {perbandingan}")
print(f"T(n) maksimum = ({n} - {m} + 1) x {m}")
print(f"T(n) maksimum = {tn_max}")
print("Worst Case = O(n x m)")
print("Jika panjang pattern mendekati n: O(n^2)")