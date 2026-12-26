# 20 - Mini Project OOP: Sistem Perpustakaan

## Tujuan
Menggabungkan materi OOP yang sudah dipelajari (class, pewarisan, property, dunder method, exception) dalam satu program kecil: sistem perpustakaan sederhana.

## Konsep

### Class yang dibuat
- **`Buku`** : menyimpan `judul`, `penulis`, dan status ketersediaan (atribut privat `__tersedia` yang diakses lewat property `tersedia`).
- **`BukuDigital(Buku)`** : turunan `Buku` yang menambah atribut `ukuran_mb` dan meng-override `__str__`.
- **`Perpustakaan`** : menyimpan daftar buku dan menyediakan method `tambah_buku()`, `cari_buku()`, `pinjam_buku()`, `kembalikan_buku()`, dan `tampilkan_daftar()`.

### Exception buatan sendiri
- `BukuTidakDitemukanError` : dilempar saat judul buku tidak ada di daftar.
- `BukuTidakTersediaError` : dilempar saat buku sedang dipinjam lalu dipinjam lagi.

### Alur program
1. Membuat object `Perpustakaan`.
2. Menambahkan beberapa buku.
3. Meminjam buku, lalu mencoba meminjam buku yang sedang dipinjam dan buku yang tidak ada (error ditangkap).
4. Mengembalikan buku, lalu menampilkan daftar terbaru.

## Contoh Kode
Lihat file: `latihan/latihan_20_mini_project_oop.py`

```python
class Buku:
    def __init__(self, judul, penulis):
        self.judul = judul
        self.penulis = penulis
        self.__tersedia = True

    @property
    def tersedia(self):
        return self.__tersedia

    def __str__(self):
        status = "tersedia" if self.__tersedia else "sedang dipinjam"
        return f"{self.judul} - {self.penulis} [{status}]"
```

## Contoh Output (kurang lebih)
```text
Buku ditambahkan: Laskar Pelangi
Buku ditambahkan: Bumi Manusia
Buku ditambahkan: Filosofi Teras
Buku ditambahkan: Belajar Python

=== Daftar Buku Perpustakaan Kota ===
1. Laskar Pelangi - Andrea Hirata [tersedia]
2. Bumi Manusia - Pramoedya Ananta Toer [tersedia]
3. Filosofi Teras - Henry Manampiring [tersedia]
4. Belajar Python - Budi Raharjo [tersedia] (digital, 5.5 MB)

Berhasil meminjam: Bumi Manusia
...
Error: Buku 'Bumi Manusia' sedang dipinjam.
Error: Buku 'Harry Potter' tidak ditemukan.
Berhasil mengembalikan: Bumi Manusia
Buku 'Bumi Manusia' tidak sedang dipinjam.
```

## Latihan
1. Tambahkan method `hapus_buku(judul)` yang memakai `cari_buku()` dan melempar error jika buku tidak ada.
2. Tambahkan pencarian buku berdasarkan penulis.
3. Buat class `Anggota` dengan daftar buku yang dipinjam, lalu tambahkan method `pinjam_ke_anggota()` di `Perpustakaan`.
