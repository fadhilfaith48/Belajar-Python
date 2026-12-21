# 03 - Operasi Aritmatika

## Tujuan
Mengenal operator aritmatika dasar di Python untuk melakukan perhitungan.

## Konsep
Operator aritmatika umum:
- `+`  : penjumlahan
- `-`  : pengurangan
- `*`  : perkalian
- `/`  : pembagian (hasilnya `float`)
- `//` : pembagian bulat (dibulatkan ke bawah)
- `%`  : modulus (sisa bagi)
- `**` : pangkat

## Contoh Kode
Lihat file: `latihan/latihan_03_operasi.py`

```python
a = 10
b = 3

print("Tambah:", a + b)
print("Bagi:", a / b)
print("Bagi bulat:", a // b)
print("Sisa bagi:", a % b)
print("Pangkat:", a ** b)
```

## Contoh Output (kurang lebih)
```text
Tambah: 13
Kurang: 7
Kali: 30
Bagi: 3.3333333333333335
Bagi bulat: 3
Sisa bagi: 1
Pangkat: 1000
```

## Latihan
1. Ubah nilai `a` dan `b` lalu amati hasilnya.
2. Buat program sederhana menghitung luas persegi panjang (`panjang * lebar`).
3. Coba hitung sisa bagi dari angka lain menggunakan `%`.
