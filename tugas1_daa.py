a = int(input("masukkan nilai basis : "))
b = int(input("masukkan nilai eksponen : "))

def pangkat(a, b):
    hasil = 1
    for i in range(0, b):
        hasil = a * hasil 
    return hasil
print("Hasil dari",a,"pangkat",b, "adalah : ",(pangkat(a,b)))