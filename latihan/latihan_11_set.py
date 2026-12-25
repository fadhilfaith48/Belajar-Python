# Belajar Python - Set (Himpunan)

# Set menyimpan data unik (tidak ada duplikat)
angka = {1, 2, 3, 2, 1}
print("Set angka:", angka)

# Membuat set dari list untuk menghapus duplikat
daftar = ["apel", "jeruk", "apel", "mangga"]
buah_unik = set(daftar)
print("Daftar asli:", daftar)
print("Buah unik:", buah_unik)

# Menambah dan menghapus anggota
angka.add(4)
angka.remove(2)
print("Setelah diubah:", angka)

# Operasi himpunan
a = {1, 2, 3, 4}
b = {3, 4, 5, 6}

print("Gabungan (union):", a | b)
print("Irisan (intersection):", a & b)
print("Selisih (difference):", a - b)
print("Selisih simetris:", a ^ b)

# Cek keanggotaan
print("Apakah 3 ada di a?", 3 in a)
