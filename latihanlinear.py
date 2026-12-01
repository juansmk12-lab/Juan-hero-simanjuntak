# fungsi
huruf = input("masukkan huruf:")
def linear_search(daftar_data, target):
    panjang_data = len(daftar_data)

    for index in range(panjang_data):
        if daftar_data[index] == target:
            return index
    return print("data tidak ada")

antrian = ["a","b","c","d","e"]  
posisi = linear_search(antrian, huruf)
print("posisi index ke -", posisi) 