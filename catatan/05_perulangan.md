# 05 - Perulangan (for dan while)

## Tujuan
Memahami cara menjalankan kode berulang-ulang secara otomatis.

## Konsep
### 1. `for` loop
Digunakan ketika jumlah perulangan sudah diketahui atau ingin mengulang berdasarkan urutan/rentang.

```python
for i in range(1, 6):
    print(i)
```

- `range(1, 6)` menghasilkan angka 1 sampai 5 (angka 6 tidak ikut).

### 2. `while` loop
Digunakan ketika perulangan berjalan selama kondisi masih `True`.

```python
count = 3
while count > 0:
    print(count)
    count -= 1
```

- `count -= 1` artinya mengurangi nilai `count` sebesar 1.
- Pastikan kondisi suatu saat menjadi `False`, kalau tidak program bisa berjalan terus (infinite loop).

## Contoh Kode
Lihat file: `latihan/latihan_05_perulangan.py`

## Contoh Output (kurang lebih)
```text
Angka: 1
Angka: 2
Angka: 3
Angka: 4
Angka: 5
Hitung mundur: 3
Hitung mundur: 2
Hitung mundur: 1
Selesai!
```

## Latihan
1. Ubah `range(1, 6)` menjadi `range(1, 11)` untuk mencetak 1 sampai 10.
2. Buat `while` loop yang mencetak angka 1 sampai 5.
3. Buat program mencetak bilangan genap dari 2 sampai 10.
