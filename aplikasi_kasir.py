import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import sqlite3
from datetime import datetime
import json

class AplikasiKasir:
    def __init__(self, root):
        self.root = root
        self.root.title("Sistem Kasir Toko - Simulasi Lengkap")
        self.root.geometry("1200x700")
        self.root.configure(bg='#f0f0f0')
        
        # Inisialisasi database
        self.init_database()
        
        # Data sementara untuk simulasi
        self.keranjang = []
        self.total_harga = 0
        self.mode_bayar = "Tunai"
        
        # Setup GUI
        self.setup_gui()
        
    def init_database(self):
        """Inisialisasi database SQLite untuk menyimpan data"""
        self.conn = sqlite3.connect('kasir.db')
        self.cursor = self.conn.cursor()
        
        # Tabel produk
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS produk (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                kode TEXT UNIQUE,
                nama TEXT,
                harga REAL,
                stok INTEGER,
                kategori TEXT
            )
        ''')
        
        # Tabel transaksi
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS transaksi (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                no_transaksi TEXT,
                tanggal TEXT,
                total REAL,
                bayar REAL,
                kembalian REAL,
                mode_bayar TEXT
            )
        ''')
        
        # Tabel detail transaksi
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS detail_transaksi (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                id_transaksi INTEGER,
                kode_produk TEXT,
                nama_produk TEXT,
                harga REAL,
                qty INTEGER,
                subtotal REAL,
                FOREIGN KEY (id_transaksi) REFERENCES transaksi (id)
            )
        ''')
        
        # Insert sample data jika kosong
        self.insert_sample_data()
        self.conn.commit()
    
    def insert_sample_data(self):
        """Insert data sample untuk simulasi"""
        sample_products = [
            ('P001', 'Beras Premium 5kg', 65000, 50, 'Sembako'),
            ('P002', 'Minyak Goreng 2L', 28000, 30, 'Sembako'),
            ('P003', 'Gula Pasir 1kg', 15000, 40, 'Sembako'),
            ('P004', 'Telur Ayam 1kg', 26000, 20, 'Sembako'),
            ('P005', 'Sabun Mandi', 5000, 100, 'Perlengkapan Mandi'),
            ('P006', 'Shampoo 250ml', 18000, 25, 'Perlengkapan Mandi'),
            ('P007', 'Pasta Gigi', 12000, 35, 'Perlengkapan Mandi'),
            ('P008', 'Air Mineral 600ml', 4000, 80, 'Minuman'),
            ('P009', 'Kopi Sachet', 2000, 150, 'Minuman'),
            ('P010', 'Teh Celup', 8000, 60, 'Minuman')
        ]
        
        try:
            self.cursor.executemany('''
                INSERT OR IGNORE INTO produk (kode, nama, harga, stok, kategori)
                VALUES (?, ?, ?, ?, ?)
            ''', sample_products)
        except:
            pass
    
    def setup_gui(self):
        """Setup antarmuka grafis"""
        # Header
        header_frame = tk.Frame(self.root, bg='#2c3e50', height=80)
        header_frame.pack(fill=tk.X, padx=10, pady=5)
        header_frame.pack_propagate(False)
        
        title_label = tk.Label(header_frame, text="SISTEM KASIR TOKO", 
                              font=('Arial', 20, 'bold'), 
                              fg='white', bg='#2c3e50')
        title_label.pack(pady=20)
        
        # Main Content
        main_frame = tk.Frame(self.root, bg='#f0f0f0')
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        
        # Left Frame - Input Produk
        left_frame = tk.Frame(main_frame, bg='#ecf0f1', relief=tk.RAISED, bd=2)
        left_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0,5))
        
        # Right Frame - Keranjang & Total
        right_frame = tk.Frame(main_frame, bg='#ecf0f1', relief=tk.RAISED, bd=2)
        right_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=(5,0))
        
        # Setup left frame content
        self.setup_left_frame(left_frame)
        
        # Setup right frame content
        self.setup_right_frame(right_frame)
    
    def setup_left_frame(self, parent):
        """Setup frame kiri untuk input produk"""
        # Frame pencarian produk
        search_frame = tk.Frame(parent, bg='#ecf0f1')
        search_frame.pack(fill=tk.X, padx=10, pady=10)
        
        tk.Label(search_frame, text="Cari Produk:", 
                font=('Arial', 10, 'bold'), bg='#ecf0f1').pack(side=tk.LEFT)
        
        self.search_var = tk.StringVar()
        search_entry = tk.Entry(search_frame, textvariable=self.search_var, 
                               font=('Arial', 10), width=30)
        search_entry.pack(side=tk.LEFT, padx=5)
        search_entry.bind('<KeyRelease>', self.cari_produk)
        
        # Frame input manual
        input_frame = tk.Frame(parent, bg='#ecf0f1')
        input_frame.pack(fill=tk.X, padx=10, pady=10)
        
        tk.Label(input_frame, text="Kode Produk:", 
                font=('Arial', 10), bg='#ecf0f1').grid(row=0, column=0, sticky=tk.W, pady=2)
        self.kode_var = tk.StringVar()
        tk.Entry(input_frame, textvariable=self.kode_var, 
                font=('Arial', 10)).grid(row=0, column=1, padx=5, pady=2)
        
        tk.Label(input_frame, text="Nama Produk:", 
                font=('Arial', 10), bg='#ecf0f1').grid(row=1, column=0, sticky=tk.W, pady=2)
        self.nama_var = tk.StringVar()
        tk.Entry(input_frame, textvariable=self.nama_var, 
                font=('Arial', 10)).grid(row=1, column=1, padx=5, pady=2)
        
        tk.Label(input_frame, text="Harga:", 
                font=('Arial', 10), bg='#ecf0f1').grid(row=2, column=0, sticky=tk.W, pady=2)
        self.harga_var = tk.StringVar()
        tk.Entry(input_frame, textvariable=self.harga_var, 
                font=('Arial', 10)).grid(row=2, column=1, padx=5, pady=2)
        
        tk.Label(input_frame, text="Qty:", 
                font=('Arial', 10), bg='#ecf0f1').grid(row=3, column=0, sticky=tk.W, pady=2)
        self.qty_var = tk.StringVar(value="1")
        tk.Entry(input_frame, textvariable=self.qty_var, 
                font=('Arial', 10)).grid(row=3, column=1, padx=5, pady=2)
        
        # Frame tombol
        button_frame = tk.Frame(parent, bg='#ecf0f1')
        button_frame.pack(fill=tk.X, padx=10, pady=10)
        
        tk.Button(button_frame, text="Tambah ke Keranjang", 
                 command=self.tambah_ke_keranjang, bg='#27ae60', fg='white',
                 font=('Arial', 10, 'bold')).pack(side=tk.LEFT, padx=5)
        
        tk.Button(button_frame, text="Clear Input", 
                 command=self.clear_input, bg='#e67e22', fg='white',
                 font=('Arial', 10)).pack(side=tk.LEFT, padx=5)
        
        # Daftar produk
        tk.Label(parent, text="Daftar Produk:", 
                font=('Arial', 12, 'bold'), bg='#ecf0f1').pack(anchor=tk.W, padx=10, pady=(20,5))
        
        # Treeview untuk produk
        columns = ('Kode', 'Nama', 'Harga', 'Stok', 'Kategori')
        self.produk_tree = ttk.Treeview(parent, columns=columns, show='headings', height=12)
        
        for col in columns:
            self.produk_tree.heading(col, text=col)
            self.produk_tree.column(col, width=100)
        
        self.produk_tree.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        self.produk_tree.bind('<Double-1>', self.pilih_produk)
        
        # Load data produk
        self.load_data_produk()
    
    def setup_right_frame(self, parent):
        """Setup frame kanan untuk keranjang dan pembayaran"""
        # Frame keranjang
        keranjang_frame = tk.Frame(parent, bg='#ecf0f1')
        keranjang_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        tk.Label(keranjang_frame, text="Keranjang Belanja:", 
                font=('Arial', 12, 'bold'), bg='#ecf0f1').pack(anchor=tk.W)
        
        # Treeview untuk keranjang
        columns = ('Kode', 'Nama', 'Harga', 'Qty', 'Subtotal')
        self.keranjang_tree = ttk.Treeview(keranjang_frame, columns=columns, show='headings', height=10)
        
        for col in columns:
            self.keranjang_tree.heading(col, text=col)
            self.keranjang_tree.column(col, width=100)
        
        self.keranjang_tree.pack(fill=tk.BOTH, expand=True, pady=5)
        
        # Frame total
        total_frame = tk.Frame(keranjang_frame, bg='#ecf0f1')
        total_frame.pack(fill=tk.X, pady=10)
        
        tk.Label(total_frame, text="Total:", 
                font=('Arial', 14, 'bold'), bg='#ecf0f1').grid(row=0, column=0, sticky=tk.W)
        self.total_label = tk.Label(total_frame, text="Rp 0", 
                                   font=('Arial', 16, 'bold'), fg='#e74c3c', bg='#ecf0f1')
        self.total_label.grid(row=0, column=1, padx=10)
        
        # Frame pembayaran
        bayar_frame = tk.Frame(parent, bg='#ecf0f1', relief=tk.RAISED, bd=1)
        bayar_frame.pack(fill=tk.X, padx=10, pady=10)
        
        tk.Label(bayar_frame, text="Pembayaran:", 
                font=('Arial', 12, 'bold'), bg='#ecf0f1').pack(anchor=tk.W, pady=5)
        
        # Mode pembayaran
        mode_frame = tk.Frame(bayar_frame, bg='#ecf0f1')
        mode_frame.pack(fill=tk.X, pady=5)
        
        tk.Label(mode_frame, text="Mode Bayar:", font=('Arial', 10), bg='#ecf0f1').pack(side=tk.LEFT)
        self.mode_bayar_var = tk.StringVar(value="Tunai")
        tk.Radiobutton(mode_frame, text="Tunai", variable=self.mode_bayar_var, 
                      value="Tunai", bg='#ecf0f1').pack(side=tk.LEFT, padx=10)
        tk.Radiobutton(mode_frame, text="Kartu Debit", variable=self.mode_bayar_var, 
                      value="Kartu Debit", bg='#ecf0f1').pack(side=tk.LEFT, padx=10)
        tk.Radiobutton(mode_frame, text="Kartu Kredit", variable=self.mode_bayar_var, 
                      value="Kartu Kredit", bg='#ecf0f1').pack(side=tk.LEFT, padx=10)
        tk.Radiobutton(mode_frame, text="QRIS", variable=self.mode_bayar_var, 
                      value="QRIS", bg='#ecf0f1').pack(side=tk.LEFT, padx=10)
        
        # Input bayar
        input_bayar_frame = tk.Frame(bayar_frame, bg='#ecf0f1')
        input_bayar_frame.pack(fill=tk.X, pady=5)
        
        tk.Label(input_bayar_frame, text="Bayar:", font=('Arial', 10), bg='#ecf0f1').pack(side=tk.LEFT)
        self.bayar_var = tk.StringVar()
        tk.Entry(input_bayar_frame, textvariable=self.bayar_var, 
                font=('Arial', 10), width=15).pack(side=tk.LEFT, padx=5)
        
        # Frame tombol aksi
        action_frame = tk.Frame(parent, bg='#ecf0f1')
        action_frame.pack(fill=tk.X, padx=10, pady=10)
        
        tk.Button(action_frame, text="Hapus Item", 
                 command=self.hapus_item, bg='#e74c3c', fg='white',
                 font=('Arial', 10)).pack(side=tk.LEFT, padx=5)
        
        tk.Button(action_frame, text="Hitung Kembalian", 
                 command=self.hitung_kembalian, bg='#3498db', fg='white',
                 font=('Arial', 10)).pack(side=tk.LEFT, padx=5)
        
        tk.Button(action_frame, text="Proses Transaksi", 
                 command=self.proses_transaksi, bg='#9b59b6', fg='white',
                 font=('Arial', 10, 'bold')).pack(side=tk.LEFT, padx=5)
        
        tk.Button(action_frame, text="Transaksi Baru", 
                 command=self.transaksi_baru, bg='#f39c12', fg='white',
                 font=('Arial', 10)).pack(side=tk.LEFT, padx=5)
        
        # Frame kembalian
        kembalian_frame = tk.Frame(parent, bg='#2c3e50')
        kembalian_frame.pack(fill=tk.X, padx=10, pady=10)
        
        tk.Label(kembalian_frame, text="Kembalian:", 
                font=('Arial', 12, 'bold'), fg='white', bg='#2c3e50').pack()
        self.kembalian_label = tk.Label(kembalian_frame, text="Rp 0", 
                                       font=('Arial', 18, 'bold'), fg='#2ecc71', bg='#2c3e50')
        self.kembalian_label.pack(pady=5)
    
    def load_data_produk(self):
        """Load data produk ke treeview"""
        # Clear existing data
        for item in self.produk_tree.get_children():
            self.produk_tree.delete(item)
        
        # Get data from database
        self.cursor.execute("SELECT kode, nama, harga, stok, kategori FROM produk")
        products = self.cursor.fetchall()
        
        for product in products:
            self.produk_tree.insert('', tk.END, values=product)
    
    def cari_produk(self, event=None):
        """Fungsi pencarian produk"""
        search_term = self.search_var.get().lower()
        
        # Clear existing data
        for item in self.produk_tree.get_children():
            self.produk_tree.delete(item)
        
        # Get filtered data
        self.cursor.execute('''
            SELECT kode, nama, harga, stok, kategori 
            FROM produk 
            WHERE LOWER(nama) LIKE ? OR LOWER(kode) LIKE ? OR LOWER(kategori) LIKE ?
        ''', (f'%{search_term}%', f'%{search_term}%', f'%{search_term}%'))
        
        products = self.cursor.fetchall()
        
        for product in products:
            self.produk_tree.insert('', tk.END, values=product)
    
    def pilih_produk(self, event):
        """Pilih produk dari daftar dengan double click"""
        selected_item = self.produk_tree.selection()
        if selected_item:
            item_data = self.produk_tree.item(selected_item[0], 'values')
            self.kode_var.set(item_data[0])
            self.nama_var.set(item_data[1])
            self.harga_var.set(item_data[2])
            self.qty_var.set("1")
    
    def tambah_ke_keranjang(self):
        """Tambah item ke keranjang belanja"""
        try:
            kode = self.kode_var.get().strip()
            nama = self.nama_var.get().strip()
            harga = float(self.harga_var.get())
            qty = int(self.qty_var.get())
            
            if not kode or not nama:
                messagebox.showerror("Error", "Kode dan nama produk harus diisi!")
                return
            
            if harga <= 0 or qty <= 0:
                messagebox.showerror("Error", "Harga dan quantity harus lebih dari 0!")
                return
            
            subtotal = harga * qty
            
            # Cek apakah item sudah ada di keranjang
            for item in self.keranjang:
                if item['kode'] == kode:
                    item['qty'] += qty
                    item['subtotal'] = item['harga'] * item['qty']
                    self.update_keranjang_display()
                    self.clear_input()
                    return
            
            # Tambah item baru
            self.keranjang.append({
                'kode': kode,
                'nama': nama,
                'harga': harga,
                'qty': qty,
                'subtotal': subtotal
            })
            
            self.update_keranjang_display()
            self.clear_input()
            
        except ValueError:
            messagebox.showerror("Error", "Harga dan quantity harus berupa angka!")
    
    def update_keranjang_display(self):
        """Update tampilan keranjang belanja"""
        # Clear existing data
        for item in self.keranjang_tree.get_children():
            self.keranjang_tree.delete(item)
        
        # Add items to treeview
        for item in self.keranjang:
            self.keranjang_tree.insert('', tk.END, values=(
                item['kode'], item['nama'], f"Rp {item['harga']:,.0f}", 
                item['qty'], f"Rp {item['subtotal']:,.0f}"
            ))
        
        # Update total
        self.total_harga = sum(item['subtotal'] for item in self.keranjang)
        self.total_label.config(text=f"Rp {self.total_harga:,.0f}")
    
    def clear_input(self):
        """Clear input fields"""
        self.kode_var.set("")
        self.nama_var.set("")
        self.harga_var.set("")
        self.qty_var.set("1")
    
    def hapus_item(self):
        """Hapus item dari keranjang"""
        selected_item = self.keranjang_tree.selection()
        if not selected_item:
            messagebox.showwarning("Peringatan", "Pilih item yang akan dihapus!")
            return
        
        item_index = self.keranjang_tree.index(selected_item[0])
        del self.keranjang[item_index]
        self.update_keranjang_display()
    
    def hitung_kembalian(self):
        """Hitung kembalian"""
        try:
            bayar = float(self.bayar_var.get())
            kembalian = bayar - self.total_harga
            
            if kembalian < 0:
                messagebox.showerror("Error", "Jumlah bayar kurang!")
                return
            
            self.kembalian_label.config(text=f"Rp {kembalian:,.0f}")
            
        except ValueError:
            messagebox.showerror("Error", "Masukkan jumlah bayar yang valid!")
    
    def proses_transaksi(self):
        """Proses transaksi dan simpan ke database"""
        if not self.keranjang:
            messagebox.showwarning("Peringatan", "Keranjang belanja kosong!")
            return
        
        try:
            bayar = float(self.bayar_var.get())
            kembalian = bayar - self.total_harga
            
            if kembalian < 0:
                messagebox.showerror("Error", "Jumlah bayar kurang!")
                return
            
            # Generate nomor transaksi
            no_transaksi = f"TRX{datetime.now().strftime('%Y%m%d%H%M%S')}"
            tanggal = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            mode_bayar = self.mode_bayar_var.get()
            
            # Simpan transaksi ke database
            self.cursor.execute('''
                INSERT INTO transaksi (no_transaksi, tanggal, total, bayar, kembalian, mode_bayar)
                VALUES (?, ?, ?, ?, ?, ?)
            ''', (no_transaksi, tanggal, self.total_harga, bayar, kembalian, mode_bayar))
            
            transaksi_id = self.cursor.lastrowid
            
            # Simpan detail transaksi
            for item in self.keranjang:
                self.cursor.execute('''
                    INSERT INTO detail_transaksi (id_transaksi, kode_produk, nama_produk, harga, qty, subtotal)
                    VALUES (?, ?, ?, ?, ?, ?)
                ''', (transaksi_id, item['kode'], item['nama'], item['harga'], item['qty'], item['subtotal']))
                
                # Update stok produk
                self.cursor.execute('''
                    UPDATE produk SET stok = stok - ? WHERE kode = ?
                ''', (item['qty'], item['kode']))
            
            self.conn.commit()
            
            # Tampilkan struk
            self.tampilkan_struk(no_transaksi, tanggal, bayar, kembalian, mode_bayar)
            
            messagebox.showinfo("Sukses", f"Transaksi {no_transaksi} berhasil diproses!")
            
        except ValueError:
            messagebox.showerror("Error", "Masukkan jumlah bayar yang valid!")
    
    def tampilkan_struk(self, no_transaksi, tanggal, bayar, kembalian, mode_bayar):
        """Tampilkan struk transaksi"""
        struk_window = tk.Toplevel(self.root)
        struk_window.title("Struk Transaksi")
        struk_window.geometry("400x600")
        struk_window.configure(bg='white')
        
        # Header struk
        header_frame = tk.Frame(struk_window, bg='white')
        header_frame.pack(fill=tk.X, padx=20, pady=10)
        
        tk.Label(header_frame, text="TOKO SERBA ADA", 
                font=('Arial', 16, 'bold'), bg='white').pack()
        tk.Label(header_frame, text="Jl. Contoh No. 123, Jakarta", 
                font=('Arial', 10), bg='white').pack()
        tk.Label(header_frame, text="Telp: 021-1234567", 
                font=('Arial', 10), bg='white').pack()
        
        # Info transaksi
        info_frame = tk.Frame(struk_window, bg='white')
        info_frame.pack(fill=tk.X, padx=20, pady=10)
        
        tk.Label(info_frame, text=f"No: {no_transaksi}", 
                font=('Arial', 10), bg='white', anchor='w').pack(fill=tk.X)
        tk.Label(info_frame, text=f"Tanggal: {tanggal}", 
                font=('Arial', 10), bg='white', anchor='w').pack(fill=tk.X)
        tk.Label(info_frame, text="="*50, 
                font=('Arial', 10), bg='white').pack(fill=tk.X)
        
        # Detail item
        items_frame = tk.Frame(struk_window, bg='white')
        items_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        
        for item in self.keranjang:
            item_frame = tk.Frame(items_frame, bg='white')
            item_frame.pack(fill=tk.X)
            
            tk.Label(item_frame, text=item['nama'][:20], 
                    font=('Arial', 9), bg='white', anchor='w').pack(fill=tk.X)
            
            detail_frame = tk.Frame(item_frame, bg='white')
            detail_frame.pack(fill=tk.X)
            
            tk.Label(detail_frame, text=f"{item['qty']} x Rp {item['harga']:,.0f}", 
                    font=('Arial', 9), bg='white').pack(side=tk.LEFT)
            tk.Label(detail_frame, text=f"Rp {item['subtotal']:,.0f}", 
                    font=('Arial', 9), bg='white').pack(side=tk.RIGHT)
        
        # Total dan pembayaran
        total_frame = tk.Frame(struk_window, bg='white')
        total_frame.pack(fill=tk.X, padx=20, pady=10)
        
        tk.Label(total_frame, text="="*50, 
                font=('Arial', 10), bg='white').pack(fill=tk.X)
        
        tk.Label(total_frame, text=f"Total: Rp {self.total_harga:,.0f}", 
                font=('Arial', 10, 'bold'), bg='white', anchor='w').pack(fill=tk.X)
        tk.Label(total_frame, text=f"Bayar: Rp {bayar:,.0f}", 
                font=('Arial', 10), bg='white', anchor='w').pack(fill=tk.X)
        tk.Label(total_frame, text=f"Kembali: Rp {kembalian:,.0f}", 
                font=('Arial', 10), bg='white', anchor='w').pack(fill=tk.X)
        tk.Label(total_frame, text=f"Metode: {mode_bayar}", 
                font=('Arial', 10), bg='white', anchor='w').pack(fill=tk.X)
        
        tk.Label(total_frame, text="="*50, 
                font=('Arial', 10), bg='white').pack(fill=tk.X)
        tk.Label(total_frame, text="Terima Kasih Atas Kunjungan Anda!", 
                font=('Arial', 10, 'bold'), bg='white').pack()
        
        # Tombol print
        print_frame = tk.Frame(struk_window, bg='white')
        print_frame.pack(fill=tk.X, padx=20, pady=10)
        
        tk.Button(print_frame, text="Print Struk", 
                 command=lambda: self.print_struk(struk_window),
                 bg='#3498db', fg='white', font=('Arial', 10)).pack(side=tk.LEFT, padx=5)
        
        tk.Button(print_frame, text="Tutup", 
                 command=struk_window.destroy,
                 bg='#95a5a6', fg='white', font=('Arial', 10)).pack(side=tk.LEFT, padx=5)
    
    def print_struk(self, window):
        """Simulasi print struk (dalam kasus nyata akan terhubung ke printer)"""
        messagebox.showinfo("Print", "Struk berhasil dikirim ke printer!")
        window.destroy()
        self.transaksi_baru()
    
    def transaksi_baru(self):
        """Reset untuk transaksi baru"""
        self.keranjang = []
        self.total_harga = 0
        self.bayar_var.set("")
        self.kembalian_label.config(text="Rp 0")
        self.total_label.config(text="Rp 0")
        self.update_keranjang_display()
        self.load_data_produk()

def main():
    root = tk.Tk()
    app = AplikasiKasir(root)
    root.mainloop()

if __name__ == "__main__":
    main()