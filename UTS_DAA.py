
def linear_search(data, target):
    for i in range(len(data)):
        if data[i] == target:
            return i
    return -1

def naive_string_matching(teks, pattern):
    posisi = []
    jumlah_perbandingan = 0

    for i in range(len(teks) - len(pattern) + 1):
        cocok = True

        for j in range(len(pattern)):
            jumlah_perbandingan += 1

            if teks[i + j] != pattern[j]:
                cocok = False
                break

        if cocok:
            posisi.append(i)

    return posisi, jumlah_perbandingan


data = [15, 8, 23, 4, 16, 42, 10]
target = 42

hasil = linear_search(data, target)

teks = "algoritma dan analisis algoritma"
pattern = "algoritma"

posisi, jumlah_perbandingan = naive_string_matching(teks, pattern)

print("=== LINEAR SEARCH ===")
print("Data:", data)
print("Target:", target)

if hasil != -1:
    print("Target ditemukan pada indeks:", hasil)
else:
    print("Target tidak ditemukan")


print("\n=== NAIVE STRING MATCHING ===")
print("Teks:", teks)
print("Pattern:", pattern)
print("Posisi kemunculan pattern:", posisi)
print("Jumlah perbandingan karakter:", jumlah_perbandingan)