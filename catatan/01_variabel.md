# 01 - Variabel dan Tipe Data

## Tujuan
Memahami cara menyimpan nilai ke dalam variabel dan mengenal tipe data dasar di Python.

## Konsep
- **Variabel** adalah nama untuk menyimpan nilai.
  - Contoh: `nama = "Budi"`
- **Tipe data dasar**:
  - `str` (string): teks, ditulis dengan tanda kutip `"..."` atau `'...'`.
  - `int` (integer): bilangan bulat, contoh `20`.
  - `float`: bilangan desimal, contoh `170.5`.
  - `bool` (boolean): nilai logika `True` atau `False`.
- `print()` digunakan untuk menampilkan nilai ke layar.
- `type()` digunakan untuk melihat tipe data suatu nilai/variabel.

## Contoh Kode
Lihat file: `latihan/latihan_01_variabel.py`

```python
nama = "Budi"
umur = 20
tinggi = 170.5
is_siswa = True

print("Nama:", nama)
print(type(nama))
```

## Contoh Output (kurang lebih)
```text
Nama: Budi
Umur: 20
Tinggi: 170.5
Siswa: True
<class 'str'>
<class 'int'>
<class 'float'>
<class 'bool'>
```

## Latihan
1. Ganti nilai variabel dengan data diri kamu.
2. Tambahkan variabel baru, misalnya `kota = "Bandung"`.
3. Cetak tipe data variabel baru tersebut dengan `type()`.
