# 11 - Set (Himpunan)

## Tujuan
Memahami tipe data `set` untuk menyimpan nilai unik dan melakukan operasi himpunan.

## Konsep
- Set ditulis dengan kurung kurawal `{...}` atau dibuat dengan `set(...)`.
- Set **tidak bisa menampung duplikat** dan **tidak berurutan**.
- Berguna untuk menghapus duplikat dari list.

## Operasi Umum
- `s.add(x)` : menambah anggota.
- `s.remove(x)` : menghapus anggota.
- `a | b` : gabungan (union).
- `a & b` : irisan (intersection).
- `a - b` : selisih (anggota `a` yang tidak ada di `b`).
- `a ^ b` : selisih simetris (anggota yang hanya ada di salah satu).
- `x in s` : mengecek keanggotaan.

## Contoh Kode
Lihat file: `latihan/latihan_11_set.py`

```python
a = {1, 2, 3, 4}
b = {3, 4, 5, 6}

print(a | b)  # {1, 2, 3, 4, 5, 6}
print(a & b)  # {3, 4}
print(a - b)  # {1, 2}
```

## Latihan
1. Buat list berisi angka yang banyak duplikatnya, lalu ubah ke `set`.
2. Buat dua set hobi, lalu tampilkan hobi yang sama (irisan).
3. Coba `set()` pada string, misalnya `set("python")` — apa hasilnya?
