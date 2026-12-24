# Belajar Python - Error Handling & Mini Project (Kalkulator Sederhana)


def kalkulator():
    print("=== Kalkulator Sederhana ===")
    print("Operasi: +  -  *  /")

    try:
        a = float(input("Masukkan angka pertama: "))
        operasi = input("Masukkan operasi (+, -, *, /): ").strip()
        b = float(input("Masukkan angka kedua: "))

        if operasi == "+":
            hasil = a + b
        elif operasi == "-":
            hasil = a - b
        elif operasi == "*":
            hasil = a * b
        elif operasi == "/":
            if b == 0:
                print("Error: tidak bisa membagi dengan nol.")
                return
            hasil = a / b
        else:
            print("Error: operasi tidak dikenal.")
            return

        print("Hasil:", hasil)

    except ValueError:
        print("Error: input harus berupa angka.")


if __name__ == "__main__":
    kalkulator()
