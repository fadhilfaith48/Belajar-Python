# 12 - Comprehension dan Lambda

## Tujuan
Menulis kode yang lebih ringkas dengan comprehension dan fungsi anonim `lambda`.

## Konsep

### Comprehension
Cara singkat membuat list/dict dari iterable.

```python
angka = [1, 2, 3, 4, 5]

kuadrat = [x ** 2 for x in angka]        # list baru
genap = [x for x in angka if x % 2 == 0] # dengan kondisi
peta = {x: x ** 2 for x in angka}        # dict comprehension
```

### Lambda
Fungsi kecil tanpa nama, ditulis dalam satu baris.

```python
tambah = lambda a, b: a + b
print(tambah(3, 4))
```

Biasanya dipakai bersama:
- `map(fungsi, iterable)` : menerapkan fungsi ke tiap elemen.
- `filter(fungsi, iterable)` : menyaring elemen yang memenuhi kondisi.

## Contoh Kode
Lihat file: `latihan/latihan_12_comprehension.py`

## Catatan
- Comprehension biasanya lebih mudah dibaca daripada loop panjang untuk kasus sederhana.
- Jika logikanya rumit, lebih baik memakai `for` biasa atau fungsi `def`.

## Latihan
1. Buat list comprehension untuk mengubah daftar nama menjadi huruf besar semua.
2. Buat dict comprehension dari daftar angka, memetakan angka ke nilainya dikali 3.
3. Pakai `filter` + `lambda` untuk mengambil angka ganjil dari `range(1, 11)`.
