"""
gui/login_page.py - Login and registration interface
Handles user authentication UI
"""

import tkinter as tk
from tkinter import messagebox
from user_manager import UserManager
from gui.trading_page import TradingPage

class LoginPage:
    """Login and registration page interface"""
    
    def __init__(self, root):
        self.root = root
        self.user_manager = UserManager()
        self.create_login_ui()
    
    def create_login_ui(self):
        """Create the login page interface"""
        # Clear window
        for widget in self.root.winfo_children():
            widget.destroy()
        
        # Login frame
        login_frame = tk.Frame(self.root, bg='#2d2d44', padx=50, pady=50)
        login_frame.place(relx=0.5, rely=0.5, anchor='center')
        
        # Title
        tk.Label(
            login_frame, 
            text="Stock Trading Platform", 
            font=('Arial', 24, 'bold'),
            bg='#2d2d44', 
            fg='#00ff88'
        ).pack(pady=20)
        
        # Username
        tk.Label(
            login_frame, 
            text="Username:", 
            font=('Arial', 12),
            bg='#2d2d44', 
            fg='white'
        ).pack(pady=5)
        
        self.username_entry = tk.Entry(login_frame, font=('Arial', 12), width=30)
        self.username_entry.pack(pady=5)
        
        # Password
        tk.Label(
            login_frame, 
            text="Password:", 
            font=('Arial', 12),
            bg='#2d2d44', 
            fg='white'
        ).pack(pady=5)
        
        self.password_entry = tk.Entry(
            login_frame, 
            font=('Arial', 12), 
            width=30, 
            show='*'
        )
        self.password_entry.pack(pady=5)
        
        # Bind Enter key to login
        self.password_entry.bind('<Return>', lambda e: self.login())
        
        # Buttons
        btn_frame = tk.Frame(login_frame, bg='#2d2d44')
        btn_frame.pack(pady=20)
        
        tk.Button(
            btn_frame, 
            text="Login", 
            font=('Arial', 12), 
            bg='#00ff88',
            fg='black', 
            width=12, 
            command=self.login
        ).pack(side='left', padx=5)
        
        tk.Button(
            btn_frame, 
            text="Register", 
            font=('Arial', 12), 
            bg='#4444ff',
            fg='white', 
            width=12, 
            command=self.register
        ).pack(side='left', padx=5)
        
        # Demo info
        tk.Label(
            login_frame, 
            text="Demo: username='demo', password='demo123'",
            font=('Arial', 9), 
            bg='#2d2d44', 
            fg='#888888'
        ).pack(pady=10)
    
    def login(self):
        """Handle login button click"""
        username = self.username_entry.get().strip()
        password = self.password_entry.get()
        
        if not username or not password:
            messagebox.showerror("Error", "Please enter username and password")
            return
        
        if self.user_manager.authenticate(username, password):
            # Successful login - show trading page
            self.show_trading_page()
        else:
            messagebox.showerror("Error", "Invalid username or password")
            self.password_entry.delete(0, tk.END)
    
    def register(self):
        """Handle registration button click"""
        username = self.username_entry.get().strip()
        password = self.password_entry.get()
        
        if not username or not password:
            messagebox.showerror("Error", "Please enter username and password")
            return
        
        if len(password) < 6:
            messagebox.showerror("Error", "Password must be at least 6 characters")
            return
        
        if self.user_manager.register(username, password):
            messagebox.showinfo(
                "Success", 
                "Registration successful! Please login.\nStarting balance: $100,000"
            )
            self.username_entry.delete(0, tk.END)
            self.password_entry.delete(0, tk.END)
        else:
            messagebox.showerror("Error", "Username already exists")
    
    def show_trading_page(self):
        """Switch to trading page after successful login"""
        TradingPage(self.root, self.user_manager)