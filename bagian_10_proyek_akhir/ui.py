import tkinter as tk
from tkinter import ttk
from db import init_db, tambah_tugas, ambil_tugas, ubah_status, hapus_tugas
from logic import validasi_input, hitung_statistik
from audit import catat_log

class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Task Manager")
        self.geometry("500x400")

        # Input tugas
        self.entry = tk.Entry(self)
        self.entry.pack(pady=5)

        tk.Button(self, text="Tambah", command=self.add_task).pack(pady=5)

        # Filter
        self.filter_entry = tk.Entry(self)
        self.filter_entry.pack(pady=5)
        tk.Button(self, text="Cari", command=self.search_task).pack(pady=5)

        # Listbox
        self.listbox = tk.Listbox(self)
        self.listbox.pack(expand=True, fill="both", pady=5)

        # Tombol aksi
        tk.Button(self, text="Selesai", command=self.done_task).pack(pady=5)
        tk.Button(self, text="Hapus", command=self.delete_task).pack(pady=5)

        # Statistik
        self.stat_label = tk.Label(self, text="Statistik: 0/0 selesai")
        self.stat_label.pack(pady=5)

        self.progress = ttk.Progressbar(self, length=200, mode="determinate")
        self.progress.pack(pady=5)

        init_db()
        self.refresh()

    def add_task(self):
        nama = self.entry.get()
        if validasi_input(nama):
            tambah_tugas(nama)
            catat_log("Tambah", nama)
            self.entry.delete(0, tk.END)
            self.refresh()

    def refresh(self, keyword=None):
        self.listbox.delete(0, tk.END)
        data = ambil_tugas(keyword)
        for id, nama, status in data:
            self.listbox.insert(tk.END, f"{id}. {nama} [{status}]")

        # Statistik
        total, selesai = hitung_statistik(data)
        self.stat_label.config(text=f"Statistik: {selesai}/{total} selesai")
        self.progress["value"] = (selesai / total * 100) if total > 0 else 0

    def search_task(self):
        keyword = self.filter_entry.get()
        self.refresh(keyword)

    def done_task(self):
        selection = self.listbox.curselection()
        if selection:
            item = self.listbox.get(selection[0])
            id = int(item.split(".")[0])
            ubah_status(id, "selesai")
            catat_log("Selesai", item)
            self.refresh()

    def delete_task(self):
        selection = self.listbox.curselection()
        if selection:
            item = self.listbox.get(selection[0])
            id = int(item.split(".")[0])
            hapus_tugas(id)
            catat_log("Hapus", item)
            self.refresh()
