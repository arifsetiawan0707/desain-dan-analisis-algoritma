
def linear_search(data, target):
    jumlah_perbandingan = 0

    for i in range(len(data)):
        jumlah_perbandingan += 1

        if data[i] == target:
            return i, jumlah_perbandingan

    return -1, jumlah_perbandingan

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

hasil, perbandingan_linear = linear_search(data, target)

teks = "algoritma dan analisis algoritma"
pattern = "algoritma"

posisi, perbandingan_string = naive_string_matching(teks, pattern)

print("========================================")
print("           LINEAR SEARCH")
print("========================================")

print("Data:", data)
print("Target:", target)

if hasil != -1:
    print("Target ditemukan pada indeks:", hasil)
else:
    print("Target tidak ditemukan")

print("Jumlah perbandingan:", perbandingan_linear)


print("\n========================================")
print("       NAIVE STRING MATCHING")
print("========================================")

print("Teks:", teks)
print("Pattern:", pattern)
print("Posisi kemunculan pattern:", posisi)
print("Jumlah perbandingan karakter:", perbandingan_string)

print("\n========================================")
print("        KOMPLEKSITAS ALGORITMA")
print("========================================")

print("Linear Search:")
print("Best Case    : O(1)")
print("Average Case : O(n)")
print("Worst Case   : O(n)")
print("Space        : O(1)")

print("\nNaive String Matching:")
print("Worst Case   : O(n x m)")
print("Space        : O(k)")