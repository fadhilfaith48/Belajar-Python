# 10 - Error Handling dan Mini Project

## Tujuan
Memahami cara menangani error agar program tidak langsung berhenti, lalu menerapkannya dalam mini project sederhana.

## Konsep

### Error Handling (`try` / `except`)
- `try` berisi kode yang mungkin menyebabkan error.
- `except` berisi kode yang dijalankan jika terjadi error.
- Ini membuat program lebih aman saat menerima input dari pengguna.

Contoh:
```python
try:
    angka = int(input("Masukkan angka: "))
    print(angka)
except ValueError:
    print("Input harus berupa angka.")
```

### Error yang umum ditemui
- `ValueError`: konversi tipe data gagal (misalnya `"abc"` diubah ke `int`).
- `ZeroDivisionError`: pembagian dengan nol.
- `KeyError`: key dictionary tidak ditemukan.

## Mini Project: Kalkulator Sederhana
Lihat file: `latihan/latihan_10_error_mini_project.py`

Program ini:
- meminta dua angka dan operasi (`+`, `-`, `*`, `/`)
- memproses hasil sesuai operasi
- menangani error input bukan angka (`ValueError`)
- menangani pembagian dengan nol

## Contoh Output (kurang lebih)
```text
=== Kalkulator Sederhana ===
Operasi: +  -  *  /
Masukkan angka pertama: 10
Masukkan operasi (+, -, *, /): *
Masukkan angka kedua: 5
Hasil: 50.0
```

## Latihan
1. Tambahkan operasi modulus (`%`) dan pangkat (`**`).
2. Tampilkan pesan error yang lebih jelas untuk operasi yang tidak dikenal.
3. Buat versi kalkulator yang terus berjalan sampai pengguna mengetik `q` untuk keluar.
