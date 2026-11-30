data = [68, 77, 59, 87, 92, 99, 43]

maks = data[0]

for i in range(1, len(data)):
    if data[i] > maks:
        maks = data[i]

print("Data:", data)
print("Elemen terbesar:", maks)