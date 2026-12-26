# 16 - Pewarisan (Inheritance)

## Tujuan
Memahami cara membuat class anak yang mewarisi atribut dan method dari class induk, serta cara memakai `super()` dan override method.

## Konsep
- **Class induk (parent/base)** adalah class yang mewariskan atribut dan method.
- **Class anak (child/subclass)** adalah class yang mewarisi dari class induk.
- Sintaks: `class Anak(Induk):` berarti class `Anak` mewarisi semua atribut dan method `Induk`.
- `super()` dipakai untuk memanggil method milik class induk, biasanya `super().__init__(...)` di dalam `__init__` anak.
- **Method overriding** adalah menulis ulang method di class anak dengan nama yang sama untuk mengubah perilakunya.
- `isinstance(object, Class)` mengecek apakah sebuah object termasuk class tertentu (termasuk turunannya).

## Contoh Kode
Lihat file: `latihan/latihan_16_pewarisan.py`

```python
class Hewan:
    def __init__(self, nama, umur):
        self.nama = nama
        self.umur = umur

    def suara(self):
        print(f"{self.nama} mengeluarkan suara...")

class Kucing(Hewan):
    def __init__(self, nama, umur, warna):
        super().__init__(nama, umur)
        self.warna = warna

    def suara(self):  # override
        print(f"{self.nama} berkata: Meong!")

kucing = Kucing("Milo", 2, "putih")
kucing.suara()
```

## Latihan
1. Buat class anak baru bernama `Burung` yang mewarisi `Hewan` dan meng-override method `suara()` menjadi "Cuit cuit!".
2. Tambahkan atribut `bisa_terbang` pada `Burung`, lalu tampilkan di method `info()`.
3. Buat class induk `Kendaraan` dengan method `jalan()`, lalu class anak `Mobil` dan `Motor` yang meng-override `jalan()`.
