# Belajar Python - Fungsi


def sapa(nama):
    """Menampilkan sapaan."""
    print("Halo,", nama)


def luas_persegi_panjang(panjang, lebar):
    """Mengembalikan luas persegi panjang."""
    return panjang * lebar


def kategori_nilai(nilai):
    """Menentukan kategori berdasarkan nilai."""
    if nilai >= 75:
        return "Lulus"
    return "Tidak lulus"


# Memanggil fungsi
sapa("Budi")

luas = luas_persegi_panjang(5, 3)
print("Luas persegi panjang:", luas)

print("Kategori nilai 80:", kategori_nilai(80))
print("Kategori nilai 60:", kategori_nilai(60))
