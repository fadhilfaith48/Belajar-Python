# Belajar Python - List dan Tuple

# List: kumpulan data yang bisa diubah (mutable)
buah = ["apel", "jeruk", "mangga"]
print("Daftar buah:", buah)

# Akses elemen (index mulai dari 0)
print("Buah pertama:", buah[0])

# Menambah elemen
buah.append("pisang")
print("Setelah append:", buah)

# Mengubah elemen
buah[1] = "anggur"
print("Setelah diubah:", buah)

# Menghapus elemen
buah.remove("mangga")
print("Setelah remove:", buah)

# Looping list
print("Daftar buah:")
for item in buah:
    print("-", item)

# Tuple: kumpulan data yang tidak bisa diubah (immutable)
koordinat = (10, 20)
print("Koordinat:", koordinat)
print("X:", koordinat[0], "Y:", koordinat[1])
