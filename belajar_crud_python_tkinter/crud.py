# Import library GUI Tkinter, kita pakai alias 'tk' agar penulisan lebih singkat
import tkinter as tk
# Import messagebox dari Tkinter untuk menampilkan popup peringatan/info
from tkinter import messagebox
# Import sqlite3 untuk database lokal (file .db)
import sqlite3

# Nama file database yang akan dipakai
DB_NAME = "crud_demo.db"

# --- Bagian Database setup ---
def init_db():
    # Membuka koneksi ke database (kalau file belum ada, otomatis dibuat)
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    # Membuat tabel 'users' jika belum ada
    c.execute("""CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,  # kolom id auto increment
        name TEXT,                             # kolom name bertipe teks
        email TEXT                             # kolom email bertipe teks
    )""")
    conn.commit()   # Simpan perubahan
    conn.close()    # Tutup koneksi

def tambah_user(name, email):
    # Tambah data user baru ke tabel
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    # Gunakan parameter (?) agar aman dari SQL injection
    c.execute("INSERT INTO users (name, email) VALUES (?, ?)", (name, email))
    conn.commit()
    conn.close()

def ambil_users():
    # Ambil semua data user dari tabel
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute("SELECT * FROM users")
    data = c.fetchall()   # hasil berupa list of tuple [(id, name, email), ...]
    conn.close()
    return data

def update_user(id, name, email):
    # Update data user berdasarkan id
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute("UPDATE users SET name=?, email=? WHERE id=?", (name, email, id))
    conn.commit()
    conn.close()

def hapus_user(id):
    # Hapus data user berdasarkan id
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute("DELETE FROM users WHERE id=?", (id,))
    conn.commit()
    conn.close()

# --- Bagian UI (User Interface) ---
class App(tk.Tk):   # Membuat class App turunan dari Tkinter window
    def __init__(self):
        super().__init__()   # panggil constructor Tk
        self.title("CRUD Demo")     # Judul window
        self.geometry("500x400")    # Ukuran window

        # Input field Name
        tk.Label(self, text="Name").pack()   # Label teks
        self.name_entry = tk.Entry(self)     # Entry untuk input nama
        self.name_entry.pack()

        # Input field Email
        tk.Label(self, text="Email").pack()
        self.email_entry = tk.Entry(self)    # Entry untuk input email
        self.email_entry.pack()

        # Tombol CRUD
        tk.Button(self, text="Tambah", command=self.add_user).pack(pady=5)
        tk.Button(self, text="Update", command=self.update_user).pack(pady=5)
        tk.Button(self, text="Hapus", command=self.delete_user).pack(pady=5)

        # Listbox untuk menampilkan data user
        self.listbox = tk.Listbox(self)
        self.listbox.pack(expand=True, fill="both", pady=10)
        # Event binding: saat item dipilih, panggil fungsi on_select
        self.listbox.bind("<<ListboxSelect>>", self.on_select)

        init_db()       # Pastikan tabel sudah ada
        self.refresh()  # Tampilkan data awal

    def add_user(self):
        # Ambil input dari entry
        name = self.name_entry.get()
        email = self.email_entry.get()
        if name and email:   # Validasi input tidak kosong
            tambah_user(name, email)
            self.refresh()   # Refresh listbox agar data baru muncul
        else:
            # Popup warning jika input kosong
            messagebox.showwarning("Warning", "Name dan Email harus diisi")

    def refresh(self):
        # Bersihkan listbox
        self.listbox.delete(0, tk.END)
        # Ambil data dari database
        for id, name, email in ambil_users():
            # Masukkan ke listbox dengan format "id. name - email"
            self.listbox.insert(tk.END, f"{id}. {name} - {email}")

    def on_select(self, event):
        # Saat item dipilih di listbox
        selection = self.listbox.curselection()
        if selection:
            item = self.listbox.get(selection[0])   # Ambil teks item
            id, rest = item.split(".", 1)           # Pisahkan id
            name, email = rest.split(" - ")         # Pisahkan name dan email
            self.selected_id = int(id)              # Simpan id terpilih
            # Isi kembali entry dengan data terpilih
            self.name_entry.delete(0, tk.END)
            self.name_entry.insert(0, name.strip())
            self.email_entry.delete(0, tk.END)
            self.email_entry.insert(0, email.strip())

    def update_user(self):
        # Update data user berdasarkan id terpilih
        if hasattr(self, "selected_id"):   # cek apakah ada id yang dipilih
            name = self.name_entry.get()
            email = self.email_entry.get()
            update_user(self.selected_id, name, email)
            self.refresh()

    def delete_user(self):
        # Hapus data user berdasarkan id terpilih
        if hasattr(self, "selected_id"):
            hapus_user(self.selected_id)
            self.refresh()

# --- Entry point ---
if __name__ == "__main__":
    app = App()        # Buat instance App
    app.mainloop()     # Jalankan event loop Tkinter
