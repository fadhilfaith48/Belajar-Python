# 07 - String

## Tujuan
Mengenal cara mengolah teks (string) di Python.

## Konsep
- String adalah tipe data teks.
- Bisa ditulis dengan `'...'` atau `"..."`.

Operasi yang sering dipakai:
- `len(teks)` : menghitung panjang string.
- `strip()` : menghapus spasi di awal/akhir.
- `upper()` / `lower()` : mengubah huruf besar/kecil.
- `replace(lama, baru)` : mengganti teks.
- `teks[a:b]` : slicing (mengambil sebagian teks).
- `split()` : memecah string menjadi list.
- `join()` : menggabungkan list menjadi string.

## Contoh Kode
Lihat file: `latihan/latihan_07_string.py`

```python
teks = "  Belajar Python itu Seru!  "
rapi = teks.strip()
print(rapi.upper())
print(rapi.replace("Seru", "Menyenangkan"))
print(rapi[0:7])
```

## Catatan
- Index string juga mulai dari `0`.
- Slicing `teks[0:7]` mengambil index 0 sampai 6 (index 7 tidak ikut).
- String bersifat immutable (tidak bisa diubah langsung per karakter), tapi kita bisa membuat string baru dari hasil operasi.

## Latihan
1. Simpan nama lengkap kamu dalam variabel string.
2. Cetak nama dalam huruf besar dan huruf kecil.
3. Hitung panjang nama dengan `len()`.
4. Pecah nama menjadi kata-kata menggunakan `split()`.
