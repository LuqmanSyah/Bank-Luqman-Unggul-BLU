# Bank Luqman Unggul (BLU)
## Aplikasi Perbankan dengan Python Tkinter dan PostgreSQL

### 📋 Deskripsi
Aplikasi perbankan sederhana untuk mengelola data nasabah, rekening, transaksi, dan laporan.

### 🛠️ Teknologi yang Digunakan
- **GUI**: Python Tkinter
- **Database**: PostgreSQL
- **Library DB**: psycopg2

### 📦 Instalasi

#### 1. Install PostgreSQL
Download dan install PostgreSQL dari: https://www.postgresql.org/download/

#### 2. Buat Database
Buka pgAdmin atau psql, lalu buat database baru:
```sql
CREATE DATABASE blu_bank;
```

#### 3. Konfigurasi Database
Edit file `database.py` dan sesuaikan konfigurasi:
```python
DB_CONFIG = {
    'host': 'localhost',
    'database': 'blu_bank',
    'user': 'postgres',
    'password': 'your_password',  # Ganti dengan password PostgreSQL Anda
    'port': '5432'
}
```

#### 4. Install Dependencies
```bash
pip install psycopg2-binary tkcalendar
```

#### 5. Jalankan Aplikasi
```bash
python main.py
```

### 🔐 Login Default
- **Username**: admin
- **Password**: admin123

### 📱 Fitur Aplikasi

#### 1. Form Login
- Input Username
- Input Password
- Tombol Login & Exit

#### 2. Dashboard (Menu Utama)
- Navigasi ke semua fitur
- Informasi user yang login

#### 3. Data Nasabah
- Input Nasabah Baru
- Edit Data
- Hapus Data
- Tabel Data Nasabah
- Pencarian

**Field:**
- ID Nasabah (auto-generated)
- Nama
- Alamat
- No HP
- Jenis Kelamin

#### 4. Rekening
- Buat Rekening Baru
- Edit Data Rekening
- Hapus Rekening
- Generate No. Rekening Otomatis

**Field:**
- No Rekening
- ID Nasabah (dropdown)
- Saldo
- Jenis Rekening (Tabungan/Giro/Deposito)

#### 5. Transaksi
- Setor Tunai
- Tarik Tunai
- Transfer

**Field:**
- No Rekening
- Tanggal (otomatis)
- Nominal
- Jenis Transaksi
- Keterangan

#### 6. Laporan
- Laporan Data Nasabah
- Laporan Saldo Rekening
- Laporan Transaksi Harian
- Laporan Transaksi Bulanan

### 📁 Struktur File
```
BLU/
├── main.py            # Entry point aplikasi
├── database.py        # Module database dan CRUD operations
├── dashboard.py       # Dashboard/Menu Utama
├── form_nasabah.py    # Form Data Nasabah
├── form_rekening.py   # Form Rekening
├── form_transaksi.py  # Form Transaksi
├── form_laporan.py    # Form Laporan
└── README.md          # Dokumentasi
```

### 🗄️ Struktur Database

#### Tabel `users`
| Column | Type | Description |
|--------|------|-------------|
| id | SERIAL | Primary Key |
| username | VARCHAR(50) | Username login |
| password | VARCHAR(255) | Password |
| nama | VARCHAR(100) | Nama user |

#### Tabel `nasabah`
| Column | Type | Description |
|--------|------|-------------|
| id_nasabah | SERIAL | Primary Key |
| nama | VARCHAR(100) | Nama nasabah |
| alamat | TEXT | Alamat |
| no_hp | VARCHAR(20) | No. HP |
| jenis_kelamin | VARCHAR(10) | Laki-laki/Perempuan |

#### Tabel `rekening`
| Column | Type | Description |
|--------|------|-------------|
| no_rekening | VARCHAR(20) | Primary Key |
| id_nasabah | INTEGER | Foreign Key ke nasabah |
| saldo | DECIMAL(15,2) | Saldo rekening |
| jenis_rekening | VARCHAR(50) | Tabungan/Giro/Deposito |

#### Tabel `transaksi`
| Column | Type | Description |
|--------|------|-------------|
| id_transaksi | SERIAL | Primary Key |
| no_rekening | VARCHAR(20) | Foreign Key ke rekening |
| tanggal | TIMESTAMP | Waktu transaksi |
| nominal | DECIMAL(15,2) | Nominal transaksi |
| jenis_transaksi | VARCHAR(20) | Jenis transaksi |
| no_rekening_tujuan | VARCHAR(20) | Rekening tujuan (transfer) |
| keterangan | TEXT | Keterangan tambahan |

### ⚠️ Catatan Penting
1. Pastikan PostgreSQL sudah berjalan sebelum menjalankan aplikasi
2. Database dan tabel akan dibuat otomatis saat pertama kali aplikasi dijalankan
3. Saldo rekening tidak bisa diedit langsung, harus melalui transaksi
4. Penghapusan nasabah akan menghapus semua rekening terkait

### 👨‍💻 Developer
Bank Luqman Unggul - BLU
