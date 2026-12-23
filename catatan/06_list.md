# 06 - List dan Tuple

## Tujuan
Memahami cara menyimpan banyak data dalam satu variabel menggunakan list dan tuple.

## Konsep

### List
- List menyimpan kumpulan data dalam satu variabel.
- Ditulis dengan kurung siku `[...]`.
- List bersifat **mutable** (isinya bisa diubah).
- Index dimulai dari `0`.

Contoh:
```python
buah = ["apel", "jeruk", "mangga"]
print(buah[0])      # apel
buah.append("pisang")
buah[1] = "anggur"
buah.remove("mangga")
```

Operasi umum:
- `append(x)` : menambah item di akhir.
- `remove(x)` : menghapus item tertentu.
- `len(list)` : menghitung jumlah item.

### Tuple
- Tuple mirip list, tetapi ditulis dengan kurung biasa `(...)`.
- Tuple bersifat **immutable** (isinya tidak bisa diubah).

Contoh:
```python
koordinat = (10, 20)
print(koordinat[0])
```

## Contoh Kode
Lihat file: `latihan/latihan_06_list.py`

## Latihan
1. Buat list berisi 5 nama teman, lalu cetak satu per satu dengan `for`.
2. Tambahkan 1 nama baru dengan `append()`.
3. Hapus 1 nama dari list.
4. Coba ubah isi tuple dan lihat error yang muncul (untuk memahami immutable).
