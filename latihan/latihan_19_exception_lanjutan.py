# Belajar Python - Exception Lanjutan dan Custom Exception


class UmurTidakValidError(Exception):
    """Exception buatan sendiri untuk umur yang tidak masuk akal."""


class NilaiTidakValidError(ValueError):
    """Turunan ValueError untuk nilai di luar rentang 0-100."""


def validasi_umur(umur):
    if not isinstance(umur, int):
        raise TypeError("Umur harus berupa bilangan bulat.")
    if umur < 0 or umur > 150:
        raise UmurTidakValidError(f"Umur {umur} tidak masuk akal.")
    return umur


def validasi_nilai(nilai):
    if nilai < 0 or nilai > 100:
        raise NilaiTidakValidError(f"Nilai {nilai} harus di antara 0 dan 100.")
    return nilai


def bagi(a, b):
    if b == 0:
        raise ZeroDivisionError("Pembagi tidak boleh nol.")
    return a / b


print("=== Validasi Umur ===")
for umur in [20, -5, 200]:
    try:
        hasil = validasi_umur(umur)
    except UmurTidakValidError as e:
        print("Gagal:", e)
    else:
        print("Umur valid:", hasil)
    finally:
        print("--- selesai memeriksa satu umur ---")

print()
print("=== Pembagian ===")
for a, b in [(10, 2), (10, 0)]:
    try:
        print(f"{a} / {b} =", bagi(a, b))
    except ZeroDivisionError as e:
        print("Error:", e)
    else:
        print("Pembagian berhasil.")
    finally:
        print("Blok finally selalu dijalankan.")

print()
print("=== Validasi Nilai ===")
try:
    print("Nilai valid:", validasi_nilai(85))
    print("Nilai valid:", validasi_nilai(120))  # baris ini melempar error
except NilaiTidakValidError as e:
    print("Error:", e)
except ValueError as e:
    # Tidak akan tercapai karena NilaiTidakValidError sudah ditangkap di atas
    print("Error ValueError:", e)
