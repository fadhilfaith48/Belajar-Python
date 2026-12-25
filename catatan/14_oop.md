# 14 - OOP Dasar (Class dan Object)

## Tujuan
Memahami konsep dasar Object-Oriented Programming: class, object, atribut, dan method.

## Konsep
- **Class** adalah cetak biru (blueprint) untuk membuat object.
- **Object** adalah hasil nyata dari class (instance).
- `__init__` adalah method khusus yang dijalankan otomatis saat object dibuat (konstruktor).
- `self` merujuk ke object itu sendiri, dipakai untuk mengakses atribut/method milik object.
- **Atribut** = data milik object (contoh `self.nama`).
- **Method** = fungsi yang ada di dalam class.

## Contoh Kode
Lihat file: `latihan/latihan_14_oop.py`

```python
class Siswa:
    def __init__(self, nama, umur):
        self.nama = nama
        self.umur = umur

    def perkenalkan_diri(self):
        print(f"Halo, saya {self.nama}, umur {self.umur} tahun.")

siswa1 = Siswa("Budi", 20)
siswa1.perkenalkan_diri()
```

## Latihan
1. Buat class `Buku` dengan atribut `judul`, `penulis`, `tahun` dan method `info()`.
2. Buat 2 object dari class tersebut.
3. Tambahkan method `ubah_tahun(tahun_baru)` pada class `Buku`.
