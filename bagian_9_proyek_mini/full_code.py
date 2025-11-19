import tkinter as tk
import sqlite3

DB_NAME = "todo.db"

# --- Database setup ---
def init_db():
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute("""CREATE TABLE IF NOT EXISTS tugas (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nama TEXT,
        status TEXT
    )""")
    conn.commit()
    conn.close()

def tambah_tugas(nama):
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute("INSERT INTO tugas (nama, status) VALUES (?, ?)", (nama, "belum"))
    conn.commit()
    conn.close()

def ambil_tugas():
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute("SELECT * FROM tugas")
    data = c.fetchall()
    conn.close()
    return data

def ubah_status(id, status):
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute("UPDATE tugas SET status=? WHERE id=?", (status, id))
    conn.commit()
    conn.close()

def hapus_tugas(id):
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute("DELETE FROM tugas WHERE id=?", (id,))
    conn.commit()
    conn.close()

# --- UI ---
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
        nama = self.entry.get().strip()
        if nama:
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
        try:
            selection = self.listbox.curselection()
            if selection:
                item = self.listbox.get(selection[0])
                id = int(item.split(".")[0])
                ubah_status(id, "selesai")
                self.refresh()
        except Exception as e:
            print("Error:", e)

    def delete_task(self):
        try:
            selection = self.listbox.curselection()
            if selection:
                item = self.listbox.get(selection[0])
                id = int(item.split(".")[0])
                hapus_tugas(id)
                self.refresh()
        except Exception as e:
            print("Error:", e)

# --- Entry point ---
if __name__ == "__main__":
    app = App()
    app.mainloop()
