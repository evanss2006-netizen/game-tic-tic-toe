data = input('ketik mulai : ')
print()
print('PEMBUAT')
print()
print("NAMA :EVANS DEMMANONGKAN\nPRODI: SISTEM INFORMASI\nKELAS: A")
print()
print('DOSEN PENGAMPU:MUZAKI')
print()
print('pilih kolom nomor berapa yang akan anda isi')
x = '''
1  |  2  |  3
4  |  5  |  6
7  |  8  |  9
'''
print(x)

#pemain x
sejajar1_1 = 0
sejajar1_2 = 0
sejajar1_3 = 0
sejajar1_4 = 0
sejajar1_5 = 0
sejajar1_6 = 0
sejajar1_7 = 0
sejajar1_8 = 0

#pemain y
sejajar2_1 = 0
sejajar2_2 = 0
sejajar2_3 = 0
sejajar2_4 = 0
sejajar2_5 = 0
sejajar2_6 = 0
sejajar2_7 = 0
sejajar2_8 = 0

lokasi = ["1","2","3","4","5","6","7","8","9"]
total = 0

while True:

    # BAGIAN PEMAIN 99 
    print('masukkan pilihan dibawa ini')
    if total % 2 == 0:    
        data = input('pemain 1: ')
        if data not in lokasi:
            print("Lokasi tidak valid atau sudah terisi!")
            continue

        total += 1
        lokasi.remove(data)
        x = x.replace(data,"x")

        if data == '1':
            sejajar1_1 += 1; sejajar1_4 += 1; sejajar1_7 += 1
        elif data == '2':
            sejajar1_2 += 1; sejajar1_4 += 1
        elif data == '3':
            sejajar1_3 += 1; sejajar1_4 += 1; sejajar1_8 += 1
        elif data == '4':
            sejajar1_1 += 1; sejajar1_5 += 1
        elif data == '5':
            sejajar1_2 += 1; sejajar1_5 += 1; sejajar1_7 += 1; sejajar1_8 += 1
        elif data == '6':
            sejajar1_3 += 1; sejajar1_5 += 1
        elif data == '7':
            sejajar1_1 += 1; sejajar1_6 += 1; sejajar1_8 += 1
        elif data == '8':
            sejajar1_2 += 1; sejajar1_6 += 1
        elif data == '9':
            sejajar1_3 += 1; sejajar1_6 += 1; sejajar1_7 += 1

        print(x)

    # CEK PEMENANG 99
    if 3 in [sejajar1_1,sejajar1_2,sejajar1_3,sejajar1_4,
             sejajar1_5,sejajar1_6,sejajar1_7,sejajar1_8]:
        print("Pemain 1 menang!")
        break

    # SERI
    if total == 9:
        print("Hasil seri!")
        break

    # BAGIAN PEMAIN 88 
    if total % 2 == 1:    
        data = input('giliran pemain 2: ')
        if data not in lokasi:
            print("Lokasi tidak valid atau sudah terisi!")
            continue

        total += 1
        lokasi.remove(data)
        x = x.replace(data,"o")

        if data == '1':
            sejajar2_1 += 1; sejajar2_4 += 1; sejajar2_7 += 1
        elif data == '2':
            sejajar2_2 += 1; sejajar2_4 += 1
        elif data == '3':
            sejajar2_3 += 1; sejajar2_4 += 1; sejajar2_8 += 1
        elif data == '4':
            sejajar2_1 += 1; sejajar2_5 += 1
        elif data == '5':
            sejajar2_2 += 1; sejajar2_5 += 1; sejajar2_7 += 1; sejajar2_8 += 1
        elif data == '6':
            sejajar2_3 += 1; sejajar2_5 += 1
        elif data == '7':
            sejajar2_1 += 1; sejajar2_6 += 1; sejajar2_8 += 1
        elif data == '8':
            sejajar2_2 += 1; sejajar2_6 += 1
        elif data == '9':
            sejajar2_3 += 1; sejajar2_6 += 1; sejajar2_7 += 1

        print(x)

    # CEK PEMENANG 88
    if 3 in [sejajar2_1,sejajar2_2,sejajar2_3,sejajar2_4,
             sejajar2_5,sejajar2_6,sejajar2_7,sejajar2_8]:
        print("Pemain 2 menang!")
        break

    # SERI
    if total == 9:
        print("Hasil seri!")
        break
    
    
