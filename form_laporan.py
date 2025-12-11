"""
Form Laporan - Reporting Module
Bank Luqman Unggul
"""

import tkinter as tk
from tkinter import ttk, messagebox
from database import (get_laporan_nasabah, get_laporan_saldo, 
                      get_laporan_transaksi_harian, get_laporan_transaksi_bulanan)
from datetime import datetime, date
from tkcalendar import DateEntry

class FormLaporan:
    def __init__(self, parent):
        self.parent = parent
        
        self.create_widgets()
        
    def create_widgets(self):
        """Create form widgets"""
        # Title
        title_frame = tk.Frame(self.parent, bg='#f5f5f5')
        title_frame.pack(fill='x', pady=(0, 15))
        
        title_label = tk.Label(
            title_frame,
            text="📊 Laporan",
            font=('Segoe UI', 18, 'bold'),
            bg='#f5f5f5',
            fg='#1a237e'
        )
        title_label.pack(side='left')
        
        # Main container
        container = tk.Frame(self.parent, bg='#f5f5f5')
        container.pack(fill='both', expand=True)
        
        # Left panel - Report Selection
        left_panel = tk.Frame(container, bg='white', relief='flat', width=300)
        left_panel.pack(side='left', fill='y', padx=(0, 15))
        left_panel.pack_propagate(False)
        
        menu_frame = tk.Frame(left_panel, bg='white')
        menu_frame.pack(fill='both', expand=True, padx=20, pady=20)
        
        # Menu title
        menu_title = tk.Label(
            menu_frame,
            text="Pilih Jenis Laporan",
            font=('Segoe UI', 12, 'bold'),
            bg='white',
            fg='#333'
        )
        menu_title.pack(anchor='w', pady=(0, 15))
        
        # Report buttons
        reports = [
            ("📋 Laporan Data Nasabah", self.show_laporan_nasabah, "#4caf50"),
            ("💳 Laporan Saldo Rekening", self.show_laporan_saldo, "#2196f3"),
            ("📅 Laporan Transaksi Harian", self.show_laporan_harian, "#ff9800"),
            ("📆 Laporan Transaksi Bulanan", self.show_laporan_bulanan, "#9c27b0"),
        ]
        
        for text, command, color in reports:
            btn = tk.Button(
                menu_frame,
                text=text,
                font=('Segoe UI', 10),
                bg=color,
                fg='white',
                relief='flat',
                cursor='hand2',
                command=command,
                anchor='w',
                padx=15
            )
            btn.pack(fill='x', pady=5, ipady=8)
            
        # Date filter section
        sep = ttk.Separator(menu_frame, orient='horizontal')
        sep.pack(fill='x', pady=20)
        
        filter_title = tk.Label(
            menu_frame,
            text="Filter Tanggal",
            font=('Segoe UI', 11, 'bold'),
            bg='white',
            fg='#333'
        )
        filter_title.pack(anchor='w', pady=(0, 10))
        
        # Date picker for daily report
        date_label = tk.Label(
            menu_frame,
            text="Tanggal (Harian):",
            font=('Segoe UI', 10),
            bg='white',
            anchor='w'
        )
        date_label.pack(fill='x', pady=(5, 0))
        
        try:
            self.date_picker = DateEntry(
                menu_frame,
                font=('Segoe UI', 10),
                date_pattern='yyyy-mm-dd',
                background='#1a237e',
                foreground='white',
                borderwidth=1
            )
            self.date_picker.pack(fill='x', pady=(5, 0), ipady=3)
        except:
            # Fallback if tkcalendar not installed
            self.date_picker = tk.Entry(
                menu_frame,
                font=('Segoe UI', 10),
                relief='solid',
                borderwidth=1
            )
            self.date_picker.pack(fill='x', pady=(5, 0), ipady=3)
            self.date_picker.insert(0, date.today().strftime('%Y-%m-%d'))
        
        # Month/Year filter for monthly report
        month_label = tk.Label(
            menu_frame,
            text="Bulan (Bulanan):",
            font=('Segoe UI', 10),
            bg='white',
            anchor='w'
        )
        month_label.pack(fill='x', pady=(15, 0))
        
        month_frame = tk.Frame(menu_frame, bg='white')
        month_frame.pack(fill='x', pady=(5, 0))
        
        self.month_var = tk.StringVar(value=str(datetime.now().month))
        months = [(str(i), str(i)) for i in range(1, 13)]
        month_combo = ttk.Combobox(
            month_frame,
            textvariable=self.month_var,
            values=[m[0] for m in months],
            font=('Segoe UI', 10),
            width=5,
            state='readonly'
        )
        month_combo.pack(side='left')
        
        self.year_var = tk.StringVar(value=str(datetime.now().year))
        years = [str(y) for y in range(2020, 2031)]
        year_combo = ttk.Combobox(
            month_frame,
            textvariable=self.year_var,
            values=years,
            font=('Segoe UI', 10),
            width=8,
            state='readonly'
        )
        year_combo.pack(side='left', padx=(10, 0))
        
        # Right panel - Report Display
        right_panel = tk.Frame(container, bg='white', relief='flat')
        right_panel.pack(side='left', fill='both', expand=True)
        
        self.report_frame = tk.Frame(right_panel, bg='white')
        self.report_frame.pack(fill='both', expand=True, padx=20, pady=20)
        
        # Show default message
        self.show_welcome()
        
    def clear_report(self):
        """Clear report frame"""
        for widget in self.report_frame.winfo_children():
            widget.destroy()
            
    def show_welcome(self):
        """Show welcome message"""
        self.clear_report()
        
        welcome = tk.Label(
            self.report_frame,
            text="📊\n\nPilih jenis laporan dari menu di sebelah kiri",
            font=('Segoe UI', 14),
            bg='white',
            fg='#999'
        )
        welcome.place(relx=0.5, rely=0.5, anchor='center')
        
    def create_report_table(self, title, columns, data, col_widths=None):
        """Create a report table"""
        self.clear_report()
        
        # Title
        title_label = tk.Label(
            self.report_frame,
            text=title,
            font=('Segoe UI', 14, 'bold'),
            bg='white',
            fg='#1a237e'
        )
        title_label.pack(anchor='w', pady=(0, 10))
        
        # Timestamp
        time_label = tk.Label(
            self.report_frame,
            text=f"Dicetak: {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}",
            font=('Segoe UI', 9, 'italic'),
            bg='white',
            fg='#666'
        )
        time_label.pack(anchor='w', pady=(0, 15))
        
        # Summary
        summary_label = tk.Label(
            self.report_frame,
            text=f"Total Data: {len(data)} record",
            font=('Segoe UI', 10),
            bg='white',
            fg='#333'
        )
        summary_label.pack(anchor='w', pady=(0, 10))
        
        # Table frame
        table_container = tk.Frame(self.report_frame, bg='white')
        table_container.pack(fill='both', expand=True)
        
        # Treeview
        tree = ttk.Treeview(table_container, columns=columns, show='headings', height=20)
        
        # Configure columns
        for i, col in enumerate(columns):
            tree.heading(col, text=col)
            width = col_widths[i] if col_widths and i < len(col_widths) else 100
            tree.column(col, width=width, anchor='center' if i == 0 else 'w')
            
        # Scrollbars
        v_scroll = ttk.Scrollbar(table_container, orient='vertical', command=tree.yview)
        h_scroll = ttk.Scrollbar(table_container, orient='horizontal', command=tree.xview)
        tree.configure(yscrollcommand=v_scroll.set, xscrollcommand=h_scroll.set)
        
        # Pack
        tree.pack(side='left', fill='both', expand=True)
        v_scroll.pack(side='right', fill='y')
        
        # Insert data
        for row in data:
            tree.insert('', 'end', values=row)
            
        # Style
        style = ttk.Style()
        style.configure('Treeview', rowheight=25, font=('Segoe UI', 9))
        style.configure('Treeview.Heading', font=('Segoe UI', 9, 'bold'))
        
        return tree
        
    def show_laporan_nasabah(self):
        """Show nasabah report"""
        data = get_laporan_nasabah()
        
        # Format data
        formatted_data = []
        for row in data:
            formatted_row = list(row)
            formatted_row[6] = f"Rp {row[6]:,.2f}"  # Total saldo
            formatted_data.append(formatted_row)
        
        columns = ('ID', 'Nama', 'Alamat', 'No HP', 'Jenis Kelamin', 'Jml Rekening', 'Total Saldo')
        col_widths = [50, 150, 180, 120, 100, 100, 120]
        
        self.create_report_table("Laporan Data Nasabah", columns, formatted_data, col_widths)
        
    def show_laporan_saldo(self):
        """Show saldo report"""
        data = get_laporan_saldo()
        
        # Format data
        formatted_data = []
        total_saldo = 0
        for row in data:
            formatted_row = list(row)
            formatted_row[3] = f"Rp {row[3]:,.2f}"  # Saldo
            if row[4]:
                formatted_row[4] = row[4].strftime('%Y-%m-%d')  # Created at
            formatted_data.append(formatted_row)
            total_saldo += row[3]
        
        columns = ('No Rekening', 'Nama Nasabah', 'Jenis Rekening', 'Saldo', 'Tanggal Buka')
        col_widths = [130, 150, 120, 130, 120]
        
        tree = self.create_report_table("Laporan Saldo Rekening", columns, formatted_data, col_widths)
        
        # Add total
        total_label = tk.Label(
            self.report_frame,
            text=f"Total Saldo Seluruh Rekening: Rp {total_saldo:,.2f}",
            font=('Segoe UI', 11, 'bold'),
            bg='white',
            fg='#1a237e'
        )
        total_label.pack(anchor='e', pady=(10, 0))
        
    def show_laporan_harian(self):
        """Show daily transaction report"""
        try:
            if hasattr(self.date_picker, 'get_date'):
                selected_date = self.date_picker.get_date()
            else:
                selected_date = datetime.strptime(self.date_picker.get(), '%Y-%m-%d').date()
        except:
            messagebox.showerror("Error", "Format tanggal tidak valid! Gunakan format YYYY-MM-DD")
            return
            
        data = get_laporan_transaksi_harian(selected_date)
        
        # Format data
        formatted_data = []
        total_setor = 0
        total_tarik = 0
        total_transfer_in = 0
        total_transfer_out = 0
        
        for row in data:
            formatted_row = list(row)
            if row[3]:
                formatted_row[3] = row[3].strftime('%H:%M:%S')
            formatted_row[4] = f"Rp {row[4]:,.0f}"
            formatted_row[6] = row[6] if row[6] else '-'
            formatted_row[7] = row[7] if row[7] else '-'
            formatted_data.append(formatted_row)
            
            # Calculate totals
            if row[5] == 'Setor Tunai':
                total_setor += row[4]
            elif row[5] == 'Tarik Tunai':
                total_tarik += row[4]
            elif row[5] == 'Transfer Masuk':
                total_transfer_in += row[4]
            elif row[5] == 'Transfer Keluar':
                total_transfer_out += row[4]
        
        columns = ('ID', 'No Rekening', 'Nama', 'Waktu', 'Nominal', 'Jenis', 'Rek. Tujuan', 'Keterangan')
        col_widths = [50, 120, 120, 80, 110, 100, 110, 150]
        
        tree = self.create_report_table(
            f"Laporan Transaksi Harian - {selected_date.strftime('%d %B %Y')}", 
            columns, formatted_data, col_widths
        )
        
        # Summary
        summary_frame = tk.Frame(self.report_frame, bg='#f5f5f5')
        summary_frame.pack(fill='x', pady=(10, 0))
        
        summaries = [
            (f"Total Setor Tunai: Rp {total_setor:,.0f}", "#4caf50"),
            (f"Total Tarik Tunai: Rp {total_tarik:,.0f}", "#ff9800"),
            (f"Total Transfer Masuk: Rp {total_transfer_in:,.0f}", "#2196f3"),
            (f"Total Transfer Keluar: Rp {total_transfer_out:,.0f}", "#f44336"),
        ]
        
        for text, color in summaries:
            lbl = tk.Label(
                summary_frame,
                text=text,
                font=('Segoe UI', 9, 'bold'),
                bg='#f5f5f5',
                fg=color
            )
            lbl.pack(side='left', padx=10, pady=5)
        
    def show_laporan_bulanan(self):
        """Show monthly transaction report"""
        try:
            tahun = int(self.year_var.get())
            bulan = int(self.month_var.get())
        except:
            messagebox.showerror("Error", "Pilih bulan dan tahun!")
            return
            
        data = get_laporan_transaksi_bulanan(tahun, bulan)
        
        # Format data
        formatted_data = []
        total_setor = 0
        total_tarik = 0
        total_transfer_in = 0
        total_transfer_out = 0
        
        for row in data:
            formatted_row = list(row)
            if row[3]:
                formatted_row[3] = row[3].strftime('%Y-%m-%d %H:%M')
            formatted_row[4] = f"Rp {row[4]:,.0f}"
            formatted_row[6] = row[6] if row[6] else '-'
            formatted_row[7] = row[7] if row[7] else '-'
            formatted_data.append(formatted_row)
            
            # Calculate totals
            if row[5] == 'Setor Tunai':
                total_setor += row[4]
            elif row[5] == 'Tarik Tunai':
                total_tarik += row[4]
            elif row[5] == 'Transfer Masuk':
                total_transfer_in += row[4]
            elif row[5] == 'Transfer Keluar':
                total_transfer_out += row[4]
        
        # Month names
        month_names = ['', 'Januari', 'Februari', 'Maret', 'April', 'Mei', 'Juni',
                       'Juli', 'Agustus', 'September', 'Oktober', 'November', 'Desember']
        
        columns = ('ID', 'No Rekening', 'Nama', 'Tanggal', 'Nominal', 'Jenis', 'Rek. Tujuan', 'Keterangan')
        col_widths = [50, 120, 120, 130, 110, 100, 110, 150]
        
        tree = self.create_report_table(
            f"Laporan Transaksi Bulanan - {month_names[bulan]} {tahun}", 
            columns, formatted_data, col_widths
        )
        
        # Summary
        summary_frame = tk.Frame(self.report_frame, bg='#f5f5f5')
        summary_frame.pack(fill='x', pady=(10, 0))
        
        summaries = [
            (f"Total Setor: Rp {total_setor:,.0f}", "#4caf50"),
            (f"Total Tarik: Rp {total_tarik:,.0f}", "#ff9800"),
            (f"Transfer Masuk: Rp {total_transfer_in:,.0f}", "#2196f3"),
            (f"Transfer Keluar: Rp {total_transfer_out:,.0f}", "#f44336"),
        ]
        
        for text, color in summaries:
            lbl = tk.Label(
                summary_frame,
                text=text,
                font=('Segoe UI', 9, 'bold'),
                bg='#f5f5f5',
                fg=color
            )
            lbl.pack(side='left', padx=10, pady=5)
