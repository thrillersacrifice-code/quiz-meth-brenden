# KALKULATHOR

def tambah(angka1, angka2):
    rumus = angka1 + angka2
    print(f"hasilnya adalah {rumus}")

def kurang(angka1, angka2):
    rumus = angka1 - angka2
    print(f"hasilnya adalah {rumus}")

def kali(angka1, angka2):
    rumus = angka1 * angka2
    print(f"hasilnya adalah {rumus}")

def bagi(angka1, angka2):
    rumus = angka1 / angka2
    print(f"hasilnya adalah {rumus}")

def menu():
    print("1.tambah\n2.kurang\n3.kali\n4.bagi")

# fungsi kurang
# fungsi kali
# fungsi bagi 

while True:
    menu()
    cois = int(input("= "))
    if cois == 1:
        x = int(input("angka pertama = "))
        y = int(input("angka kedua = "))
        tambah(x, y)
    elif cois == 2:
        x = int(input("angka pertama = "))
        y = int(input("angka kedua = "))
        kurang(x, y)
    elif cois == 3:
        x = int(input("angka pertama = "))
        y = int(input("angka kedua = "))
        kali(x, y)
    elif cois == 4:
        x = int(input("angka pertama = "))
        y = int(input("angka kedua = "))
        bagi(x, y)
    elif cois == 5:
        print("Terima kasih telah menggunakan kalkulator!")
        break
    else:
        print("Pilihan tidak valid. Silakan pilih 1-5.")
