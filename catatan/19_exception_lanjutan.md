# 19 - Exception Lanjutan dan Custom Exception

## Tujuan
Memahami penggunaan lengkap `try` / `except` / `else` / `finally`, cara melempar error dengan `raise`, dan cara membuat class exception sendiri.

## Konsep

### Struktur lengkap `try`
```python
try:
    hasil = 10 / 2
except ZeroDivisionError as e:
    print("Gagal:", e)
else:
    print("Berhasil:", hasil)
finally:
    print("Selalu dijalankan")
```
- `try` : kode yang mungkin menimbulkan error.
- `except` : dijalankan hanya jika error yang sesuai terjadi. Bisa lebih dari satu.
- `else` : dijalankan hanya jika **tidak ada** error di blok `try`.
- `finally` : selalu dijalankan, baik terjadi error maupun tidak (cocok untuk membersihkan resource).

### Melempar error dengan `raise`
`raise ValueError("pesan")` menghentikan eksekusi dan melempar error ke pemanggil. Pakai ini saat data tidak valid.

### Custom exception
Buat class baru yang mewarisi `Exception` (atau turunan lain seperti `ValueError`):
```python
class UmurTidakValidError(Exception):
    pass
```
Class exception sendiri membuat jenis error lebih spesifik, sehingga bisa ditangkap terpisah dari error lain.

### Urutan `except`
Tangkap error yang lebih spesifik lebih dulu (misalnya `UmurTidakValidError`) sebelum yang lebih umum (`Exception`).

## Contoh Kode
Lihat file: `latihan/latihan_19_exception_lanjutan.py`

```python
class UmurTidakValidError(Exception):
    pass

def validasi_umur(umur):
    if umur < 0 or umur > 150:
        raise UmurTidakValidError(f"Umur {umur} tidak masuk akal.")
    return umur

try:
    validasi_umur(-5)
except UmurTidakValidError as e:
    print("Gagal:", e)
```

## Latihan
1. Buat custom exception `StokHabisError` lalu pakai di fungsi `beli_barang(stok, jumlah)`.
2. Tambahkan blok `else` dan `finally` pada program kalkulator di latihan 10.
3. Buat exception turunan `ValueError` bernama `NilaiTidakValidError`, lalu tangkap sebagai `ValueError` untuk melihat pewarisan antar exception.
