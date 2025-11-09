"""
main.py - Entry point for the Stock Trading Application
Run this file to start the application
"""

import tkinter as tk
from gui.login_page import LoginPage

def main():
    """Initialize and run the stock trading application"""
    root = tk.Tk()
    root.title("Stock Trading Platform")
    root.geometry("1200x800")
    root.configure(bg='#1e1e2e')
    
    # Start with login page
    app = LoginPage(root)
    
    root.mainloop()

if __name__ == "__main__":
    main()