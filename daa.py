n = int(input("Masukan jumlah elemen array: "))

a = []
sum = 0

for i in range(n):
    nilai = int(input(f"Masukkan nilai ke-{i+1}: "))
    a.append(nilai)
    sum = sum + a[i]

rata_rata = sum / n

print("Jumlah: ", sum)
print("Rata-rata: ", rata_rata)