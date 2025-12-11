import tkinter as tk
from tkinter import ttk, messagebox
import psycopg2
from datetime import datetime

class BankBLU:
    def __init__(self, root):
        self.root = root
        self.root.title("Bank Luqman Unggul (BLU)")
        self.root.geometry("900x600")
        self.conn = None
        self.current_user = None
        
        # Koneksi ke database
        self.connect_db()
        self.create_tables()
        
        # Tampilkan form login
        self.show_login()
    
    def connect_db(self):
        """Koneksi ke PostgreSQL"""
        try:
            self.conn = psycopg2.connect(
                host="localhost",
                database="bank_blu",
                user="postgres",
                password="l"  # Ganti dengan password Anda
            )
            self.cursor = self.conn.cursor()
        except Exception as e:
            messagebox.showerror("Error", f"Gagal koneksi database: {e}")
    
    def create_tables(self):
        """Buat tabel jika belum ada"""
        try:
            # Tabel users
            self.cursor.execute("""
                CREATE TABLE IF NOT EXISTS users (
                    id SERIAL PRIMARY KEY,
                    username VARCHAR(50) UNIQUE,
                    password VARCHAR(50)
                )
            """)
            
            # Tabel nasabah
            self.cursor.execute("""
                CREATE TABLE IF NOT EXISTS nasabah (
                    id_nasabah SERIAL PRIMARY KEY,
                    nama VARCHAR(100),
                    alamat TEXT,
                    no_hp VARCHAR(15),
                    jenis_kelamin VARCHAR(10)
                )
            """)
            
            # Tabel rekening
            self.cursor.execute("""
                CREATE TABLE IF NOT EXISTS rekening (
                    no_rekening VARCHAR(20) PRIMARY KEY,
                    id_nasabah INTEGER REFERENCES nasabah(id_nasabah),
                    saldo DECIMAL(15,2) DEFAULT 0,
                    jenis_rekening VARCHAR(20)
                )
            """)
            
            # Tabel transaksi
            self.cursor.execute("""
                CREATE TABLE IF NOT EXISTS transaksi (
                    id_transaksi SERIAL PRIMARY KEY,
                    no_rekening VARCHAR(20) REFERENCES rekening(no_rekening),
                    tanggal TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    nominal DECIMAL(15,2),
                    jenis_transaksi VARCHAR(20)
                )
            """)
            
            # Insert default user jika belum ada
            self.cursor.execute("SELECT COUNT(*) FROM users")
            if self.cursor.fetchone()[0] == 0:
                self.cursor.execute(
                    "INSERT INTO users (username, password) VALUES (%s, %s)",
                    ('admin', 'admin')
                )
            
            self.conn.commit()
        except Exception as e:
            messagebox.showerror("Error", f"Gagal membuat tabel: {e}")
    
    def clear_window(self):
        """Hapus semua widget dari window"""
        for widget in self.root.winfo_children():
            widget.destroy()
    
    def show_login(self):
        """Form Login"""
        self.clear_window()
        
        frame = tk.Frame(self.root, bg="#2c3e50")
        frame.place(relx=0.5, rely=0.5, anchor="center")
        
        tk.Label(frame, text="Bank Luqman Unggul", font=("Arial", 24, "bold"), 
                bg="#2c3e50", fg="white").pack(pady=20)
        
        tk.Label(frame, text="Username:", bg="#2c3e50", fg="white").pack(pady=5)
        self.username_entry = tk.Entry(frame, width=30)
        self.username_entry.pack(pady=5)
        
        tk.Label(frame, text="Password:", bg="#2c3e50", fg="white").pack(pady=5)
        self.password_entry = tk.Entry(frame, width=30, show="*")
        self.password_entry.pack(pady=5)
        
        btn_frame = tk.Frame(frame, bg="#2c3e50")
        btn_frame.pack(pady=20)
        
        tk.Button(btn_frame, text="Login", command=self.login, 
                 bg="#27ae60", fg="white", width=10).pack(side=tk.LEFT, padx=5)
        tk.Button(btn_frame, text="Exit", command=self.root.quit, 
                 bg="#e74c3c", fg="white", width=10).pack(side=tk.LEFT, padx=5)
    
    def login(self):
        """Proses login"""
        username = self.username_entry.get()
        password = self.password_entry.get()
        
        try:
            self.cursor.execute(
                "SELECT * FROM users WHERE username=%s AND password=%s",
                (username, password)
            )
            user = self.cursor.fetchone()
            
            if user:
                self.current_user = username
                self.show_dashboard()
            else:
                messagebox.showerror("Error", "Username atau password salah!")
        except Exception as e:
            messagebox.showerror("Error", f"Login gagal: {e}")
    
    def show_dashboard(self):
        """Menu Utama Dashboard"""
        self.clear_window()
        
        # Header
        header = tk.Frame(self.root, bg="#34495e", height=80)
        header.pack(fill=tk.X)
        
        tk.Label(header, text="Bank Luqman Unggul - Dashboard", 
                font=("Arial", 20, "bold"), bg="#34495e", fg="white").pack(pady=20)
        
        # Menu buttons
        menu_frame = tk.Frame(self.root, bg="#ecf0f1")
        menu_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        buttons = [
            ("Data Nasabah", self.show_nasabah),
            ("Rekening", self.show_rekening),
            ("Transaksi", self.show_transaksi),
            ("Laporan", self.show_laporan),
            ("Logout", self.show_login)
        ]
        
        for i, (text, command) in enumerate(buttons):
            row = i // 2
            col = i % 2
            tk.Button(menu_frame, text=text, command=command, 
                     bg="#3498db", fg="white", font=("Arial", 14),
                     width=20, height=3).grid(row=row, column=col, padx=20, pady=20)
    
    def show_nasabah(self):
        """Form Data Nasabah"""
        self.clear_window()
        
        tk.Label(self.root, text="Data Nasabah", font=("Arial", 18, "bold")).pack(pady=10)
        
        # Form input
        form_frame = tk.Frame(self.root)
        form_frame.pack(pady=10)
        
        tk.Label(form_frame, text="Nama:").grid(row=0, column=0, sticky="w", padx=5, pady=5)
        self.nama_entry = tk.Entry(form_frame, width=30)
        self.nama_entry.grid(row=0, column=1, padx=5, pady=5)
        
        tk.Label(form_frame, text="Alamat:").grid(row=1, column=0, sticky="w", padx=5, pady=5)
        self.alamat_entry = tk.Entry(form_frame, width=30)
        self.alamat_entry.grid(row=1, column=1, padx=5, pady=5)
        
        tk.Label(form_frame, text="No HP:").grid(row=2, column=0, sticky="w", padx=5, pady=5)
        self.nohp_entry = tk.Entry(form_frame, width=30)
        self.nohp_entry.grid(row=2, column=1, padx=5, pady=5)
        
        tk.Label(form_frame, text="Jenis Kelamin:").grid(row=3, column=0, sticky="w", padx=5, pady=5)
        self.jk_var = tk.StringVar(value="Laki-laki")
        tk.Radiobutton(form_frame, text="Laki-laki", variable=self.jk_var, 
                      value="Laki-laki").grid(row=3, column=1, sticky="w")
        tk.Radiobutton(form_frame, text="Perempuan", variable=self.jk_var, 
                      value="Perempuan").grid(row=3, column=1, sticky="e")
        
        # Buttons
        btn_frame = tk.Frame(self.root)
        btn_frame.pack(pady=10)
        
        tk.Button(btn_frame, text="Tambah", command=self.tambah_nasabah, 
                 bg="#27ae60", fg="white", width=10).pack(side=tk.LEFT, padx=5)
        tk.Button(btn_frame, text="Update", command=self.update_nasabah, 
                 bg="#f39c12", fg="white", width=10).pack(side=tk.LEFT, padx=5)
        tk.Button(btn_frame, text="Hapus", command=self.hapus_nasabah, 
                 bg="#e74c3c", fg="white", width=10).pack(side=tk.LEFT, padx=5)
        tk.Button(btn_frame, text="Kembali", command=self.show_dashboard, 
                 bg="#95a5a6", fg="white", width=10).pack(side=tk.LEFT, padx=5)
        
        # Tabel data
        tree_frame = tk.Frame(self.root)
        tree_frame.pack(pady=10, padx=20, fill=tk.BOTH, expand=True)
        
        scrollbar = tk.Scrollbar(tree_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.nasabah_tree = ttk.Treeview(tree_frame, yscrollcommand=scrollbar.set,
                                         columns=("ID", "Nama", "Alamat", "No HP", "JK"),
                                         show="headings", height=10)
        self.nasabah_tree.pack(fill=tk.BOTH, expand=True)
        
        scrollbar.config(command=self.nasabah_tree.yview)
        
        self.nasabah_tree.heading("ID", text="ID Nasabah")
        self.nasabah_tree.heading("Nama", text="Nama")
        self.nasabah_tree.heading("Alamat", text="Alamat")
        self.nasabah_tree.heading("No HP", text="No HP")
        self.nasabah_tree.heading("JK", text="Jenis Kelamin")
        
        self.nasabah_tree.column("ID", width=80)
        self.nasabah_tree.column("Nama", width=150)
        self.nasabah_tree.column("Alamat", width=200)
        self.nasabah_tree.column("No HP", width=120)
        self.nasabah_tree.column("JK", width=100)
        
        self.nasabah_tree.bind("<ButtonRelease-1>", self.select_nasabah)
        
        self.load_nasabah()
    
    def load_nasabah(self):
        """Load data nasabah ke treeview"""
        for item in self.nasabah_tree.get_children():
            self.nasabah_tree.delete(item)
        
        try:
            self.cursor.execute("SELECT * FROM nasabah ORDER BY id_nasabah")
            for row in self.cursor.fetchall():
                self.nasabah_tree.insert("", "end", values=row)
        except Exception as e:
            messagebox.showerror("Error", f"Gagal load data: {e}")
    
    def select_nasabah(self, event):
        """Pilih data nasabah dari treeview"""
        selected = self.nasabah_tree.selection()
        if selected:
            values = self.nasabah_tree.item(selected[0])['values']
            self.selected_id = values[0]
            self.nama_entry.delete(0, tk.END)
            self.nama_entry.insert(0, values[1])
            self.alamat_entry.delete(0, tk.END)
            self.alamat_entry.insert(0, values[2])
            self.nohp_entry.delete(0, tk.END)
            self.nohp_entry.insert(0, values[3])
            self.jk_var.set(values[4])
    
    def tambah_nasabah(self):
        """Tambah nasabah baru"""
        try:
            self.cursor.execute(
                "INSERT INTO nasabah (nama, alamat, no_hp, jenis_kelamin) VALUES (%s, %s, %s, %s)",
                (self.nama_entry.get(), self.alamat_entry.get(), 
                 self.nohp_entry.get(), self.jk_var.get())
            )
            self.conn.commit()
            messagebox.showinfo("Sukses", "Data nasabah berhasil ditambahkan!")
            self.load_nasabah()
            self.clear_form_nasabah()
        except Exception as e:
            messagebox.showerror("Error", f"Gagal menambah data: {e}")
    
    def update_nasabah(self):
        """Update data nasabah"""
        if not hasattr(self, 'selected_id'):
            messagebox.showwarning("Warning", "Pilih data yang akan diupdate!")
            return
        
        try:
            self.cursor.execute(
                "UPDATE nasabah SET nama=%s, alamat=%s, no_hp=%s, jenis_kelamin=%s WHERE id_nasabah=%s",
                (self.nama_entry.get(), self.alamat_entry.get(), 
                 self.nohp_entry.get(), self.jk_var.get(), self.selected_id)
            )
            self.conn.commit()
            messagebox.showinfo("Sukses", "Data nasabah berhasil diupdate!")
            self.load_nasabah()
            self.clear_form_nasabah()
        except Exception as e:
            messagebox.showerror("Error", f"Gagal update data: {e}")
    
    def hapus_nasabah(self):
        """Hapus data nasabah"""
        if not hasattr(self, 'selected_id'):
            messagebox.showwarning("Warning", "Pilih data yang akan dihapus!")
            return
        
        if messagebox.askyesno("Konfirmasi", "Yakin ingin menghapus data ini?"):
            try:
                self.cursor.execute("DELETE FROM nasabah WHERE id_nasabah=%s", (self.selected_id,))
                self.conn.commit()
                messagebox.showinfo("Sukses", "Data nasabah berhasil dihapus!")
                self.load_nasabah()
                self.clear_form_nasabah()
            except Exception as e:
                messagebox.showerror("Error", f"Gagal hapus data: {e}")
    
    def clear_form_nasabah(self):
        """Clear form nasabah"""
        self.nama_entry.delete(0, tk.END)
        self.alamat_entry.delete(0, tk.END)
        self.nohp_entry.delete(0, tk.END)
        self.jk_var.set("Laki-laki")
        if hasattr(self, 'selected_id'):
            delattr(self, 'selected_id')
    
    def show_rekening(self):
        """Form Rekening"""
        self.clear_window()
        
        tk.Label(self.root, text="Data Rekening", font=("Arial", 18, "bold")).pack(pady=10)
        
        # Form
        form_frame = tk.Frame(self.root)
        form_frame.pack(pady=10)
        
        tk.Label(form_frame, text="No Rekening:").grid(row=0, column=0, sticky="w", padx=5, pady=5)
        self.norek_entry = tk.Entry(form_frame, width=30)
        self.norek_entry.grid(row=0, column=1, padx=5, pady=5)
        
        tk.Label(form_frame, text="ID Nasabah:").grid(row=1, column=0, sticky="w", padx=5, pady=5)
        self.idnas_entry = tk.Entry(form_frame, width=30)
        self.idnas_entry.grid(row=1, column=1, padx=5, pady=5)
        
        tk.Label(form_frame, text="Saldo:").grid(row=2, column=0, sticky="w", padx=5, pady=5)
        self.saldo_entry = tk.Entry(form_frame, width=30)
        self.saldo_entry.grid(row=2, column=1, padx=5, pady=5)
        
        tk.Label(form_frame, text="Jenis Rekening:").grid(row=3, column=0, sticky="w", padx=5, pady=5)
        self.jenis_rek_combo = ttk.Combobox(form_frame, width=28, 
                                            values=["Tabungan", "Giro", "Deposito"])
        self.jenis_rek_combo.grid(row=3, column=1, padx=5, pady=5)
        self.jenis_rek_combo.current(0)
        
        # Buttons
        btn_frame = tk.Frame(self.root)
        btn_frame.pack(pady=10)
        
        tk.Button(btn_frame, text="Tambah", command=self.tambah_rekening, 
                 bg="#27ae60", fg="white", width=10).pack(side=tk.LEFT, padx=5)
        tk.Button(btn_frame, text="Kembali", command=self.show_dashboard, 
                 bg="#95a5a6", fg="white", width=10).pack(side=tk.LEFT, padx=5)
        
        # Tabel
        tree_frame = tk.Frame(self.root)
        tree_frame.pack(pady=10, padx=20, fill=tk.BOTH, expand=True)
        
        self.rekening_tree = ttk.Treeview(tree_frame, 
                                         columns=("NoRek", "IDNas", "Saldo", "Jenis"),
                                         show="headings", height=10)
        self.rekening_tree.pack(fill=tk.BOTH, expand=True)
        
        self.rekening_tree.heading("NoRek", text="No Rekening")
        self.rekening_tree.heading("IDNas", text="ID Nasabah")
        self.rekening_tree.heading("Saldo", text="Saldo")
        self.rekening_tree.heading("Jenis", text="Jenis Rekening")
        
        self.load_rekening()
    
    def load_rekening(self):
        """Load data rekening"""
        for item in self.rekening_tree.get_children():
            self.rekening_tree.delete(item)
        
        try:
            self.cursor.execute("SELECT * FROM rekening ORDER BY no_rekening")
            for row in self.cursor.fetchall():
                self.rekening_tree.insert("", "end", values=row)
        except Exception as e:
            messagebox.showerror("Error", f"Gagal load data: {e}")
    
    def tambah_rekening(self):
        """Tambah rekening baru"""
        try:
            self.cursor.execute(
                "INSERT INTO rekening (no_rekening, id_nasabah, saldo, jenis_rekening) VALUES (%s, %s, %s, %s)",
                (self.norek_entry.get(), self.idnas_entry.get(), 
                 self.saldo_entry.get(), self.jenis_rek_combo.get())
            )
            self.conn.commit()
            messagebox.showinfo("Sukses", "Rekening berhasil ditambahkan!")
            self.load_rekening()
        except Exception as e:
            messagebox.showerror("Error", f"Gagal menambah rekening: {e}")
    
    def show_transaksi(self):
        """Form Transaksi"""
        self.clear_window()
        
        tk.Label(self.root, text="Transaksi", font=("Arial", 18, "bold")).pack(pady=10)
        
        # Form
        form_frame = tk.Frame(self.root)
        form_frame.pack(pady=10)
        
        tk.Label(form_frame, text="No Rekening:").grid(row=0, column=0, sticky="w", padx=5, pady=5)
        self.trans_norek_entry = tk.Entry(form_frame, width=30)
        self.trans_norek_entry.grid(row=0, column=1, padx=5, pady=5)
        
        tk.Label(form_frame, text="Nominal:").grid(row=1, column=0, sticky="w", padx=5, pady=5)
        self.nominal_entry = tk.Entry(form_frame, width=30)
        self.nominal_entry.grid(row=1, column=1, padx=5, pady=5)
        
        tk.Label(form_frame, text="Jenis Transaksi:").grid(row=2, column=0, sticky="w", padx=5, pady=5)
        self.jenis_trans_combo = ttk.Combobox(form_frame, width=28, 
                                              values=["Setor Tunai", "Tarik Tunai", "Transfer"])
        self.jenis_trans_combo.grid(row=2, column=1, padx=5, pady=5)
        self.jenis_trans_combo.current(0)
        
        # Buttons
        btn_frame = tk.Frame(self.root)
        btn_frame.pack(pady=10)
        
        tk.Button(btn_frame, text="Proses", command=self.proses_transaksi, 
                 bg="#27ae60", fg="white", width=10).pack(side=tk.LEFT, padx=5)
        tk.Button(btn_frame, text="Kembali", command=self.show_dashboard, 
                 bg="#95a5a6", fg="white", width=10).pack(side=tk.LEFT, padx=5)
        
        # Tabel
        tree_frame = tk.Frame(self.root)
        tree_frame.pack(pady=10, padx=20, fill=tk.BOTH, expand=True)
        
        self.trans_tree = ttk.Treeview(tree_frame, 
                                      columns=("ID", "NoRek", "Tanggal", "Nominal", "Jenis"),
                                      show="headings", height=10)
        self.trans_tree.pack(fill=tk.BOTH, expand=True)
        
        self.trans_tree.heading("ID", text="ID")
        self.trans_tree.heading("NoRek", text="No Rekening")
        self.trans_tree.heading("Tanggal", text="Tanggal")
        self.trans_tree.heading("Nominal", text="Nominal")
        self.trans_tree.heading("Jenis", text="Jenis Transaksi")
        
        self.load_transaksi()
    
    def load_transaksi(self):
        """Load data transaksi"""
        for item in self.trans_tree.get_children():
            self.trans_tree.delete(item)
        
        try:
            self.cursor.execute("SELECT * FROM transaksi ORDER BY id_transaksi DESC LIMIT 50")
            for row in self.cursor.fetchall():
                self.trans_tree.insert("", "end", values=row)
        except Exception as e:
            messagebox.showerror("Error", f"Gagal load data: {e}")
    
    def proses_transaksi(self):
        """Proses transaksi"""
        no_rek = self.trans_norek_entry.get()
        nominal = float(self.nominal_entry.get())
        jenis = self.jenis_trans_combo.get()
        
        try:
            # Cek saldo
            self.cursor.execute("SELECT saldo FROM rekening WHERE no_rekening=%s", (no_rek,))
            result = self.cursor.fetchone()
            
            if not result:
                messagebox.showerror("Error", "Rekening tidak ditemukan!")
                return
            
            saldo = float(result[0])
            
            # Update saldo
            if jenis == "Setor Tunai":
                saldo += nominal
            elif jenis == "Tarik Tunai":
                if saldo < nominal:
                    messagebox.showerror("Error", "Saldo tidak cukup!")
                    return
                saldo -= nominal
            elif jenis == "Transfer":
                if saldo < nominal:
                    messagebox.showerror("Error", "Saldo tidak cukup!")
                    return
                saldo -= nominal
            
            # Update saldo rekening
            self.cursor.execute("UPDATE rekening SET saldo=%s WHERE no_rekening=%s", (saldo, no_rek))
            
            # Insert transaksi
            self.cursor.execute(
                "INSERT INTO transaksi (no_rekening, nominal, jenis_transaksi) VALUES (%s, %s, %s)",
                (no_rek, nominal, jenis)
            )
            
            self.conn.commit()
            messagebox.showinfo("Sukses", f"Transaksi {jenis} berhasil!\nSaldo terkini: Rp {saldo:,.2f}")
            self.load_transaksi()
            
        except Exception as e:
            self.conn.rollback()
            messagebox.showerror("Error", f"Transaksi gagal: {e}")
    
    def show_laporan(self):
        """Menu Laporan"""
        self.clear_window()
        
        tk.Label(self.root, text="Laporan", font=("Arial", 18, "bold")).pack(pady=20)
        
        btn_frame = tk.Frame(self.root)
        btn_frame.pack(pady=20)
        
        tk.Button(btn_frame, text="Laporan Nasabah", command=self.laporan_nasabah, 
                 bg="#3498db", fg="white", width=20, height=2).pack(pady=10)
        tk.Button(btn_frame, text="Laporan Saldo Rekening", command=self.laporan_saldo, 
                 bg="#3498db", fg="white", width=20, height=2).pack(pady=10)
        tk.Button(btn_frame, text="Laporan Transaksi", command=self.laporan_transaksi, 
                 bg="#3498db", fg="white", width=20, height=2).pack(pady=10)
        tk.Button(btn_frame, text="Kembali", command=self.show_dashboard, 
                 bg="#95a5a6", fg="white", width=20, height=2).pack(pady=10)
    
    def laporan_nasabah(self):
        """Laporan data nasabah"""
        try:
            self.cursor.execute("SELECT COUNT(*) FROM nasabah")
            total = self.cursor.fetchone()[0]
            messagebox.showinfo("Laporan Nasabah", f"Total Nasabah: {total}")
        except Exception as e:
            messagebox.showerror("Error", f"Gagal membuat laporan: {e}")
    
    def laporan_saldo(self):
        """Laporan saldo rekening"""
        try:
            self.cursor.execute("SELECT SUM(saldo) FROM rekening")
            total_saldo = self.cursor.fetchone()[0] or 0
            messagebox.showinfo("Laporan Saldo", f"Total Saldo Semua Rekening: Rp {total_saldo:,.2f}")
        except Exception as e:
            messagebox.showerror("Error", f"Gagal membuat laporan: {e}")
    
    def laporan_transaksi(self):
        """Laporan transaksi"""
        try:
            self.cursor.execute("SELECT COUNT(*) FROM transaksi WHERE DATE(tanggal) = CURRENT_DATE")
            total_hari_ini = self.cursor.fetchone()[0]
            
            self.cursor.execute("SELECT SUM(nominal) FROM transaksi WHERE DATE(tanggal) = CURRENT_DATE")
            nominal_hari_ini = self.cursor.fetchone()[0] or 0
            
            messagebox.showinfo("Laporan Transaksi", 
                              f"Transaksi Hari Ini: {total_hari_ini}\nTotal Nominal: Rp {nominal_hari_ini:,.2f}")
        except Exception as e:
            messagebox.showerror("Error", f"Gagal membuat laporan: {e}")
    
    def __del__(self):
        """Tutup koneksi database"""
        if self.conn:
            self.conn.close()

if __name__ == "__main__":
    root = tk.Tk()
    app = BankBLU(root)
    root.mainloop()