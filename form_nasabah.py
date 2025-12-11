"""
Form Nasabah - CRUD Data Nasabah
Bank Luqman Unggul
"""

import tkinter as tk
from tkinter import ttk, messagebox
from database import get_all_nasabah, add_nasabah, update_nasabah, delete_nasabah, search_nasabah

class FormNasabah:
    def __init__(self, parent):
        self.parent = parent
        self.selected_id = None
        
        self.create_widgets()
        self.load_data()
        
    def create_widgets(self):
        """Create form widgets"""
        # Title
        title_frame = tk.Frame(self.parent, bg='#f5f5f5')
        title_frame.pack(fill='x', pady=(0, 15))
        
        title_label = tk.Label(
            title_frame,
            text="📋 Data Nasabah",
            font=('Segoe UI', 18, 'bold'),
            bg='#f5f5f5',
            fg='#1a237e'
        )
        title_label.pack(side='left')
        
        # Main container
        container = tk.Frame(self.parent, bg='#f5f5f5')
        container.pack(fill='both', expand=True)
        
        # Left panel - Form
        left_panel = tk.Frame(container, bg='white', relief='flat', width=350)
        left_panel.pack(side='left', fill='y', padx=(0, 15))
        left_panel.pack_propagate(False)
        
        form_frame = tk.Frame(left_panel, bg='white')
        form_frame.pack(fill='both', expand=True, padx=20, pady=20)
        
        # Form title
        form_title = tk.Label(
            form_frame,
            text="Form Input Nasabah",
            font=('Segoe UI', 12, 'bold'),
            bg='white',
            fg='#333'
        )
        form_title.pack(anchor='w', pady=(0, 15))
        
        # ID Nasabah (readonly)
        self.create_label_entry(form_frame, "ID Nasabah:", readonly=True)
        self.id_entry = self.last_entry
        
        # Nama
        self.create_label_entry(form_frame, "Nama:")
        self.nama_entry = self.last_entry
        
        # Alamat
        alamat_label = tk.Label(
            form_frame,
            text="Alamat:",
            font=('Segoe UI', 10),
            bg='white',
            anchor='w'
        )
        alamat_label.pack(fill='x', pady=(10, 0))
        
        self.alamat_text = tk.Text(
            form_frame,
            font=('Segoe UI', 10),
            relief='solid',
            borderwidth=1,
            height=3
        )
        self.alamat_text.pack(fill='x', pady=(5, 0))
        
        # No HP
        self.create_label_entry(form_frame, "No. HP:")
        self.no_hp_entry = self.last_entry
        
        # Jenis Kelamin
        jk_label = tk.Label(
            form_frame,
            text="Jenis Kelamin:",
            font=('Segoe UI', 10),
            bg='white',
            anchor='w'
        )
        jk_label.pack(fill='x', pady=(10, 0))
        
        self.jk_var = tk.StringVar(value="Laki-laki")
        jk_frame = tk.Frame(form_frame, bg='white')
        jk_frame.pack(fill='x', pady=(5, 0))
        
        laki_radio = tk.Radiobutton(
            jk_frame,
            text="Laki-laki",
            variable=self.jk_var,
            value="Laki-laki",
            font=('Segoe UI', 10),
            bg='white'
        )
        laki_radio.pack(side='left')
        
        perempuan_radio = tk.Radiobutton(
            jk_frame,
            text="Perempuan",
            variable=self.jk_var,
            value="Perempuan",
            font=('Segoe UI', 10),
            bg='white'
        )
        perempuan_radio.pack(side='left', padx=(20, 0))
        
        # Buttons
        btn_frame = tk.Frame(form_frame, bg='white')
        btn_frame.pack(fill='x', pady=(20, 0))
        
        self.add_btn = tk.Button(
            btn_frame,
            text="➕ Tambah",
            font=('Segoe UI', 9),
            bg='#4caf50',
            fg='white',
            relief='flat',
            cursor='hand2',
            command=self.add_data
        )
        self.add_btn.pack(side='left', padx=(0, 5))
        
        self.update_btn = tk.Button(
            btn_frame,
            text="✏️ Update",
            font=('Segoe UI', 9),
            bg='#2196f3',
            fg='white',
            relief='flat',
            cursor='hand2',
            command=self.update_data
        )
        self.update_btn.pack(side='left', padx=5)
        
        self.delete_btn = tk.Button(
            btn_frame,
            text="🗑️ Hapus",
            font=('Segoe UI', 9),
            bg='#f44336',
            fg='white',
            relief='flat',
            cursor='hand2',
            command=self.delete_data
        )
        self.delete_btn.pack(side='left', padx=5)
        
        self.clear_btn = tk.Button(
            btn_frame,
            text="🔄 Clear",
            font=('Segoe UI', 9),
            bg='#757575',
            fg='white',
            relief='flat',
            cursor='hand2',
            command=self.clear_form
        )
        self.clear_btn.pack(side='left', padx=5)
        
        # Right panel - Table
        right_panel = tk.Frame(container, bg='white', relief='flat')
        right_panel.pack(side='left', fill='both', expand=True)
        
        table_frame = tk.Frame(right_panel, bg='white')
        table_frame.pack(fill='both', expand=True, padx=20, pady=20)
        
        # Search frame
        search_frame = tk.Frame(table_frame, bg='white')
        search_frame.pack(fill='x', pady=(0, 10))
        
        search_label = tk.Label(
            search_frame,
            text="🔍 Cari:",
            font=('Segoe UI', 10),
            bg='white'
        )
        search_label.pack(side='left')
        
        self.search_entry = tk.Entry(
            search_frame,
            font=('Segoe UI', 10),
            relief='solid',
            borderwidth=1
        )
        self.search_entry.pack(side='left', padx=(5, 10), fill='x', expand=True)
        self.search_entry.bind('<KeyRelease>', self.search_data)
        
        refresh_btn = tk.Button(
            search_frame,
            text="🔄 Refresh",
            font=('Segoe UI', 9),
            bg='#1a237e',
            fg='white',
            relief='flat',
            cursor='hand2',
            command=self.load_data
        )
        refresh_btn.pack(side='left')
        
        # Table
        columns = ('ID', 'Nama', 'Alamat', 'No HP', 'Jenis Kelamin')
        self.tree = ttk.Treeview(table_frame, columns=columns, show='headings', height=20)
        
        # Define headings
        self.tree.heading('ID', text='ID')
        self.tree.heading('Nama', text='Nama')
        self.tree.heading('Alamat', text='Alamat')
        self.tree.heading('No HP', text='No HP')
        self.tree.heading('Jenis Kelamin', text='Jenis Kelamin')
        
        # Define column widths
        self.tree.column('ID', width=50, anchor='center')
        self.tree.column('Nama', width=150)
        self.tree.column('Alamat', width=200)
        self.tree.column('No HP', width=120, anchor='center')
        self.tree.column('Jenis Kelamin', width=100, anchor='center')
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(table_frame, orient='vertical', command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        
        self.tree.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
        
        # Bind selection event
        self.tree.bind('<<TreeviewSelect>>', self.on_select)
        
        # Style for treeview
        style = ttk.Style()
        style.configure('Treeview', rowheight=25, font=('Segoe UI', 10))
        style.configure('Treeview.Heading', font=('Segoe UI', 10, 'bold'))
        
    def create_label_entry(self, parent, text, readonly=False):
        """Create label and entry pair"""
        label = tk.Label(
            parent,
            text=text,
            font=('Segoe UI', 10),
            bg='white',
            anchor='w'
        )
        label.pack(fill='x', pady=(10, 0))
        
        entry = tk.Entry(
            parent,
            font=('Segoe UI', 10),
            relief='solid',
            borderwidth=1,
            state='readonly' if readonly else 'normal'
        )
        entry.pack(fill='x', pady=(5, 0), ipady=3)
        self.last_entry = entry
        
    def load_data(self):
        """Load data from database"""
        # Clear existing data
        for item in self.tree.get_children():
            self.tree.delete(item)
            
        # Get data from database
        data = get_all_nasabah()
        
        # Insert data into treeview
        for row in data:
            self.tree.insert('', 'end', values=row)
            
    def search_data(self, event=None):
        """Search nasabah data"""
        keyword = self.search_entry.get().strip()
        
        # Clear existing data
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        if keyword:
            data = search_nasabah(keyword)
        else:
            data = get_all_nasabah()
            
        for row in data:
            self.tree.insert('', 'end', values=row)
            
    def on_select(self, event):
        """Handle treeview selection"""
        selected = self.tree.selection()
        if selected:
            item = self.tree.item(selected[0])
            values = item['values']
            
            self.selected_id = values[0]
            
            # Fill form with selected data
            self.id_entry.config(state='normal')
            self.id_entry.delete(0, tk.END)
            self.id_entry.insert(0, values[0])
            self.id_entry.config(state='readonly')
            
            self.nama_entry.delete(0, tk.END)
            self.nama_entry.insert(0, values[1])
            
            self.alamat_text.delete('1.0', tk.END)
            self.alamat_text.insert('1.0', values[2] if values[2] else '')
            
            self.no_hp_entry.delete(0, tk.END)
            self.no_hp_entry.insert(0, values[3] if values[3] else '')
            
            self.jk_var.set(values[4] if values[4] else 'Laki-laki')
            
    def clear_form(self):
        """Clear form fields"""
        self.selected_id = None
        
        self.id_entry.config(state='normal')
        self.id_entry.delete(0, tk.END)
        self.id_entry.config(state='readonly')
        
        self.nama_entry.delete(0, tk.END)
        self.alamat_text.delete('1.0', tk.END)
        self.no_hp_entry.delete(0, tk.END)
        self.jk_var.set('Laki-laki')
        
        # Clear selection
        self.tree.selection_remove(self.tree.selection())
        
    def validate_form(self):
        """Validate form fields"""
        nama = self.nama_entry.get().strip()
        if not nama:
            messagebox.showwarning("Peringatan", "Nama harus diisi!")
            return False
        return True
        
    def add_data(self):
        """Add new nasabah"""
        if not self.validate_form():
            return
            
        nama = self.nama_entry.get().strip()
        alamat = self.alamat_text.get('1.0', tk.END).strip()
        no_hp = self.no_hp_entry.get().strip()
        jenis_kelamin = self.jk_var.get()
        
        result = add_nasabah(nama, alamat, no_hp, jenis_kelamin)
        
        if result:
            messagebox.showinfo("Sukses", f"Nasabah berhasil ditambahkan dengan ID: {result}")
            self.clear_form()
            self.load_data()
        else:
            messagebox.showerror("Error", "Gagal menambahkan nasabah!")
            
    def update_data(self):
        """Update nasabah data"""
        if self.selected_id is None:
            messagebox.showwarning("Peringatan", "Pilih data yang akan diupdate!")
            return
            
        if not self.validate_form():
            return
            
        nama = self.nama_entry.get().strip()
        alamat = self.alamat_text.get('1.0', tk.END).strip()
        no_hp = self.no_hp_entry.get().strip()
        jenis_kelamin = self.jk_var.get()
        
        if messagebox.askyesno("Konfirmasi", "Apakah Anda yakin ingin mengupdate data ini?"):
            result = update_nasabah(self.selected_id, nama, alamat, no_hp, jenis_kelamin)
            
            if result:
                messagebox.showinfo("Sukses", "Data nasabah berhasil diupdate!")
                self.clear_form()
                self.load_data()
            else:
                messagebox.showerror("Error", "Gagal mengupdate data nasabah!")
                
    def delete_data(self):
        """Delete nasabah"""
        if self.selected_id is None:
            messagebox.showwarning("Peringatan", "Pilih data yang akan dihapus!")
            return
            
        if messagebox.askyesno("Konfirmasi", "Apakah Anda yakin ingin menghapus data ini?\nSemua rekening terkait juga akan dihapus!"):
            result = delete_nasabah(self.selected_id)
            
            if result:
                messagebox.showinfo("Sukses", "Data nasabah berhasil dihapus!")
                self.clear_form()
                self.load_data()
            else:
                messagebox.showerror("Error", "Gagal menghapus data nasabah!")
