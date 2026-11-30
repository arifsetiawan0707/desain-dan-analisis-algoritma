data = [68, 77, 59, 87, 92, 99, 43]

total = 0

for nilai in data:
    total = total + nilai

rata_rata = total / len(data)

print("Data :", data)
print("Jumlah data :", len(data))
print("Total nilai :", total)
print("Rata-rata :", rata_rata)