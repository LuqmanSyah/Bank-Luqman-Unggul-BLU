"""
Form Rekening - CRUD Data Rekening
Bank Luqman Unggul
"""

import tkinter as tk
from tkinter import ttk, messagebox
from database import (get_all_rekening, add_rekening, update_rekening, 
                      delete_rekening, get_nasabah_for_dropdown)
import random
import string

class FormRekening:
    def __init__(self, parent):
        self.parent = parent
        self.selected_norek = None
        self.nasabah_list = []
        
        self.create_widgets()
        self.load_nasabah_dropdown()
        self.load_data()
        
    def create_widgets(self):
        """Create form widgets"""
        # Title
        title_frame = tk.Frame(self.parent, bg='#f5f5f5')
        title_frame.pack(fill='x', pady=(0, 15))
        
        title_label = tk.Label(
            title_frame,
            text="💳 Data Rekening",
            font=('Segoe UI', 18, 'bold'),
            bg='#f5f5f5',
            fg='#1a237e'
        )
        title_label.pack(side='left')
        
        # Main container
        container = tk.Frame(self.parent, bg='#f5f5f5')
        container.pack(fill='both', expand=True)
        
        # Left panel - Form
        left_panel = tk.Frame(container, bg='white', relief='flat', width=380)
        left_panel.pack(side='left', fill='y', padx=(0, 15))
        left_panel.pack_propagate(False)
        
        form_frame = tk.Frame(left_panel, bg='white')
        form_frame.pack(fill='both', expand=True, padx=20, pady=20)
        
        # Form title
        form_title = tk.Label(
            form_frame,
            text="Form Input Rekening",
            font=('Segoe UI', 12, 'bold'),
            bg='white',
            fg='#333'
        )
        form_title.pack(anchor='w', pady=(0, 15))
        
        # No Rekening
        norek_frame = tk.Frame(form_frame, bg='white')
        norek_frame.pack(fill='x', pady=(10, 0))
        
        norek_label = tk.Label(
            norek_frame,
            text="No. Rekening:",
            font=('Segoe UI', 10),
            bg='white',
            anchor='w'
        )
        norek_label.pack(fill='x')
        
        entry_frame = tk.Frame(norek_frame, bg='white')
        entry_frame.pack(fill='x', pady=(5, 0))
        
        self.norek_entry = tk.Entry(
            entry_frame,
            font=('Segoe UI', 10),
            relief='solid',
            borderwidth=1
        )
        self.norek_entry.pack(side='left', fill='x', expand=True, ipady=3)
        
        generate_btn = tk.Button(
            entry_frame,
            text="Generate",
            font=('Segoe UI', 8),
            bg='#1a237e',
            fg='white',
            relief='flat',
            cursor='hand2',
            command=self.generate_norek
        )
        generate_btn.pack(side='left', padx=(5, 0))
        
        # ID Nasabah (Dropdown)
        nasabah_label = tk.Label(
            form_frame,
            text="Nasabah:",
            font=('Segoe UI', 10),
            bg='white',
            anchor='w'
        )
        nasabah_label.pack(fill='x', pady=(10, 0))
        
        self.nasabah_var = tk.StringVar()
        self.nasabah_combo = ttk.Combobox(
            form_frame,
            textvariable=self.nasabah_var,
            font=('Segoe UI', 10),
            state='readonly'
        )
        self.nasabah_combo.pack(fill='x', pady=(5, 0), ipady=3)
        
        # Saldo Awal
        saldo_label = tk.Label(
            form_frame,
            text="Saldo Awal:",
            font=('Segoe UI', 10),
            bg='white',
            anchor='w'
        )
        saldo_label.pack(fill='x', pady=(10, 0))
        
        self.saldo_entry = tk.Entry(
            form_frame,
            font=('Segoe UI', 10),
            relief='solid',
            borderwidth=1
        )
        self.saldo_entry.pack(fill='x', pady=(5, 0), ipady=3)
        self.saldo_entry.insert(0, "0")
        
        # Jenis Rekening
        jenis_label = tk.Label(
            form_frame,
            text="Jenis Rekening:",
            font=('Segoe UI', 10),
            bg='white',
            anchor='w'
        )
        jenis_label.pack(fill='x', pady=(10, 0))
        
        self.jenis_var = tk.StringVar(value="Tabungan")
        jenis_frame = tk.Frame(form_frame, bg='white')
        jenis_frame.pack(fill='x', pady=(5, 0))
        
        for jenis in ["Tabungan", "Giro", "Deposito"]:
            radio = tk.Radiobutton(
                jenis_frame,
                text=jenis,
                variable=self.jenis_var,
                value=jenis,
                font=('Segoe UI', 10),
                bg='white'
            )
            radio.pack(side='left', padx=(0, 15))
        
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
        
        # Table header
        header_frame = tk.Frame(table_frame, bg='white')
        header_frame.pack(fill='x', pady=(0, 10))
        
        table_title = tk.Label(
            header_frame,
            text="Daftar Rekening",
            font=('Segoe UI', 12, 'bold'),
            bg='white',
            fg='#333'
        )
        table_title.pack(side='left')
        
        refresh_btn = tk.Button(
            header_frame,
            text="🔄 Refresh",
            font=('Segoe UI', 9),
            bg='#1a237e',
            fg='white',
            relief='flat',
            cursor='hand2',
            command=self.load_data
        )
        refresh_btn.pack(side='right')
        
        # Table
        columns = ('No Rekening', 'ID Nasabah', 'Nama Nasabah', 'Saldo', 'Jenis')
        self.tree = ttk.Treeview(table_frame, columns=columns, show='headings', height=18)
        
        # Define headings
        self.tree.heading('No Rekening', text='No Rekening')
        self.tree.heading('ID Nasabah', text='ID Nasabah')
        self.tree.heading('Nama Nasabah', text='Nama Nasabah')
        self.tree.heading('Saldo', text='Saldo')
        self.tree.heading('Jenis', text='Jenis')
        
        # Define column widths
        self.tree.column('No Rekening', width=130, anchor='center')
        self.tree.column('ID Nasabah', width=80, anchor='center')
        self.tree.column('Nama Nasabah', width=150)
        self.tree.column('Saldo', width=120, anchor='e')
        self.tree.column('Jenis', width=100, anchor='center')
        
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
        
    def generate_norek(self):
        """Generate random account number"""
        # Format: BLU + 10 digit angka
        digits = ''.join(random.choices(string.digits, k=10))
        norek = f"BLU{digits}"
        self.norek_entry.delete(0, tk.END)
        self.norek_entry.insert(0, norek)
        
    def load_nasabah_dropdown(self):
        """Load nasabah data for dropdown"""
        self.nasabah_list = get_nasabah_for_dropdown()
        values = [f"{n[0]} - {n[1]}" for n in self.nasabah_list]
        self.nasabah_combo['values'] = values
        
    def load_data(self):
        """Load data from database"""
        # Refresh nasabah dropdown
        self.load_nasabah_dropdown()
        
        # Clear existing data
        for item in self.tree.get_children():
            self.tree.delete(item)
            
        # Get data from database
        data = get_all_rekening()
        
        # Insert data into treeview
        for row in data:
            # Format saldo as currency
            formatted_row = list(row)
            formatted_row[3] = f"Rp {row[3]:,.2f}"
            self.tree.insert('', 'end', values=formatted_row)
            
    def on_select(self, event):
        """Handle treeview selection"""
        selected = self.tree.selection()
        if selected:
            item = self.tree.item(selected[0])
            values = item['values']
            
            self.selected_norek = values[0]
            
            # Fill form with selected data
            self.norek_entry.config(state='normal')
            self.norek_entry.delete(0, tk.END)
            self.norek_entry.insert(0, values[0])
            self.norek_entry.config(state='readonly')
            
            # Set nasabah dropdown
            for i, n in enumerate(self.nasabah_list):
                if n[0] == values[1]:
                    self.nasabah_combo.current(i)
                    break
                    
            # Saldo (remove formatting)
            saldo_str = str(values[3]).replace('Rp ', '').replace(',', '')
            self.saldo_entry.delete(0, tk.END)
            self.saldo_entry.insert(0, saldo_str)
            self.saldo_entry.config(state='readonly')  # Saldo tidak bisa diedit langsung
            
            self.jenis_var.set(values[4])
            
    def clear_form(self):
        """Clear form fields"""
        self.selected_norek = None
        
        self.norek_entry.config(state='normal')
        self.norek_entry.delete(0, tk.END)
        
        self.nasabah_var.set('')
        
        self.saldo_entry.config(state='normal')
        self.saldo_entry.delete(0, tk.END)
        self.saldo_entry.insert(0, "0")
        
        self.jenis_var.set('Tabungan')
        
        # Clear selection
        self.tree.selection_remove(self.tree.selection())
        
    def validate_form(self):
        """Validate form fields"""
        norek = self.norek_entry.get().strip()
        if not norek:
            messagebox.showwarning("Peringatan", "No. Rekening harus diisi!")
            return False
            
        if not self.nasabah_var.get():
            messagebox.showwarning("Peringatan", "Nasabah harus dipilih!")
            return False
            
        try:
            saldo = float(self.saldo_entry.get().strip())
            if saldo < 0:
                messagebox.showwarning("Peringatan", "Saldo tidak boleh negatif!")
                return False
        except ValueError:
            messagebox.showwarning("Peringatan", "Saldo harus berupa angka!")
            return False
            
        return True
        
    def add_data(self):
        """Add new rekening"""
        if not self.validate_form():
            return
            
        norek = self.norek_entry.get().strip()
        
        # Get nasabah ID from selection
        nasabah_selection = self.nasabah_var.get()
        id_nasabah = int(nasabah_selection.split(' - ')[0])
        
        saldo = float(self.saldo_entry.get().strip())
        jenis = self.jenis_var.get()
        
        result = add_rekening(norek, id_nasabah, saldo, jenis)
        
        if result:
            messagebox.showinfo("Sukses", f"Rekening {norek} berhasil dibuat!")
            self.clear_form()
            self.load_data()
        else:
            messagebox.showerror("Error", "Gagal membuat rekening! No. Rekening mungkin sudah ada.")
            
    def update_data(self):
        """Update rekening data"""
        if self.selected_norek is None:
            messagebox.showwarning("Peringatan", "Pilih data yang akan diupdate!")
            return
            
        # Get nasabah ID from selection
        nasabah_selection = self.nasabah_var.get()
        if not nasabah_selection:
            messagebox.showwarning("Peringatan", "Nasabah harus dipilih!")
            return
            
        id_nasabah = int(nasabah_selection.split(' - ')[0])
        jenis = self.jenis_var.get()
        
        if messagebox.askyesno("Konfirmasi", "Apakah Anda yakin ingin mengupdate data ini?"):
            result = update_rekening(self.selected_norek, id_nasabah, jenis)
            
            if result:
                messagebox.showinfo("Sukses", "Data rekening berhasil diupdate!")
                self.clear_form()
                self.load_data()
            else:
                messagebox.showerror("Error", "Gagal mengupdate data rekening!")
                
    def delete_data(self):
        """Delete rekening"""
        if self.selected_norek is None:
            messagebox.showwarning("Peringatan", "Pilih data yang akan dihapus!")
            return
            
        if messagebox.askyesno("Konfirmasi", "Apakah Anda yakin ingin menghapus rekening ini?\nSemua transaksi terkait juga akan dihapus!"):
            result = delete_rekening(self.selected_norek)
            
            if result:
                messagebox.showinfo("Sukses", "Rekening berhasil dihapus!")
                self.clear_form()
                self.load_data()
            else:
                messagebox.showerror("Error", "Gagal menghapus rekening!")
