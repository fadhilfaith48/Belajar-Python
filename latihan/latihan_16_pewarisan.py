# Belajar Python - Pewarisan (Inheritance)


class Hewan:
    """Class induk (parent) untuk semua hewan."""

    def __init__(self, nama, umur):
        self.nama = nama
        self.umur = umur

    def suara(self):
        print(f"{self.nama} mengeluarkan suara...")

    def info(self):
        print(f"Nama: {self.nama}, umur: {self.umur} tahun")


class Kucing(Hewan):
    """Class anak yang mewarisi Hewan."""

    def __init__(self, nama, umur, warna):
        super().__init__(nama, umur)  # panggil __init__ milik induk
        self.warna = warna

    def suara(self):
        # Override method suara() dari induk
        print(f"{self.nama} berkata: Meong!")

    def info(self):
        super().info()  # panggil info() milik induk
        print(f"Warna: {self.warna}")


class Anjing(Hewan):
    """Class anak yang tidak menambah atribut baru."""

    def suara(self):
        print(f"{self.nama} berkata: Guk guk!")


kucing = Kucing("Milo", 2, "putih")
anjing = Anjing("Rex", 3)

kucing.info()
kucing.suara()

print()
anjing.info()
anjing.suara()

# Cek pewarisan: object anak juga termasuk instance dari class induk
print()
print("Apakah Kucing turunan Hewan?", isinstance(kucing, Hewan))
print("Apakah Anjing turunan Hewan?", isinstance(anjing, Hewan))
