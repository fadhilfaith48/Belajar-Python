# Belajar Python - Comprehension dan Lambda

angka = [1, 2, 3, 4, 5]

# List comprehension: kuadrat dari tiap angka
kuadrat = [x ** 2 for x in angka]
print("Kuadrat:", kuadrat)

# List comprehension dengan kondisi (genap saja)
genap = [x for x in angka if x % 2 == 0]
print("Genap:", genap)

# Dict comprehension
peta_kuadrat = {x: x ** 2 for x in angka}
print("Peta kuadrat:", peta_kuadrat)

# Lambda: fungsi anonim singkat
tambah = lambda a, b: a + b
print("Hasil lambda tambah(3, 4):", tambah(3, 4))

# map dengan lambda
dikalikan_dua = list(map(lambda x: x * 2, angka))
print("Dikalikan dua:", dikalikan_dua)

# filter dengan lambda
lebih_dari_tiga = list(filter(lambda x: x > 3, angka))
print("Lebih dari 3:", lebih_dari_tiga)
