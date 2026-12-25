# Belajar Python - Module dan Import

# Import module bawaan Python
import math
import random

print("Pi:", math.pi)
print("Akar dari 16:", math.sqrt(16))
print("Faktorial 5:", math.factorial(5))

# Angka acak
print("Angka acak 1-10:", random.randint(1, 10))
pilihan = ["apel", "jeruk", "mangga"]
print("Pilihan acak:", random.choice(pilihan))

# Import dengan alias
import datetime as dt

print("Hari ini:", dt.date.today())
