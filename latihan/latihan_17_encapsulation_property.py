# Belajar Python - Encapsulation dan Property


class RekeningBank:
    """Class dengan atribut privat dan property untuk mengaksesnya."""

    def __init__(self, pemilik, saldo_awal=0):
        self.pemilik = pemilik
        self.__saldo = saldo_awal  # atribut privat (name mangling)

    @property
    def saldo(self):
        """Getter: cara membaca saldo dari luar class."""
        return self.__saldo

    @saldo.setter
    def saldo(self, jumlah):
        """Setter: validasi sebelum mengubah saldo."""
        if jumlah < 0:
            raise ValueError("Saldo tidak boleh negatif.")
        self.__saldo = jumlah

    def setor(self, jumlah):
        if jumlah <= 0:
            print("Jumlah setor harus lebih dari 0.")
            return
        self.__saldo += jumlah
        print(f"Setor {jumlah} berhasil. Saldo sekarang: {self.__saldo}")

    def tarik(self, jumlah):
        if jumlah > self.__saldo:
            print("Saldo tidak cukup.")
            return
        self.__saldo -= jumlah
        print(f"Tarik {jumlah} berhasil. Saldo sekarang: {self.__saldo}")


rekening = RekeningBank("Budi", 100000)
print("Pemilik:", rekening.pemilik)
print("Saldo awal:", rekening.saldo)

rekening.setor(50000)
rekening.tarik(30000)

# Mengubah saldo lewat setter: tetap divalidasi
rekening.saldo = 200000
print("Saldo setelah diubah lewat setter:", rekening.saldo)

# Setter menolak nilai yang tidak valid
try:
    rekening.saldo = -5000
except ValueError as e:
    print("Error:", e)

# Atribut privat tidak bisa diakses langsung dari luar class
try:
    print(rekening.__saldo)
except AttributeError as e:
    print("Atribut privat tidak bisa diakses langsung:", type(e).__name__)
