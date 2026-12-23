# Belajar Python - String

teks = "  Belajar Python itu Seru!  "

# Panjang string
print("Teks asli:", repr(teks))
print("Panjang:", len(teks))

# Membersihkan spasi di awal/akhir
rapi = teks.strip()
print("Setelah strip:", repr(rapi))

# Ubah huruf
print("Upper:", rapi.upper())
print("Lower:", rapi.lower())

# Mengganti kata
print("Replace:", rapi.replace("Seru", "Menyenangkan"))

# Indexing dan slicing
print("Huruf pertama:", rapi[0])
print("Kata pertama (slicing):", rapi[0:7])

# Split dan join
kata = rapi.split()  # memecah berdasarkan spasi
print("Hasil split:", kata)
print("Gabung lagi:", "-".join(kata))

# Cek isi string
print("Apakah ada kata 'Python'?", "Python" in rapi)
