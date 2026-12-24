# Belajar Python - Dictionary

# Dictionary menyimpan data dalam pasangan key: value
siswa = {
    "nama": "Budi",
    "umur": 20,
    "kota": "Bandung",
}

print("Data siswa:", siswa)

# Mengakses nilai
print("Nama:", siswa["nama"])

# Menambah / mengubah data
siswa["jurusan"] = "Informatika"
siswa["umur"] = 21
print("Setelah update:", siswa)

# Menghapus data
del siswa["kota"]
print("Setelah hapus kota:", siswa)

# Mengecek key
print("Apakah ada key 'nama'?", "nama" in siswa)

# Looping dictionary
print("Detail siswa:")
for key, value in siswa.items():
    print(f"- {key}: {value}")
