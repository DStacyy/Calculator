print ("=== Calculator Python ===") 

a = input ("Masukkan Angka Pertama: ")
b = input ("Masukkan Angka Kedua: ")

print ("Angka Pertama: ", a)
print ("Angka Kedua: ", b)

#convert string ke angka desimal

angka1 = float(a)
angka2 = float(b)

print("n\Pilih Operasi: ")
print("1. Tambah")
print("2. Kurang")
print("3. Kali")
print("4. Bagi")

operasi = input ("Masukkan pilihan 1-4: ")

if operasi == '1':
    hasil = angka1 + angka2
    simbol = "+"
elif operasi == '2':
    hasil = angka1 - angka2
    simbol = "-"
elif operasi == '3':
    hasil = angka1 * angka2
    simbol = "*"   
elif operasi == '4':
    #Cek agar tidak dibagi dengan nol
    if angka2 != 0:
        hasil = angka1 / angka2
        simbol = "/"
    else:
        hasil = "Error, tidak bisa dibagi dengan nol"
        simbol = "/"

print(f"\nHasil: {angka1} {simbol} {angka2} = {hasil}")
