"""
Bank Luqman Unggul (BLU) - Aplikasi Perbankan
Main Application Entry Point
"""

import tkinter as tk
from tkinter import ttk, messagebox
from database import init_database, verify_login
from dashboard import Dashboard

class LoginWindow:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Bank Luqman Unggul - Login")
        self.root.geometry("400x500")
        self.root.resizable(False, False)
        self.root.configure(bg='#1a237e')
        
        # Center window
        self.center_window()
        
        self.create_widgets()
        
    def center_window(self):
        """Center the window on screen"""
        self.root.update_idletasks()
        width = self.root.winfo_width()
        height = self.root.winfo_height()
        x = (self.root.winfo_screenwidth() // 2) - (200)
        y = (self.root.winfo_screenheight() // 2) - (250)
        self.root.geometry(f'400x500+{x}+{y}')
        
    def create_widgets(self):
        """Create login form widgets"""
        # Main frame
        main_frame = tk.Frame(self.root, bg='#1a237e')
        main_frame.pack(expand=True, fill='both', padx=30, pady=20)
        
        # Logo/Title
        title_frame = tk.Frame(main_frame, bg='#1a237e')
        title_frame.pack(pady=(0, 20))
        
        logo_label = tk.Label(
            title_frame, 
            text="🏦", 
            font=('Segoe UI', 48),
            bg='#1a237e',
            fg='white'
        )
        logo_label.pack()
        
        title_label = tk.Label(
            title_frame, 
            text="Bank Luqman Unggul", 
            font=('Segoe UI', 18, 'bold'),
            bg='#1a237e',
            fg='white'
        )
        title_label.pack()
        
        subtitle_label = tk.Label(
            title_frame, 
            text="BLU", 
            font=('Segoe UI', 12),
            bg='#1a237e',
            fg='#90caf9'
        )
        subtitle_label.pack()
        
        # Login form frame
        form_frame = tk.Frame(main_frame, bg='white', relief='flat')
        form_frame.pack(fill='x', pady=10)
        
        inner_frame = tk.Frame(form_frame, bg='white')
        inner_frame.pack(padx=20, pady=20)
        
        # Username
        username_label = tk.Label(
            inner_frame, 
            text="Username",
            font=('Segoe UI', 10),
            bg='white',
            anchor='w'
        )
        username_label.pack(fill='x')
        
        self.username_entry = tk.Entry(
            inner_frame, 
            font=('Segoe UI', 11),
            relief='solid',
            borderwidth=1
        )
        self.username_entry.pack(fill='x', pady=(5, 15), ipady=5)
        
        # Password
        password_label = tk.Label(
            inner_frame, 
            text="Password",
            font=('Segoe UI', 10),
            bg='white',
            anchor='w'
        )
        password_label.pack(fill='x')
        
        self.password_entry = tk.Entry(
            inner_frame, 
            font=('Segoe UI', 11),
            relief='solid',
            borderwidth=1,
            show='●'
        )
        self.password_entry.pack(fill='x', pady=(5, 20), ipady=5)
        
        # Buttons frame
        button_frame = tk.Frame(inner_frame, bg='white')
        button_frame.pack(fill='x')
        
        # Login button
        self.login_btn = tk.Button(
            button_frame,
            text="Login",
            font=('Segoe UI', 10, 'bold'),
            bg='#1a237e',
            fg='white',
            relief='flat',
            cursor='hand2',
            command=self.login,
            width=12
        )
        self.login_btn.pack(side='left', padx=(0, 10), ipady=5)
        
        # Exit button
        self.exit_btn = tk.Button(
            button_frame,
            text="Exit",
            font=('Segoe UI', 10),
            bg='#c62828',
            fg='white',
            relief='flat',
            cursor='hand2',
            command=self.root.quit,
            width=12
        )
        self.exit_btn.pack(side='left', ipady=5)
        
        # Bind Enter key
        self.root.bind('<Return>', lambda e: self.login())
        
        # Focus on username entry
        self.username_entry.focus()
        
    def login(self):
        """Handle login button click"""
        username = self.username_entry.get().strip()
        password = self.password_entry.get().strip()
        
        if not username or not password:
            messagebox.showwarning("Peringatan", "Username dan Password harus diisi!")
            return
        
        user = verify_login(username, password)
        
        if user:
            messagebox.showinfo("Sukses", f"Selamat datang, {user[2]}!")
            self.root.destroy()
            # Open dashboard
            dashboard = Dashboard(user)
            dashboard.run()
        else:
            messagebox.showerror("Error", "Username atau Password salah!")
            self.password_entry.delete(0, tk.END)
            
    def run(self):
        """Run the login window"""
        self.root.mainloop()


def main():
    """Main function to start the application"""
    # Initialize database
    print("Initializing database...")
    if not init_database():
        print("Warning: Could not initialize database. Make sure PostgreSQL is running.")
        result = messagebox.askyesno(
            "Database Error",
            "Tidak dapat terhubung ke database PostgreSQL.\n\n"
            "Pastikan:\n"
            "1. PostgreSQL sudah terinstall dan berjalan\n"
            "2. Database 'blu_bank' sudah dibuat\n"
            "3. Konfigurasi di database.py sudah benar\n\n"
            "Lanjutkan tanpa database?"
        )
        if not result:
            return
    
    # Start login window
    app = LoginWindow()
    app.run()


if __name__ == "__main__":
    main()