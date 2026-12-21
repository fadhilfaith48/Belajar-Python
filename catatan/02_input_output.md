# 02 - Input dan Output

## Tujuan
Belajar menerima input dari pengguna dan menampilkan output ke layar.

## Konsep
- `input()` membaca masukan dari pengguna.
  - Hasil `input()` selalu berupa teks (`str`).
- Jika input berupa angka dan ingin dihitung, ubah dulu tipe datanya:
  - `int(...)` untuk bilangan bulat.
  - `float(...)` untuk bilangan desimal.
- `print()` menampilkan teks/nilai ke layar.

## Contoh Kode
Lihat file: `latihan/latihan_02_input_output.py`

```python
nama = input("Masukkan nama: ")
umur = int(input("Masukkan umur: "))

print("Halo,", nama)
print("Tahun depan umur kamu:", umur + 1)
```

## Contoh Output (kurang lebih)
```text
Masukkan nama: Budi
Masukkan umur: 20
Halo, Budi
Tahun depan umur kamu: 21
```

## Catatan Penting
- Jika kamu menulis `umur = input("Masukkan umur: ")` lalu melakukan `umur + 1`, akan error karena `umur` masih bertipe `str`.
- Solusinya: ubah ke angka dengan `int()` atau `float()`.

## Latihan
1. Tambahkan input `kota` lalu tampilkan: `Halo Budi dari Bandung`.
2. Minta input tinggi badan (desimal) lalu tampilkan nilainya.
