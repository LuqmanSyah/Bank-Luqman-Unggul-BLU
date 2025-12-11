"""
Database module untuk Bank Luqman Unggul (BLU)
Menggunakan psycopg2 untuk koneksi ke PostgreSQL
"""

import psycopg2
from psycopg2 import sql

# Konfigurasi database
DB_CONFIG = {
    'host': 'localhost',
    'database': 'blu_bank',
    'user': 'postgres',
    'password': 'l',  # Ganti dengan password PostgreSQL Anda
    'port': '5432'
}

def get_connection():
    """Membuat koneksi ke database PostgreSQL"""
    try:
        conn = psycopg2.connect(**DB_CONFIG)
        return conn
    except psycopg2.Error as e:
        print(f"Error connecting to database: {e}")
        return None

def init_database():
    """Inisialisasi database dan tabel-tabel yang diperlukan"""
    conn = get_connection()
    if conn is None:
        return False
    
    try:
        cursor = conn.cursor()
        
        # Tabel Users untuk login
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id SERIAL PRIMARY KEY,
                username VARCHAR(50) UNIQUE NOT NULL,
                password VARCHAR(255) NOT NULL,
                nama VARCHAR(100),
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        
        # Tabel Nasabah
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS nasabah (
                id_nasabah SERIAL PRIMARY KEY,
                nama VARCHAR(100) NOT NULL,
                alamat TEXT,
                no_hp VARCHAR(20),
                jenis_kelamin VARCHAR(10) CHECK (jenis_kelamin IN ('Laki-laki', 'Perempuan')),
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        
        # Tabel Rekening
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS rekening (
                no_rekening VARCHAR(20) PRIMARY KEY,
                id_nasabah INTEGER REFERENCES nasabah(id_nasabah) ON DELETE CASCADE,
                saldo DECIMAL(15, 2) DEFAULT 0,
                jenis_rekening VARCHAR(50) CHECK (jenis_rekening IN ('Tabungan', 'Giro', 'Deposito')),
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        
        # Tabel Transaksi
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS transaksi (
                id_transaksi SERIAL PRIMARY KEY,
                no_rekening VARCHAR(20) REFERENCES rekening(no_rekening) ON DELETE CASCADE,
                tanggal TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                nominal DECIMAL(15, 2) NOT NULL,
                jenis_transaksi VARCHAR(20) CHECK (jenis_transaksi IN ('Setor Tunai', 'Tarik Tunai', 'Transfer Masuk', 'Transfer Keluar')),
                no_rekening_tujuan VARCHAR(20),
                keterangan TEXT
            )
        """)
        
        # Insert default admin user jika belum ada
        cursor.execute("""
            INSERT INTO users (username, password, nama)
            VALUES ('admin', 'admin123', 'Administrator')
            ON CONFLICT (username) DO NOTHING
        """)
        
        conn.commit()
        print("Database initialized successfully!")
        return True
        
    except psycopg2.Error as e:
        print(f"Error initializing database: {e}")
        conn.rollback()
        return False
    finally:
        cursor.close()
        conn.close()

# ==================== USER FUNCTIONS ====================

def verify_login(username, password):
    """Verifikasi login user"""
    conn = get_connection()
    if conn is None:
        return None
    
    try:
        cursor = conn.cursor()
        cursor.execute(
            "SELECT id, username, nama FROM users WHERE username = %s AND password = %s",
            (username, password)
        )
        user = cursor.fetchone()
        return user
    except psycopg2.Error as e:
        print(f"Error verifying login: {e}")
        return None
    finally:
        cursor.close()
        conn.close()

# ==================== NASABAH FUNCTIONS ====================

def get_all_nasabah():
    """Mengambil semua data nasabah"""
    conn = get_connection()
    if conn is None:
        return []
    
    try:
        cursor = conn.cursor()
        cursor.execute("SELECT id_nasabah, nama, alamat, no_hp, jenis_kelamin FROM nasabah ORDER BY id_nasabah")
        return cursor.fetchall()
    except psycopg2.Error as e:
        print(f"Error getting nasabah: {e}")
        return []
    finally:
        cursor.close()
        conn.close()

def add_nasabah(nama, alamat, no_hp, jenis_kelamin):
    """Menambah nasabah baru"""
    conn = get_connection()
    if conn is None:
        return False
    
    try:
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO nasabah (nama, alamat, no_hp, jenis_kelamin) VALUES (%s, %s, %s, %s) RETURNING id_nasabah",
            (nama, alamat, no_hp, jenis_kelamin)
        )
        conn.commit()
        return cursor.fetchone()[0]
    except psycopg2.Error as e:
        print(f"Error adding nasabah: {e}")
        conn.rollback()
        return False
    finally:
        cursor.close()
        conn.close()

def update_nasabah(id_nasabah, nama, alamat, no_hp, jenis_kelamin):
    """Mengupdate data nasabah"""
    conn = get_connection()
    if conn is None:
        return False
    
    try:
        cursor = conn.cursor()
        cursor.execute(
            "UPDATE nasabah SET nama = %s, alamat = %s, no_hp = %s, jenis_kelamin = %s WHERE id_nasabah = %s",
            (nama, alamat, no_hp, jenis_kelamin, id_nasabah)
        )
        conn.commit()
        return True
    except psycopg2.Error as e:
        print(f"Error updating nasabah: {e}")
        conn.rollback()
        return False
    finally:
        cursor.close()
        conn.close()

def delete_nasabah(id_nasabah):
    """Menghapus nasabah"""
    conn = get_connection()
    if conn is None:
        return False
    
    try:
        cursor = conn.cursor()
        cursor.execute("DELETE FROM nasabah WHERE id_nasabah = %s", (id_nasabah,))
        conn.commit()
        return True
    except psycopg2.Error as e:
        print(f"Error deleting nasabah: {e}")
        conn.rollback()
        return False
    finally:
        cursor.close()
        conn.close()

def search_nasabah(keyword):
    """Mencari nasabah berdasarkan nama atau ID"""
    conn = get_connection()
    if conn is None:
        return []
    
    try:
        cursor = conn.cursor()
        cursor.execute(
            "SELECT id_nasabah, nama, alamat, no_hp, jenis_kelamin FROM nasabah WHERE nama ILIKE %s OR CAST(id_nasabah AS TEXT) LIKE %s ORDER BY id_nasabah",
            (f'%{keyword}%', f'%{keyword}%')
        )
        return cursor.fetchall()
    except psycopg2.Error as e:
        print(f"Error searching nasabah: {e}")
        return []
    finally:
        cursor.close()
        conn.close()

# ==================== REKENING FUNCTIONS ====================

def get_all_rekening():
    """Mengambil semua data rekening"""
    conn = get_connection()
    if conn is None:
        return []
    
    try:
        cursor = conn.cursor()
        cursor.execute("""
            SELECT r.no_rekening, r.id_nasabah, n.nama, r.saldo, r.jenis_rekening 
            FROM rekening r 
            JOIN nasabah n ON r.id_nasabah = n.id_nasabah 
            ORDER BY r.no_rekening
        """)
        return cursor.fetchall()
    except psycopg2.Error as e:
        print(f"Error getting rekening: {e}")
        return []
    finally:
        cursor.close()
        conn.close()

def add_rekening(no_rekening, id_nasabah, saldo, jenis_rekening):
    """Menambah rekening baru"""
    conn = get_connection()
    if conn is None:
        return False
    
    try:
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO rekening (no_rekening, id_nasabah, saldo, jenis_rekening) VALUES (%s, %s, %s, %s)",
            (no_rekening, id_nasabah, saldo, jenis_rekening)
        )
        conn.commit()
        return True
    except psycopg2.Error as e:
        print(f"Error adding rekening: {e}")
        conn.rollback()
        return False
    finally:
        cursor.close()
        conn.close()

def update_rekening(no_rekening, id_nasabah, jenis_rekening):
    """Mengupdate data rekening"""
    conn = get_connection()
    if conn is None:
        return False
    
    try:
        cursor = conn.cursor()
        cursor.execute(
            "UPDATE rekening SET id_nasabah = %s, jenis_rekening = %s WHERE no_rekening = %s",
            (id_nasabah, jenis_rekening, no_rekening)
        )
        conn.commit()
        return True
    except psycopg2.Error as e:
        print(f"Error updating rekening: {e}")
        conn.rollback()
        return False
    finally:
        cursor.close()
        conn.close()

def delete_rekening(no_rekening):
    """Menghapus rekening"""
    conn = get_connection()
    if conn is None:
        return False
    
    try:
        cursor = conn.cursor()
        cursor.execute("DELETE FROM rekening WHERE no_rekening = %s", (no_rekening,))
        conn.commit()
        return True
    except psycopg2.Error as e:
        print(f"Error deleting rekening: {e}")
        conn.rollback()
        return False
    finally:
        cursor.close()
        conn.close()

def get_rekening_by_no(no_rekening):
    """Mengambil data rekening berdasarkan nomor rekening"""
    conn = get_connection()
    if conn is None:
        return None
    
    try:
        cursor = conn.cursor()
        cursor.execute(
            "SELECT no_rekening, id_nasabah, saldo, jenis_rekening FROM rekening WHERE no_rekening = %s",
            (no_rekening,)
        )
        return cursor.fetchone()
    except psycopg2.Error as e:
        print(f"Error getting rekening: {e}")
        return None
    finally:
        cursor.close()
        conn.close()

def get_nasabah_for_dropdown():
    """Mengambil data nasabah untuk dropdown"""
    conn = get_connection()
    if conn is None:
        return []
    
    try:
        cursor = conn.cursor()
        cursor.execute("SELECT id_nasabah, nama FROM nasabah ORDER BY nama")
        return cursor.fetchall()
    except psycopg2.Error as e:
        print(f"Error getting nasabah for dropdown: {e}")
        return []
    finally:
        cursor.close()
        conn.close()

# ==================== TRANSAKSI FUNCTIONS ====================

def setor_tunai(no_rekening, nominal, keterangan=""):
    """Melakukan setor tunai"""
    conn = get_connection()
    if conn is None:
        return False, "Koneksi database gagal"
    
    try:
        cursor = conn.cursor()
        
        # Update saldo
        cursor.execute(
            "UPDATE rekening SET saldo = saldo + %s WHERE no_rekening = %s",
            (nominal, no_rekening)
        )
        
        # Catat transaksi
        cursor.execute(
            "INSERT INTO transaksi (no_rekening, nominal, jenis_transaksi, keterangan) VALUES (%s, %s, %s, %s)",
            (no_rekening, nominal, 'Setor Tunai', keterangan)
        )
        
        conn.commit()
        return True, "Setor tunai berhasil"
    except psycopg2.Error as e:
        print(f"Error setor tunai: {e}")
        conn.rollback()
        return False, str(e)
    finally:
        cursor.close()
        conn.close()

def tarik_tunai(no_rekening, nominal, keterangan=""):
    """Melakukan tarik tunai"""
    conn = get_connection()
    if conn is None:
        return False, "Koneksi database gagal"
    
    try:
        cursor = conn.cursor()
        
        # Cek saldo
        cursor.execute("SELECT saldo FROM rekening WHERE no_rekening = %s", (no_rekening,))
        result = cursor.fetchone()
        if result is None:
            return False, "Rekening tidak ditemukan"
        
        if result[0] < nominal:
            return False, "Saldo tidak mencukupi"
        
        # Update saldo
        cursor.execute(
            "UPDATE rekening SET saldo = saldo - %s WHERE no_rekening = %s",
            (nominal, no_rekening)
        )
        
        # Catat transaksi
        cursor.execute(
            "INSERT INTO transaksi (no_rekening, nominal, jenis_transaksi, keterangan) VALUES (%s, %s, %s, %s)",
            (no_rekening, nominal, 'Tarik Tunai', keterangan)
        )
        
        conn.commit()
        return True, "Tarik tunai berhasil"
    except psycopg2.Error as e:
        print(f"Error tarik tunai: {e}")
        conn.rollback()
        return False, str(e)
    finally:
        cursor.close()
        conn.close()

def transfer(no_rekening_asal, no_rekening_tujuan, nominal, keterangan=""):
    """Melakukan transfer antar rekening"""
    conn = get_connection()
    if conn is None:
        return False, "Koneksi database gagal"
    
    try:
        cursor = conn.cursor()
        
        # Cek rekening tujuan
        cursor.execute("SELECT no_rekening FROM rekening WHERE no_rekening = %s", (no_rekening_tujuan,))
        if cursor.fetchone() is None:
            return False, "Rekening tujuan tidak ditemukan"
        
        # Cek saldo
        cursor.execute("SELECT saldo FROM rekening WHERE no_rekening = %s", (no_rekening_asal,))
        result = cursor.fetchone()
        if result is None:
            return False, "Rekening asal tidak ditemukan"
        
        if result[0] < nominal:
            return False, "Saldo tidak mencukupi"
        
        # Update saldo rekening asal
        cursor.execute(
            "UPDATE rekening SET saldo = saldo - %s WHERE no_rekening = %s",
            (nominal, no_rekening_asal)
        )
        
        # Update saldo rekening tujuan
        cursor.execute(
            "UPDATE rekening SET saldo = saldo + %s WHERE no_rekening = %s",
            (nominal, no_rekening_tujuan)
        )
        
        # Catat transaksi keluar
        cursor.execute(
            "INSERT INTO transaksi (no_rekening, nominal, jenis_transaksi, no_rekening_tujuan, keterangan) VALUES (%s, %s, %s, %s, %s)",
            (no_rekening_asal, nominal, 'Transfer Keluar', no_rekening_tujuan, keterangan)
        )
        
        # Catat transaksi masuk
        cursor.execute(
            "INSERT INTO transaksi (no_rekening, nominal, jenis_transaksi, no_rekening_tujuan, keterangan) VALUES (%s, %s, %s, %s, %s)",
            (no_rekening_tujuan, nominal, 'Transfer Masuk', no_rekening_asal, f"Transfer dari {no_rekening_asal}")
        )
        
        conn.commit()
        return True, "Transfer berhasil"
    except psycopg2.Error as e:
        print(f"Error transfer: {e}")
        conn.rollback()
        return False, str(e)
    finally:
        cursor.close()
        conn.close()

def get_all_transaksi():
    """Mengambil semua data transaksi"""
    conn = get_connection()
    if conn is None:
        return []
    
    try:
        cursor = conn.cursor()
        cursor.execute("""
            SELECT t.id_transaksi, t.no_rekening, n.nama, t.tanggal, t.nominal, t.jenis_transaksi, t.no_rekening_tujuan, t.keterangan
            FROM transaksi t
            JOIN rekening r ON t.no_rekening = r.no_rekening
            JOIN nasabah n ON r.id_nasabah = n.id_nasabah
            ORDER BY t.tanggal DESC
        """)
        return cursor.fetchall()
    except psycopg2.Error as e:
        print(f"Error getting transaksi: {e}")
        return []
    finally:
        cursor.close()
        conn.close()

def get_rekening_for_dropdown():
    """Mengambil data rekening untuk dropdown"""
    conn = get_connection()
    if conn is None:
        return []
    
    try:
        cursor = conn.cursor()
        cursor.execute("""
            SELECT r.no_rekening, n.nama, r.saldo 
            FROM rekening r 
            JOIN nasabah n ON r.id_nasabah = n.id_nasabah 
            ORDER BY r.no_rekening
        """)
        return cursor.fetchall()
    except psycopg2.Error as e:
        print(f"Error getting rekening for dropdown: {e}")
        return []
    finally:
        cursor.close()
        conn.close()

# ==================== LAPORAN FUNCTIONS ====================

def get_laporan_nasabah():
    """Laporan data nasabah"""
    conn = get_connection()
    if conn is None:
        return []
    
    try:
        cursor = conn.cursor()
        cursor.execute("""
            SELECT n.id_nasabah, n.nama, n.alamat, n.no_hp, n.jenis_kelamin,
                   COUNT(r.no_rekening) as jumlah_rekening,
                   COALESCE(SUM(r.saldo), 0) as total_saldo
            FROM nasabah n
            LEFT JOIN rekening r ON n.id_nasabah = r.id_nasabah
            GROUP BY n.id_nasabah, n.nama, n.alamat, n.no_hp, n.jenis_kelamin
            ORDER BY n.id_nasabah
        """)
        return cursor.fetchall()
    except psycopg2.Error as e:
        print(f"Error getting laporan nasabah: {e}")
        return []
    finally:
        cursor.close()
        conn.close()

def get_laporan_saldo():
    """Laporan saldo rekening"""
    conn = get_connection()
    if conn is None:
        return []
    
    try:
        cursor = conn.cursor()
        cursor.execute("""
            SELECT r.no_rekening, n.nama, r.jenis_rekening, r.saldo, r.created_at
            FROM rekening r
            JOIN nasabah n ON r.id_nasabah = n.id_nasabah
            ORDER BY r.saldo DESC
        """)
        return cursor.fetchall()
    except psycopg2.Error as e:
        print(f"Error getting laporan saldo: {e}")
        return []
    finally:
        cursor.close()
        conn.close()

def get_laporan_transaksi_harian(tanggal):
    """Laporan transaksi harian"""
    conn = get_connection()
    if conn is None:
        return []
    
    try:
        cursor = conn.cursor()
        cursor.execute("""
            SELECT t.id_transaksi, t.no_rekening, n.nama, t.tanggal, t.nominal, 
                   t.jenis_transaksi, t.no_rekening_tujuan, t.keterangan
            FROM transaksi t
            JOIN rekening r ON t.no_rekening = r.no_rekening
            JOIN nasabah n ON r.id_nasabah = n.id_nasabah
            WHERE DATE(t.tanggal) = %s
            ORDER BY t.tanggal
        """, (tanggal,))
        return cursor.fetchall()
    except psycopg2.Error as e:
        print(f"Error getting laporan transaksi harian: {e}")
        return []
    finally:
        cursor.close()
        conn.close()

def get_laporan_transaksi_bulanan(tahun, bulan):
    """Laporan transaksi bulanan"""
    conn = get_connection()
    if conn is None:
        return []
    
    try:
        cursor = conn.cursor()
        cursor.execute("""
            SELECT t.id_transaksi, t.no_rekening, n.nama, t.tanggal, t.nominal, 
                   t.jenis_transaksi, t.no_rekening_tujuan, t.keterangan
            FROM transaksi t
            JOIN rekening r ON t.no_rekening = r.no_rekening
            JOIN nasabah n ON r.id_nasabah = n.id_nasabah
            WHERE EXTRACT(YEAR FROM t.tanggal) = %s AND EXTRACT(MONTH FROM t.tanggal) = %s
            ORDER BY t.tanggal
        """, (tahun, bulan))
        return cursor.fetchall()
    except psycopg2.Error as e:
        print(f"Error getting laporan transaksi bulanan: {e}")
        return []
    finally:
        cursor.close()
        conn.close()

if __name__ == "__main__":
    # Test koneksi dan inisialisasi database
    init_database()
