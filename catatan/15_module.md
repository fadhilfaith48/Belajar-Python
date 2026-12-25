# 15 - Module dan Import

## Tujuan
Memahami cara memakai module bawaan Python menggunakannya `import`.

## Konsep
- **Module** adalah file Python berisi fungsi, variabel, atau class yang bisa dipakai ulang.
- `import nama_module` memuat seluruh module.
- `import nama_module as alias` memberi nama singkat.
- `from nama_module import fungsi` mengambil fungsi tertentu saja.

### Module bawaan yang sering dipakai
- `math`: `math.pi`, `math.sqrt()`, `math.factorial()`.
- `random`: `random.randint()`, `random.choice()`.
- `datetime`: `datetime.date.today()`.
- `os` / `pathlib`: mengelola path file.

## Contoh Kode
Lihat file: `latihan/latihan_15_module.py`

```python
import math
import random

print(math.sqrt(16))
print(random.randint(1, 10))
```

## Membuat Module Sendiri
1. Buat file `rumus.py` berisi fungsi, misalnya `def luas_lingkaran(r): ...`.
2. Di file lain tulis `import rumus` lalu panggil `rumus.luas_lingkaran(5)`.
3. Pastikan kedua file berada di folder yang sama.

## Latihan
1. Coba `from math import sqrt, pi` lalu pakai langsung tanpa `math.`.
2. Buat modul sederhana `rumus.py` dengan 2 fungsi, lalu import dari file latihan lain.
3. Coba `random.sample(range(1, 50), 5)` untuk mengambil 5 angka acak unik.
