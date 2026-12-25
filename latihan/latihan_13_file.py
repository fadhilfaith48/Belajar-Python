# Belajar Python - File Handling (Baca & Tulis File)

from pathlib import Path

# Lokasi file di folder yang sama dengan script ini
file_path = Path(__file__).with_name("contoh_catatan.txt")

# Menulis file (mode "w" akan menimpa isi lama)
with open(file_path, "w", encoding="utf-8") as file:
    file.write("Baris pertama\n")
    file.write("Baris kedua\n")
    file.write("Belajar Python file handling\n")

# Membaca seluruh isi (mode "r")
with open(file_path, "r", encoding="utf-8") as file:
    isi = file.read()
print("=== Isi File ===")
print(isi)

# Membaca baris per baris
with open(file_path, "r", encoding="utf-8") as file:
    for i, baris in enumerate(file, start=1):
        print(f"Baris {i}: {baris.strip()}")

# Menambah baris di akhir (mode "a" = append)
with open(file_path, "a", encoding="utf-8") as file:
    file.write("Baris tambahan\n")

print("Selesai. File disimpan di:", file_path)
