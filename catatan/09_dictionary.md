# 09 - Dictionary

## Tujuan
Memahami cara menyimpan data berpasangan `key: value` menggunakan dictionary.

## Konsep
- Dictionary ditulis dengan kurung kurawal `{...}`.
- Data disimpan dalam pasangan **key** dan **value**.
- Key biasanya berupa string.
- Dictionary bersifat **mutable** (bisa diubah).

Contoh:
```python
siswa = {
    "nama": "Budi",
    "umur": 20,
    "kota": "Bandung",
}
```

Operasi umum:
- Akses nilai: `siswa["nama"]`
- Tambah/ubah: `siswa["jurusan"] = "Informatika"`
- Hapus: `del siswa["kota"]`
- Cek key: `"nama" in siswa`
- Looping: `for key, value in siswa.items(): ...`

## Contoh Kode
Lihat file: `latihan/latihan_09_dictionary.py`

## Catatan
- Jika mengakses key yang tidak ada dengan `siswa["alamat"]`, Python akan error (`KeyError`).
- Alternatif aman: `siswa.get("alamat")` (mengembalikan `None` jika tidak ada).

## Latihan
1. Buat dictionary untuk data buku (`judul`, `penulis`, `tahun`).
2. Tambahkan key `harga`.
3. Ubah nilai `tahun`.
4. Cetak semua isi dictionary dengan loop.
