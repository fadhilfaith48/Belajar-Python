# Belajar Python - Polymorphism dan Dunder Method


class Buku:
    def __init__(self, judul, penulis, halaman):
        self.judul = judul
        self.penulis = penulis
        self.halaman = halaman

    def __str__(self):
        return f"'{self.judul}' oleh {self.penulis}"

    def __repr__(self):
        return f"Buku({self.judul!r}, {self.penulis!r}, {self.halaman})"

    def __len__(self):
        return self.halaman

    def __eq__(self, lain):
        if not isinstance(lain, Buku):
            return NotImplemented
        return self.judul.lower() == lain.judul.lower()


class BukuDigital(Buku):
    def __init__(self, judul, penulis, halaman, ukuran_mb):
        super().__init__(judul, penulis, halaman)
        self.ukuran_mb = ukuran_mb

    def __str__(self):
        # Override __str__: pakai milik induk lalu tambah info digital
        return f"{super().__str__()} (digital, {self.ukuran_mb} MB)"


# Polymorphism: fungsi yang sama bekerja untuk object berbeda
def tampilkan_info(item):
    print(f"Info: {item} | {len(item)} halaman")


buku1 = Buku("Laskar Pelangi", "Andrea Hirata", 529)
buku2 = Buku("laskar pelangi", "Andrea Hirata", 529)
buku_digital = BukuDigital("Filosofi Teras", "Henry Manampiring", 320, 2.5)

tampilkan_info(buku1)
tampilkan_info(buku_digital)

print()
print("repr buku1:", repr(buku1))
print("buku1 == buku2 (judul sama, huruf besar/kecil diabaikan)?", buku1 == buku2)
print("buku1 == buku_digital?", buku1 == buku_digital)
print("buku1 == 'Laskar Pelangi' (string)?", buku1 == "Laskar Pelangi")
