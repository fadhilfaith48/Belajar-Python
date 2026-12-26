# 17 - Encapsulation dan Property

## Tujuan
Memahami cara melindungi data di dalam class (encapsulation) dan cara mengaksesnya dengan aman memakai `@property` serta setter.

## Konsep
- **Encapsulation** adalah membungkus data dan method dalam satu class, lalu membatasi akses langsung ke data tersebut.
- Atribut `_nama` (satu garis bawah) berarti **protected**: masih bisa diakses, tapi sebaiknya tidak diubah dari luar class.
- Atribut `__nama` (dua garis bawah) berarti **private**: Python mengubah namanya menjadi `_NamaClass__nama` (name mangling), sehingga tidak bisa diakses langsung dengan `object.__nama`.
- `@property` membuat method bisa diakses seperti atribut biasa (getter).
- `@nama.setter` membuat kita bisa memberi validasi sebelum nilai atribut diubah.
- Jika validasi gagal, setter bisa melempar error dengan `raise ValueError(...)`.

## Contoh Kode
Lihat file: `latihan/latihan_17_encapsulation_property.py`

```python
class RekeningBank:
    def __init__(self, pemilik, saldo_awal=0):
        self.pemilik = pemilik
        self.__saldo = saldo_awal  # privat

    @property
    def saldo(self):
        return self.__saldo

    @saldo.setter
    def saldo(self, jumlah):
        if jumlah < 0:
            raise ValueError("Saldo tidak boleh negatif.")
        self.__saldo = jumlah

rekening = RekeningBank("Budi", 100000)
print(rekening.saldo)   # 100000, diakses lewat getter
rekening.saldo = -5000  # error dari setter
```

## Latihan
1. Tambahkan property `pemilik` dengan getter dan setter yang menolak nama kosong.
2. Buat class `NilaiSiswa` dengan atribut privat `__nilai` (0-100) dan property `nilai` yang memvalidasi rentangnya.
3. Coba akses `rekening._RekeningBank__saldo` secara sengaja, lalu jelaskan kenapa itu tetap tidak disarankan.
