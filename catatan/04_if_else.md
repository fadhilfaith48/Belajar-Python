# 04 - Percabangan (if / elif / else)

## Tujuan
Memahami cara membuat keputusan dalam program menggunakan kondisi.

## Konsep
- `if` digunakan untuk menjalankan blok kode jika kondisi bernilai `True`.
- `elif` (else if) digunakan untuk mengecek kondisi berikutnya jika kondisi sebelumnya salah.
- `else` dijalankan jika semua kondisi sebelumnya tidak terpenuhi.
- Python menggunakan **indentasi** (spasi/tab masuk) untuk menandai blok kode.

## Contoh Kode
Lihat file: `latihan/latihan_04_if_else.py`

```python
nilai = 75

if nilai >= 90:
    print("Grade: A")
elif nilai >= 75:
    print("Grade: B")
elif nilai >= 60:
    print("Grade: C")
else:
    print("Grade: D")
```

## Cara Kerja
- Jika `nilai >= 90` benar -> cetak `Grade: A`.
- Jika tidak, cek `nilai >= 75` -> cetak `Grade: B`, dst.
- Jika tidak ada yang benar -> masuk ke `else`.

## Contoh Output (kurang lebih)
```text
Grade: B
```

## Latihan
1. Ubah nilai `nilai` menjadi 95, 60, dan 40 lalu lihat hasilnya.
2. Buat program cek kelulusan: jika nilai >= 75 cetak `Lulus`, selain itu `Tidak lulus`.
3. Tambahkan kondisi `nilai >= 85` untuk grade `A-` (opsional).
