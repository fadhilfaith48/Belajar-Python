# 13 - File Handling (Baca & Tulis File)

## Tujuan
Belajar membaca dan menulis file teks dari program Python.

## Konsep

### Membuka file dengan `open()`
```python
with open("contoh.txt", "r", encoding="utf-8") as file:
    isi = file.read()
```

Mode umum:
- `"r"` : read (baca, file harus sudah ada).
- `"w"` : write (tulis, menimpa isi lama atau membuat file baru).
- `"a"` : append (menambah di akhir file).

### Kenapa pakai `with`?
`with` otomatis menutup file setelah selesai, meskipun terjadi error. Ini mencegah kebocoran resource.

### Method yang sering dipakai
- `file.read()` : membaca seluruh isi.
- `file.readline()` : membaca satu baris.
- `for baris in file:` : membaca baris per baris.
- `file.write("teks\n")` : menulis teks.

### Path relatif
`Path(__file__).with_name("contoh_catatan.txt")` memastikan file dibuat di folder yang sama dengan script, bukan bergantung pada folder tempat menjalankan perintah.

## Contoh Kode
Lihat file: `latihan/latihan_13_file.py`

## Latihan
1. Ubah isi yang ditulis, lalu jalankan ulang — amati perilaku mode `"w"`.
2. Ganti `"w"` ke `"a"` dan jalankan dua kali — amati bedanya.
3. Buat program yang membaca file lalu menghitung jumlah barisnya.
