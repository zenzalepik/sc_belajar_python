import tkinter as tk
from logic import tambah, kurang, kali, bagi

class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Kalkulator Modular")
        self.geometry("300x200")

        self.entry1 = tk.Entry(self)
        self.entry1.pack()

        self.entry2 = tk.Entry(self)
        self.entry2.pack()

        self.opsi = tk.StringVar(value="tambah")
        tk.OptionMenu(self, self.opsi, "tambah", "kurang", "kali", "bagi").pack()

        self.btn = tk.Button(self, text="Hitung", command=self.calculate)
        self.btn.pack()

        self.result = tk.Label(self, text="Hasil: ")
        self.result.pack()

    def calculate(self):
        try:
            a = int(self.entry1.get())
            b = int(self.entry2.get())
            op = self.opsi.get()

            if op == "tambah":
                hasil = tambah(a, b)
            elif op == "kurang":
                hasil = kurang(a, b)
            elif op == "kali":
                hasil = kali(a, b)
            elif op == "bagi":
                hasil = bagi(a, b)

            self.result.config(text=f"Hasil: {hasil}")
        except ValueError:
            self.result.config(text="Input harus berupa angka")
