# 18 - Polymorphism dan Dunder Method

## Tujuan
Memahami polymorphism (satu interface untuk banyak bentuk object) dan dunder method (method khusus dengan garis bawah ganda) untuk membuat class lebih "terasa seperti tipe data bawaan".

## Konsep
- **Polymorphism** berarti object dari class berbeda bisa dipakai lewat cara yang sama. Contoh: fungsi yang memanggil `len(item)` atau `print(item)` bisa bekerja untuk tipe apa pun yang mendukungnya.
- **Dunder method** (double underscore) adalah method khusus yang dipanggil otomatis oleh Python pada situasi tertentu.

### Dunder method yang sering dipakai
| Method | Dipanggil saat | Contoh |
|--------|----------------|--------|
| `__str__` | `print(obj)` atau `str(obj)` | menampilkan teks yang enak dibaca |
| `__repr__` | `repr(obj)` | representasi untuk debugging |
| `__len__` | `len(obj)` | mengembalikan panjang/ukuran |
| `__eq__` | `obj1 == obj2` | menentukan aturan kesamaan |
| `__add__` | `obj1 + obj2` | menentukan operasi penjumlahan |

- Object dari class turunan bisa mengganti dunder method milik induk (contoh: `BukuDigital.__str__` memanggil `super().__str__()` lalu menambah info).
- `__eq__` sebaiknya mengembalikan `NotImplemented` jika tipe pembanding tidak cocok, supaya Python mencoba cara lain.

## Contoh Kode
Lihat file: `latihan/latihan_18_polymorphism_dunder.py`

```python
class Buku:
    def __init__(self, judul, penulis, halaman):
        self.judul = judul
        self.penulis = penulis
        self.halaman = halaman

    def __str__(self):
        return f"'{self.judul}' oleh {self.penulis}"

    def __len__(self):
        return self.halaman

    def __eq__(self, lain):
        if not isinstance(lain, Buku):
            return NotImplemented
        return self.judul.lower() == lain.judul.lower()

buku = Buku("Laskar Pelangi", "Andrea Hirata", 529)
print(buku)        # memakai __str__
print(len(buku))   # memakai __len__
```

## Latihan
1. Tambahkan `__add__` pada class `Buku` agar `buku1 + buku2` mengembalikan total halaman.
2. Buat class `Dompet` dengan `__len__` (jumlah uang) dan `__str__` (format rupiah).
3. Coba bandingkan `buku == "Laskar Pelangi"` (string) lalu amati hasilnya.
