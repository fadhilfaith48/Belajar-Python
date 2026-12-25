# Belajar Python - OOP Dasar (Class dan Object)


class Siswa:
    """Class sederhana untuk merepresentasikan data siswa."""

    def __init__(self, nama, umur):
        # Atribut (data milik object)
        self.nama = nama
        self.umur = umur

    def perkenalkan_diri(self):
        """Method untuk menampilkan perkenalan."""
        print(f"Halo, saya {self.nama}, umur {self.umur} tahun.")

    def ulang_tahun(self):
        """Method untuk menambah umur."""
        self.umur += 1


# Membuat object (instance) dari class
siswa1 = Siswa("Budi", 20)
siswa2 = Siswa("Siti", 19)

siswa1.perkenalkan_diri()
siswa2.perkenalkan_diri()

# Mengubah data lewat method
siswa1.ulang_tahun()
print("Setelah ulang tahun, umur Budi:", siswa1.umur)
