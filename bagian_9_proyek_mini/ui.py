import tkinter as tk
from db import init_db, tambah_tugas, ambil_tugas, ubah_status, hapus_tugas
from logic import validasi_input

class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("To-do List")
        self.geometry("400x300")

        self.entry = tk.Entry(self)
        self.entry.pack(pady=5)

        tk.Button(self, text="Tambah", command=self.add_task).pack(pady=5)

        self.listbox = tk.Listbox(self)
        self.listbox.pack(expand=True, fill="both", pady=5)

        tk.Button(self, text="Selesai", command=self.done_task).pack(pady=5)
        tk.Button(self, text="Hapus", command=self.delete_task).pack(pady=5)

        init_db()
        self.refresh()

    def add_task(self):
        nama = self.entry.get()
        if validasi_input(nama):
            tambah_tugas(nama)
            self.entry.delete(0, tk.END)
            self.refresh()
        else:
            self.listbox.insert(tk.END, "Input tidak boleh kosong")

    def refresh(self):
        self.listbox.delete(0, tk.END)
        for id, nama, status in ambil_tugas():
            self.listbox.insert(tk.END, f"{id}. {nama} [{status}]")

    def done_task(self):
        selection = self.listbox.curselection()
        if selection:
            item = self.listbox.get(selection[0])
            id = int(item.split(".")[0])
            ubah_status(id, "selesai")
            self.refresh()

    def delete_task(self):
        selection = self.listbox.curselection()
        if selection:
            item = self.listbox.get(selection[0])
            id = int(item.split(".")[0])
            hapus_tugas(id)
            self.refresh()
