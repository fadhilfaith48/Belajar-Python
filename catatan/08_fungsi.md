# 08 - Fungsi (def)

## Tujuan
Memahami cara membuat dan memakai fungsi agar kode lebih rapi dan bisa dipakai ulang.

## Konsep
- Fungsi adalah blok kode yang diberi nama dan bisa dipanggil berkali-kali.
- Fungsi dibuat dengan kata kunci `def`.
- Fungsi bisa menerima **parameter** (input).
- Fungsi bisa mengembalikan nilai dengan `return`.

## Contoh Kode
Lihat file: `latihan/latihan_08_fungsi.py`

```python
def sapa(nama):
    print("Halo,", nama)

def luas_persegi_panjang(panjang, lebar):
    return panjang * lebar

sapa("Budi")
print(luas_persegi_panjang(5, 3))
```

## Penjelasan
- `sapa(nama)` menerima parameter `nama` lalu menampilkan sapaan.
- `luas_persegi_panjang(panjang, lebar)` menghitung luas dan mengembalikan hasilnya dengan `return`.
- Nilai hasil `return` bisa disimpan ke variabel atau langsung ditampilkan.

## Latihan
1. Buat fungsi `luas_segitiga(alas, tinggi)` yang mengembalikan hasil `0.5 * alas * tinggi`.
2. Buat fungsi `sapa_lengkap(nama, kota)` yang mencetak sapaan dengan nama dan kota.
3. Panggil fungsi-fungsi tersebut dengan beberapa nilai berbeda.
