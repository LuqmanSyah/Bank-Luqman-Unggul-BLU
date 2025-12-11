"""
Form Transaksi - Setor, Tarik, Transfer
Bank Luqman Unggul
"""

import tkinter as tk
from tkinter import ttk, messagebox
from database import (setor_tunai, tarik_tunai, transfer, 
                      get_all_transaksi, get_rekening_for_dropdown, get_rekening_by_no)
from datetime import datetime

class FormTransaksi:
    def __init__(self, parent):
        self.parent = parent
        self.rekening_list = []
        
        self.create_widgets()
        self.load_rekening_dropdown()
        self.load_data()
        
    def create_widgets(self):
        """Create form widgets"""
        # Title
        title_frame = tk.Frame(self.parent, bg='#f5f5f5')
        title_frame.pack(fill='x', pady=(0, 15))
        
        title_label = tk.Label(
            title_frame,
            text="💰 Transaksi",
            font=('Segoe UI', 18, 'bold'),
            bg='#f5f5f5',
            fg='#1a237e'
        )
        title_label.pack(side='left')
        
        # Main container
        container = tk.Frame(self.parent, bg='#f5f5f5')
        container.pack(fill='both', expand=True)
        
        # Left panel - Transaction Form
        left_panel = tk.Frame(container, bg='white', relief='flat', width=400)
        left_panel.pack(side='left', fill='y', padx=(0, 15))
        left_panel.pack_propagate(False)
        
        form_frame = tk.Frame(left_panel, bg='white')
        form_frame.pack(fill='both', expand=True, padx=20, pady=20)
        
        # Transaction type selection
        type_label = tk.Label(
            form_frame,
            text="Jenis Transaksi:",
            font=('Segoe UI', 11, 'bold'),
            bg='white',
            fg='#333'
        )
        type_label.pack(anchor='w', pady=(0, 10))
        
        self.trans_type = tk.StringVar(value="Setor Tunai")
        
        type_frame = tk.Frame(form_frame, bg='white')
        type_frame.pack(fill='x', pady=(0, 15))
        
        types = [("Setor Tunai", "#4caf50"), ("Tarik Tunai", "#ff9800"), ("Transfer", "#2196f3")]
        
        for text, color in types:
            radio = tk.Radiobutton(
                type_frame,
                text=text,
                variable=self.trans_type,
                value=text,
                font=('Segoe UI', 10),
                bg='white',
                command=self.on_type_change
            )
            radio.pack(side='left', padx=(0, 15))
        
        # Separator
        sep = ttk.Separator(form_frame, orient='horizontal')
        sep.pack(fill='x', pady=10)
        
        # No Rekening (Source)
        source_label = tk.Label(
            form_frame,
            text="No. Rekening:",
            font=('Segoe UI', 10),
            bg='white',
            anchor='w'
        )
        source_label.pack(fill='x', pady=(10, 0))
        
        self.source_var = tk.StringVar()
        self.source_combo = ttk.Combobox(
            form_frame,
            textvariable=self.source_var,
            font=('Segoe UI', 10),
            state='readonly'
        )
        self.source_combo.pack(fill='x', pady=(5, 0), ipady=3)
        self.source_combo.bind('<<ComboboxSelected>>', self.on_source_select)
        
        # Saldo Info
        self.saldo_label = tk.Label(
            form_frame,
            text="Saldo: Rp 0",
            font=('Segoe UI', 10, 'italic'),
            bg='white',
            fg='#666',
            anchor='w'
        )
        self.saldo_label.pack(fill='x', pady=(5, 0))
        
        # No Rekening Tujuan (for transfer)
        self.dest_label = tk.Label(
            form_frame,
            text="No. Rekening Tujuan:",
            font=('Segoe UI', 10),
            bg='white',
            anchor='w'
        )
        
        self.dest_var = tk.StringVar()
        self.dest_combo = ttk.Combobox(
            form_frame,
            textvariable=self.dest_var,
            font=('Segoe UI', 10),
            state='readonly'
        )
        
        # Nominal
        nominal_label = tk.Label(
            form_frame,
            text="Nominal:",
            font=('Segoe UI', 10),
            bg='white',
            anchor='w'
        )
        nominal_label.pack(fill='x', pady=(10, 0))
        
        nominal_frame = tk.Frame(form_frame, bg='white')
        nominal_frame.pack(fill='x', pady=(5, 0))
        
        rp_label = tk.Label(
            nominal_frame,
            text="Rp",
            font=('Segoe UI', 10),
            bg='white'
        )
        rp_label.pack(side='left')
        
        self.nominal_entry = tk.Entry(
            nominal_frame,
            font=('Segoe UI', 10),
            relief='solid',
            borderwidth=1
        )
        self.nominal_entry.pack(side='left', fill='x', expand=True, padx=(5, 0), ipady=3)
        
        # Quick amount buttons
        quick_frame = tk.Frame(form_frame, bg='white')
        quick_frame.pack(fill='x', pady=(10, 0))
        
        amounts = [50000, 100000, 200000, 500000, 1000000]
        for amount in amounts:
            btn = tk.Button(
                quick_frame,
                text=f"{amount//1000}K",
                font=('Segoe UI', 8),
                bg='#e3f2fd',
                fg='#1a237e',
                relief='flat',
                cursor='hand2',
                command=lambda a=amount: self.set_nominal(a)
            )
            btn.pack(side='left', padx=2)
        
        # Keterangan
        ket_label = tk.Label(
            form_frame,
            text="Keterangan:",
            font=('Segoe UI', 10),
            bg='white',
            anchor='w'
        )
        ket_label.pack(fill='x', pady=(15, 0))
        
        self.ket_entry = tk.Entry(
            form_frame,
            font=('Segoe UI', 10),
            relief='solid',
            borderwidth=1
        )
        self.ket_entry.pack(fill='x', pady=(5, 0), ipady=3)
        
        # Process button
        self.process_btn = tk.Button(
            form_frame,
            text="💳 PROSES TRANSAKSI",
            font=('Segoe UI', 11, 'bold'),
            bg='#4caf50',
            fg='white',
            relief='flat',
            cursor='hand2',
            command=self.process_transaction
        )
        self.process_btn.pack(fill='x', pady=(20, 0), ipady=10)
        
        # Clear button
        clear_btn = tk.Button(
            form_frame,
            text="🔄 Reset Form",
            font=('Segoe UI', 9),
            bg='#757575',
            fg='white',
            relief='flat',
            cursor='hand2',
            command=self.clear_form
        )
        clear_btn.pack(fill='x', pady=(10, 0), ipady=5)
        
        # Right panel - Transaction History
        right_panel = tk.Frame(container, bg='white', relief='flat')
        right_panel.pack(side='left', fill='both', expand=True)
        
        table_frame = tk.Frame(right_panel, bg='white')
        table_frame.pack(fill='both', expand=True, padx=20, pady=20)
        
        # Table header
        header_frame = tk.Frame(table_frame, bg='white')
        header_frame.pack(fill='x', pady=(0, 10))
        
        table_title = tk.Label(
            header_frame,
            text="Riwayat Transaksi",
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
        columns = ('ID', 'No Rekening', 'Nama', 'Tanggal', 'Nominal', 'Jenis', 'Rek. Tujuan')
        self.tree = ttk.Treeview(table_frame, columns=columns, show='headings', height=18)
        
        # Define headings
        self.tree.heading('ID', text='ID')
        self.tree.heading('No Rekening', text='No Rekening')
        self.tree.heading('Nama', text='Nama')
        self.tree.heading('Tanggal', text='Tanggal')
        self.tree.heading('Nominal', text='Nominal')
        self.tree.heading('Jenis', text='Jenis')
        self.tree.heading('Rek. Tujuan', text='Rek. Tujuan')
        
        # Define column widths
        self.tree.column('ID', width=50, anchor='center')
        self.tree.column('No Rekening', width=110, anchor='center')
        self.tree.column('Nama', width=100)
        self.tree.column('Tanggal', width=130, anchor='center')
        self.tree.column('Nominal', width=100, anchor='e')
        self.tree.column('Jenis', width=100, anchor='center')
        self.tree.column('Rek. Tujuan', width=100, anchor='center')
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(table_frame, orient='vertical', command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        
        self.tree.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
        
        # Style for treeview
        style = ttk.Style()
        style.configure('Treeview', rowheight=25, font=('Segoe UI', 9))
        style.configure('Treeview.Heading', font=('Segoe UI', 9, 'bold'))
        
    def on_type_change(self):
        """Handle transaction type change"""
        trans_type = self.trans_type.get()
        
        if trans_type == "Transfer":
            # Show destination field
            self.dest_label.pack(fill='x', pady=(10, 0), after=self.saldo_label)
            self.dest_combo.pack(fill='x', pady=(5, 0), after=self.dest_label)
            self.process_btn.config(bg='#2196f3')
        else:
            # Hide destination field
            self.dest_label.pack_forget()
            self.dest_combo.pack_forget()
            
            if trans_type == "Setor Tunai":
                self.process_btn.config(bg='#4caf50')
            else:
                self.process_btn.config(bg='#ff9800')
                
    def load_rekening_dropdown(self):
        """Load rekening data for dropdowns"""
        self.rekening_list = get_rekening_for_dropdown()
        values = [f"{r[0]} - {r[1]} (Rp {r[2]:,.0f})" for r in self.rekening_list]
        self.source_combo['values'] = values
        self.dest_combo['values'] = values
        
    def on_source_select(self, event=None):
        """Handle source rekening selection"""
        selection = self.source_var.get()
        if selection:
            norek = selection.split(' - ')[0]
            rek = get_rekening_by_no(norek)
            if rek:
                self.saldo_label.config(text=f"Saldo: Rp {rek[2]:,.2f}")
                
    def set_nominal(self, amount):
        """Set nominal from quick button"""
        self.nominal_entry.delete(0, tk.END)
        self.nominal_entry.insert(0, str(amount))
        
    def load_data(self):
        """Load transaction history"""
        # Refresh rekening dropdown
        self.load_rekening_dropdown()
        
        # Clear existing data
        for item in self.tree.get_children():
            self.tree.delete(item)
            
        # Get data from database
        data = get_all_transaksi()
        
        # Insert data into treeview
        for row in data:
            formatted_row = list(row)
            # Format tanggal
            if row[3]:
                formatted_row[3] = row[3].strftime('%Y-%m-%d %H:%M')
            # Format nominal
            formatted_row[4] = f"Rp {row[4]:,.0f}"
            # Handle null rek tujuan
            formatted_row[6] = row[6] if row[6] else '-'
            self.tree.insert('', 'end', values=formatted_row[:7])
            
    def clear_form(self):
        """Clear form fields"""
        self.trans_type.set("Setor Tunai")
        self.source_var.set('')
        self.dest_var.set('')
        self.nominal_entry.delete(0, tk.END)
        self.ket_entry.delete(0, tk.END)
        self.saldo_label.config(text="Saldo: Rp 0")
        self.on_type_change()
        
    def validate_form(self):
        """Validate form fields"""
        if not self.source_var.get():
            messagebox.showwarning("Peringatan", "Pilih No. Rekening!")
            return False
            
        try:
            nominal = float(self.nominal_entry.get().strip())
            if nominal <= 0:
                messagebox.showwarning("Peringatan", "Nominal harus lebih dari 0!")
                return False
        except ValueError:
            messagebox.showwarning("Peringatan", "Nominal harus berupa angka!")
            return False
            
        if self.trans_type.get() == "Transfer":
            if not self.dest_var.get():
                messagebox.showwarning("Peringatan", "Pilih No. Rekening Tujuan!")
                return False
            if self.source_var.get().split(' - ')[0] == self.dest_var.get().split(' - ')[0]:
                messagebox.showwarning("Peringatan", "Rekening asal dan tujuan tidak boleh sama!")
                return False
                
        return True
        
    def process_transaction(self):
        """Process the transaction"""
        if not self.validate_form():
            return
            
        trans_type = self.trans_type.get()
        norek = self.source_var.get().split(' - ')[0]
        nominal = float(self.nominal_entry.get().strip())
        keterangan = self.ket_entry.get().strip()
        
        # Confirmation
        if not messagebox.askyesno("Konfirmasi", 
            f"Apakah Anda yakin ingin melakukan {trans_type}?\n"
            f"Rekening: {norek}\n"
            f"Nominal: Rp {nominal:,.0f}"):
            return
        
        if trans_type == "Setor Tunai":
            success, message = setor_tunai(norek, nominal, keterangan)
        elif trans_type == "Tarik Tunai":
            success, message = tarik_tunai(norek, nominal, keterangan)
        else:  # Transfer
            norek_tujuan = self.dest_var.get().split(' - ')[0]
            success, message = transfer(norek, norek_tujuan, nominal, keterangan)
            
        if success:
            messagebox.showinfo("Sukses", f"{trans_type} berhasil!\n\n{message}")
            self.clear_form()
            self.load_data()
        else:
            messagebox.showerror("Error", f"Transaksi gagal!\n\n{message}")
