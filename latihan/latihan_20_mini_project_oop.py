# Belajar Python - Mini Project OOP: Sistem Perpustakaan


class BukuTidakDitemukanError(Exception):
    """Dilempar saat judul buku tidak ada di perpustakaan."""


class BukuTidakTersediaError(Exception):
    """Dilempar saat buku sedang dipinjam."""


class Buku:
    def __init__(self, judul, penulis):
        self.judul = judul
        self.penulis = penulis
        self.__tersedia = True  # atribut privat

    @property
    def tersedia(self):
        return self.__tersedia

    def tandai_dipinjam(self):
        self.__tersedia = False

    def tandai_dikembalikan(self):
        self.__tersedia = True

    def __str__(self):
        status = "tersedia" if self.__tersedia else "sedang dipinjam"
        return f"{self.judul} - {self.penulis} [{status}]"


class BukuDigital(Buku):
    """Buku digital mewarisi Buku dan menambah ukuran file."""

    def __init__(self, judul, penulis, ukuran_mb):
        super().__init__(judul, penulis)
        self.ukuran_mb = ukuran_mb

    def __str__(self):
        return f"{super().__str__()} (digital, {self.ukuran_mb} MB)"


class Perpustakaan:
    def __init__(self, nama):
        self.nama = nama
        self.daftar_buku = []

    def tambah_buku(self, buku):
        self.daftar_buku.append(buku)
        print(f"Buku ditambahkan: {buku.judul}")

    def cari_buku(self, judul):
        for buku in self.daftar_buku:
            if buku.judul.lower() == judul.lower():
                return buku
        raise BukuTidakDitemukanError(f"Buku '{judul}' tidak ditemukan.")

    def pinjam_buku(self, judul):
        buku = self.cari_buku(judul)
        if not buku.tersedia:
            raise BukuTidakTersediaError(f"Buku '{buku.judul}' sedang dipinjam.")
        buku.tandai_dipinjam()
        print(f"Berhasil meminjam: {buku.judul}")

    def kembalikan_buku(self, judul):
        buku = self.cari_buku(judul)
        if buku.tersedia:
            print(f"Buku '{buku.judul}' tidak sedang dipinjam.")
            return
        buku.tandai_dikembalikan()
        print(f"Berhasil mengembalikan: {buku.judul}")

    def tampilkan_daftar(self):
        print(f"\n=== Daftar Buku {self.nama} ===")
        if not self.daftar_buku:
            print("Belum ada buku.")
            return
        for nomor, buku in enumerate(self.daftar_buku, start=1):
            print(f"{nomor}. {buku}")


def main():
    perpus = Perpustakaan("Perpustakaan Kota")

    perpus.tambah_buku(Buku("Laskar Pelangi", "Andrea Hirata"))
    perpus.tambah_buku(Buku("Bumi Manusia", "Pramoedya Ananta Toer"))
    perpus.tambah_buku(Buku("Filosofi Teras", "Henry Manampiring"))
    perpus.tambah_buku(BukuDigital("Belajar Python", "Budi Raharjo", 5.5))
    perpus.tampilkan_daftar()

    # Pinjam buku yang tersedia
    perpus.pinjam_buku("Bumi Manusia")
    perpus.tampilkan_daftar()

    # Coba pinjam buku yang sedang dipinjam dan buku yang tidak ada
    print()
    for judul in ["Bumi Manusia", "Harry Potter"]:
        try:
            perpus.pinjam_buku(judul)
        except (BukuTidakTersediaError, BukuTidakDitemukanError) as e:
            print("Error:", e)

    # Kembalikan buku (dua kali untuk melihat validasinya)
    print()
    perpus.kembalikan_buku("Bumi Manusia")
    perpus.kembalikan_buku("Bumi Manusia")
    perpus.tampilkan_daftar()


if __name__ == "__main__":
    main()
