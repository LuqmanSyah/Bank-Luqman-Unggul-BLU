"""
Dashboard Module - Menu Utama Bank Luqman Unggul
"""

import tkinter as tk
from tkinter import ttk, messagebox

class Dashboard:
    def __init__(self, user):
        self.user = user
        self.root = tk.Tk()
        self.root.title("Bank Luqman Unggul - Dashboard")
        self.root.geometry("1200x700")
        self.root.configure(bg='#f5f5f5')
        
        # Center window
        self.center_window()
        
        self.create_widgets()
        
    def center_window(self):
        """Center the window on screen"""
        self.root.update_idletasks()
        x = (self.root.winfo_screenwidth() // 2) - (600)
        y = (self.root.winfo_screenheight() // 2) - (350)
        self.root.geometry(f'1200x700+{x}+{y}')
        
    def create_widgets(self):
        """Create dashboard widgets"""
        # Header
        self.create_header()
        
        # Sidebar
        self.create_sidebar()
        
        # Main content area
        self.create_main_content()
        
        # Show welcome page by default
        self.show_welcome()
        
    def create_header(self):
        """Create header section"""
        header_frame = tk.Frame(self.root, bg='#1a237e', height=60)
        header_frame.pack(fill='x')
        header_frame.pack_propagate(False)
        
        # Logo and title
        title_frame = tk.Frame(header_frame, bg='#1a237e')
        title_frame.pack(side='left', padx=20, pady=10)
        
        logo_label = tk.Label(
            title_frame,
            text="🏦 Bank Luqman Unggul",
            font=('Segoe UI', 16, 'bold'),
            bg='#1a237e',
            fg='white'
        )
        logo_label.pack(side='left')
        
        # User info and logout
        user_frame = tk.Frame(header_frame, bg='#1a237e')
        user_frame.pack(side='right', padx=20, pady=10)
        
        user_label = tk.Label(
            user_frame,
            text=f"👤 {self.user[2]}",
            font=('Segoe UI', 11),
            bg='#1a237e',
            fg='white'
        )
        user_label.pack(side='left', padx=(0, 15))
        
        logout_btn = tk.Button(
            user_frame,
            text="Logout",
            font=('Segoe UI', 9),
            bg='#c62828',
            fg='white',
            relief='flat',
            cursor='hand2',
            command=self.logout
        )
        logout_btn.pack(side='left')
        
    def create_sidebar(self):
        """Create sidebar navigation"""
        self.sidebar_frame = tk.Frame(self.root, bg='#283593', width=220)
        self.sidebar_frame.pack(side='left', fill='y')
        self.sidebar_frame.pack_propagate(False)
        
        # Menu items
        menu_items = [
            ("🏠 Dashboard", self.show_welcome),
            ("👥 Data Nasabah", self.show_nasabah),
            ("💳 Rekening", self.show_rekening),
            ("💰 Transaksi", self.show_transaksi),
            ("📊 Laporan", self.show_laporan),
        ]
        
        # Menu title
        menu_title = tk.Label(
            self.sidebar_frame,
            text="MENU UTAMA",
            font=('Segoe UI', 10, 'bold'),
            bg='#283593',
            fg='#90caf9',
            anchor='w'
        )
        menu_title.pack(fill='x', padx=20, pady=(20, 10))
        
        # Menu buttons
        self.menu_buttons = []
        for text, command in menu_items:
            btn = tk.Button(
                self.sidebar_frame,
                text=text,
                font=('Segoe UI', 11),
                bg='#283593',
                fg='white',
                relief='flat',
                anchor='w',
                cursor='hand2',
                command=command,
                activebackground='#3949ab',
                activeforeground='white',
                padx=20,
                pady=10
            )
            btn.pack(fill='x')
            self.menu_buttons.append(btn)
            
            # Hover effects
            btn.bind('<Enter>', lambda e, b=btn: b.config(bg='#3949ab'))
            btn.bind('<Leave>', lambda e, b=btn: b.config(bg='#283593'))
            
    def create_main_content(self):
        """Create main content area"""
        self.main_frame = tk.Frame(self.root, bg='#f5f5f5')
        self.main_frame.pack(side='left', fill='both', expand=True)
        
        # Content container
        self.content_frame = tk.Frame(self.main_frame, bg='#f5f5f5')
        self.content_frame.pack(fill='both', expand=True, padx=20, pady=20)
        
    def clear_content(self):
        """Clear the content frame"""
        for widget in self.content_frame.winfo_children():
            widget.destroy()
            
    def show_welcome(self):
        """Show welcome page"""
        self.clear_content()
        
        # Welcome card
        card = tk.Frame(self.content_frame, bg='white', relief='flat')
        card.pack(fill='both', expand=True)
        
        inner = tk.Frame(card, bg='white')
        inner.place(relx=0.5, rely=0.5, anchor='center')
        
        welcome_icon = tk.Label(
            inner,
            text="🏦",
            font=('Segoe UI', 72),
            bg='white'
        )
        welcome_icon.pack(pady=(0, 20))
        
        welcome_text = tk.Label(
            inner,
            text=f"Selamat Datang di Bank Luqman Unggul",
            font=('Segoe UI', 24, 'bold'),
            bg='white',
            fg='#1a237e'
        )
        welcome_text.pack()
        
        user_text = tk.Label(
            inner,
            text=f"Login sebagai: {self.user[2]}",
            font=('Segoe UI', 14),
            bg='white',
            fg='#666'
        )
        user_text.pack(pady=(10, 20))
        
        info_text = tk.Label(
            inner,
            text="Pilih menu di sebelah kiri untuk memulai",
            font=('Segoe UI', 12),
            bg='white',
            fg='#999'
        )
        info_text.pack()
        
    def show_nasabah(self):
        """Show nasabah management form"""
        self.clear_content()
        from form_nasabah import FormNasabah
        FormNasabah(self.content_frame)
        
    def show_rekening(self):
        """Show rekening management form"""
        self.clear_content()
        from form_rekening import FormRekening
        FormRekening(self.content_frame)
        
    def show_transaksi(self):
        """Show transaksi form"""
        self.clear_content()
        from form_transaksi import FormTransaksi
        FormTransaksi(self.content_frame)
        
    def show_laporan(self):
        """Show laporan form"""
        self.clear_content()
        from form_laporan import FormLaporan
        FormLaporan(self.content_frame)
        
    def logout(self):
        """Handle logout"""
        if messagebox.askyesno("Konfirmasi", "Apakah Anda yakin ingin logout?"):
            self.root.destroy()
            # Restart login window
            from main import LoginWindow
            app = LoginWindow()
            app.run()
            
    def run(self):
        """Run the dashboard"""
        self.root.mainloop()
