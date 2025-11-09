"""
gui/trading_page.py - Main trading interface
Handles stock trading, portfolio display, and chart visualization
"""

import tkinter as tk
from tkinter import ttk, messagebox
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from stock_data import StockDataFetcher
from trading_strategies import TradingStrategies

class TradingPage:
    """Main trading interface with portfolio and chart"""
    
    def __init__(self, root, user_manager):
        self.root = root
        self.user_manager = user_manager
        self.stock_fetcher = StockDataFetcher()
        self.current_stock = None
        self.current_price = 0
        
        self.create_trading_ui()
        self.update_portfolio()
    
    def create_trading_ui(self):
        """Create the main trading interface"""
        # Clear window
        for widget in self.root.winfo_children():
            widget.destroy()
        
        # Top bar
        self.create_top_bar()
        
        # Main container
        main_container = tk.Frame(self.root, bg='#1e1e2e')
        main_container.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Left panel - Portfolio
        self.create_portfolio_panel(main_container)
        
        # Right panel - Trading
        self.create_trading_panel(main_container)
    
    def create_top_bar(self):
        """Create top navigation bar"""
        top_bar = tk.Frame(self.root, bg='#2d2d44', height=60)
        top_bar.pack(fill='x', side='top')
        
        # Welcome message
        tk.Label(
            top_bar, 
            text=f"Welcome, {self.user_manager.current_user}",
            font=('Arial', 14, 'bold'), 
            bg='#2d2d44', 
            fg='#00ff88'
        ).pack(side='left', padx=20, pady=15)
        
        # Balance display
        self.balance_label = tk.Label(
            top_bar, 
            text=f"Balance: ${self.user_manager.get_balance():,.2f}",
            font=('Arial', 12), 
            bg='#2d2d44', 
            fg='white'
        )
        self.balance_label.pack(side='left', padx=20)
        
        # Logout button
        tk.Button(
            top_bar, 
            text="Logout", 
            font=('Arial', 10), 
            bg='#ff4444',
            fg='white', 
            command=self.logout
        ).pack(side='right', padx=20)
    
    def create_portfolio_panel(self, parent):
        """Create left panel showing user portfolio"""
        left_panel = tk.Frame(parent, bg='#2d2d44', width=350)
        left_panel.pack(side='left', fill='both', padx=5, pady=5)
        
        # Title
        tk.Label(
            left_panel, 
            text="Your Portfolio", 
            font=('Arial', 16, 'bold'),
            bg='#2d2d44', 
            fg='#00ff88'
        ).pack(pady=10)
        
        # Portfolio table
        portfolio_frame = tk.Frame(left_panel, bg='#2d2d44')
        portfolio_frame.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Create treeview
        self.portfolio_tree = ttk.Treeview(
            portfolio_frame, 
            columns=('Symbol', 'Shares', 'Avg Price', 'Current', 'P/L'),
            show='headings', 
            height=15
        )
        
        # Define headings
        self.portfolio_tree.heading('Symbol', text='Symbol')
        self.portfolio_tree.heading('Shares', text='Shares')
        self.portfolio_tree.heading('Avg Price', text='Avg Price')
        self.portfolio_tree.heading('Current', text='Current')
        self.portfolio_tree.heading('P/L', text='P/L %')
        
        # Define columns
        self.portfolio_tree.column('Symbol', width=60)
        self.portfolio_tree.column('Shares', width=60)
        self.portfolio_tree.column('Avg Price', width=70)
        self.portfolio_tree.column('Current', width=70)
        self.portfolio_tree.column('P/L', width=60)
        
        self.portfolio_tree.pack(fill='both', expand=True)
        
        # Refresh button
        tk.Button(
            left_panel, 
            text="Refresh Portfolio", 
            font=('Arial', 10),
            bg='#4444ff', 
            fg='white', 
            command=self.update_portfolio
        ).pack(pady=10)
    
    def create_trading_panel(self, parent):
        """Create right panel for trading and charts"""
        right_panel = tk.Frame(parent, bg='#2d2d44')
        right_panel.pack(side='left', fill='both', expand=True, padx=5, pady=5)
        
        # Stock search section
        self.create_search_section(right_panel)
        
        # Stock info display
        self.create_info_section(right_panel)
        
        # Chart section
        self.create_chart_section(right_panel)
        
        # Trading controls
        self.create_trading_controls(right_panel)
    
    def create_search_section(self, parent):
        """Create stock search and strategy section"""
        search_frame = tk.Frame(parent, bg='#2d2d44')
        search_frame.pack(fill='x', padx=10, pady=10)
        
        # Stock search
        tk.Label(
            search_frame, 
            text="Stock Symbol:", 
            font=('Arial', 12),
            bg='#2d2d44', 
            fg='white'
        ).pack(side='left', padx=5)
        
        self.symbol_entry = tk.Entry(search_frame, font=('Arial', 12), width=15)
        self.symbol_entry.pack(side='left', padx=5)
        self.symbol_entry.bind('<Return>', lambda e: self.search_stock())
        
        tk.Button(
            search_frame, 
            text="Search", 
            font=('Arial', 10), 
            bg='#00ff88',
            fg='black', 
            command=self.search_stock
        ).pack(side='left', padx=5)
        
        # Strategy selector
        tk.Label(
            search_frame, 
            text="Strategy:", 
            font=('Arial', 12),
            bg='#2d2d44', 
            fg='white'
        ).pack(side='left', padx=20)
        
        self.strategy_var = tk.StringVar(value="None")
        strategy_combo = ttk.Combobox(
            search_frame, 
            textvariable=self.strategy_var,
            values=["None", "Moving Average", "RSI", "MACD", "Momentum"],
            state='readonly', 
            width=15
        )
        strategy_combo.pack(side='left', padx=5)
        
        tk.Button(
            search_frame, 
            text="Analyze", 
            font=('Arial', 10), 
            bg='#ff8800',
            fg='white', 
            command=self.analyze_strategy
        ).pack(side='left', padx=5)
    
    def create_info_section(self, parent):
        """Create stock information display section"""
        info_frame = tk.Frame(parent, bg='#363654', height=80)
        info_frame.pack(fill='x', padx=10, pady=5)
        info_frame.pack_propagate(False)
        
        self.stock_info_label = tk.Label(
            info_frame, 
            text="Search for a stock to view details",
            font=('Arial', 11), 
            bg='#363654', 
            fg='white', 
            justify='left'
        )
        self.stock_info_label.pack(pady=10, padx=10)
    
    def create_chart_section(self, parent):
        """Create stock chart display section"""
        chart_frame = tk.Frame(parent, bg='#2d2d44')
        chart_frame.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Create matplotlib figure
        self.fig, self.ax = plt.subplots(figsize=(8, 4), facecolor='#2d2d44')
        self.ax.set_facecolor('#1e1e2e')
        self.canvas = FigureCanvasTkAgg(self.fig, chart_frame)
        self.canvas.get_tk_widget().pack(fill='both', expand=True)
        
        # Initial empty chart
        self.ax.text(
            0.5, 0.5, 
            'Search for a stock to view chart', 
            ha='center', 
            va='center',
            color='white', 
            fontsize=14,
            transform=self.ax.transAxes
        )
        self.ax.set_xticks([])
        self.ax.set_yticks([])
    
    def create_trading_controls(self, parent):
        """Create buy/sell trading controls"""
        trade_frame = tk.Frame(parent, bg='#2d2d44')
        trade_frame.pack(fill='x', padx=10, pady=10)
        
        tk.Label(
            trade_frame, 
            text="Shares:", 
            font=('Arial', 12),
            bg='#2d2d44', 
            fg='white'
        ).pack(side='left', padx=5)
        
        self.shares_entry = tk.Entry(trade_frame, font=('Arial', 12), width=10)
        self.shares_entry.pack(side='left', padx=5)
        
        tk.Button(
            trade_frame, 
            text="BUY", 
            font=('Arial', 12, 'bold'), 
            bg='#00ff88',
            fg='black', 
            width=10, 
            command=self.buy_stock
        ).pack(side='left', padx=10)
        
        tk.Button(
            trade_frame, 
            text="SELL", 
            font=('Arial', 12, 'bold'), 
            bg='#ff4444',
            fg='white', 
            width=10, 
            command=self.sell_stock
        ).pack(side='left', padx=10)
    
    def search_stock(self):
        """Search and display stock information"""
        symbol = self.symbol_entry.get().upper().strip()
        
        if not symbol:
            messagebox.showerror("Error", "Please enter a stock symbol")
            return
        
        # Get stock info
        stock_info = self.stock_fetcher.get_stock_info(symbol)
        
        if not stock_info['success']:
            messagebox.showerror("Error", f"Could not fetch stock data: {stock_info['error']}")
            return
        
        # Store current stock
        self.current_stock = stock_info['symbol']
        self.current_price = stock_info['price']
        
        # Display info
        info_text = f"{stock_info['name']}\n"
        info_text += f"Price: ${stock_info['price']:.2f}  |  "
        info_text += f"Change: {stock_info['change']:.2f}%"
        self.stock_info_label.config(text=info_text)
        
        # Plot chart
        self.plot_stock_chart(symbol)
    
    def plot_stock_chart(self, symbol):
        """Plot stock price chart"""
        try:
            hist = self.stock_fetcher.get_historical_data(symbol, period='3mo')
            
            self.ax.clear()
            self.ax.plot(hist.index, hist['Close'], color='#00ff88', linewidth=2)
            self.ax.set_title(
                f'{symbol} - 3 Month Price Chart', 
                color='white', 
                fontsize=12
            )
            self.ax.set_xlabel('Date', color='white')
            self.ax.set_ylabel('Price ($)', color='white')
            self.ax.tick_params(colors='white')
            self.ax.grid(True, alpha=0.3)
            self.fig.tight_layout()
            self.canvas.draw()
            
        except Exception as e:
            messagebox.showerror("Error", f"Could not plot chart: {str(e)}")
    
    def analyze_strategy(self):
        """Analyze stock using selected strategy"""
        if not self.current_stock:
            messagebox.showwarning("Warning", "Please search for a stock first")
            return
        
        strategy = self.strategy_var.get()
        if strategy == "None":
            messagebox.showinfo("Info", "Please select a trading strategy")
            return
        
        try:
            # Get 6 months of historical data for analysis
            hist = self.stock_fetcher.get_historical_data(self.current_stock, period='6mo')
            
            # Run strategy analysis
            signal = TradingStrategies.analyze(strategy, hist)
            
            # Display result
            messagebox.showinfo(f"{strategy} Analysis", signal)
            
        except Exception as e:
            messagebox.showerror("Error", f"Strategy analysis failed: {str(e)}")
    
    def buy_stock(self):
        """Execute buy order"""
        if not self.current_stock:
            messagebox.showerror("Error", "Please search for a stock first")
            return
        
        try:
            shares = int(self.shares_entry.get())
            if shares <= 0:
                raise ValueError
        except:
            messagebox.showerror("Error", "Please enter a valid number of shares")
            return
        
        total_cost = shares * self.current_price
        
        if total_cost > self.user_manager.get_balance():
            messagebox.showerror("Error", "Insufficient balance")
            return
        
        # Execute trade
        self.user_manager.add_to_portfolio(self.current_stock, shares, self.current_price)
        self.user_manager.update_balance(-total_cost)
        
        messagebox.showinfo(
            "Success", 
            f"Bought {shares} shares of {self.current_stock} at ${self.current_price:.2f}\n"
            f"Total: ${total_cost:.2f}"
        )
        
        # Update UI
        self.update_balance()
        self.update_portfolio()
        self.shares_entry.delete(0, tk.END)
    
    def sell_stock(self):
        """Execute sell order"""
        if not self.current_stock:
            messagebox.showerror("Error", "Please search for a stock first")
            return
        
        portfolio = self.user_manager.get_portfolio()
        if self.current_stock not in portfolio:
            messagebox.showerror("Error", "You don't own this stock")
            return
        
        try:
            shares = int(self.shares_entry.get())
            if shares <= 0:
                raise ValueError
        except:
            messagebox.showerror("Error", "Please enter a valid number of shares")
            return
        
        if shares > portfolio[self.current_stock]['shares']:
            messagebox.showerror("Error", "You don't have enough shares")
            return
        
        total_value = shares * self.current_price
        
        # Calculate profit/loss
        avg_price = portfolio[self.current_stock]['avg_price']
        profit = (self.current_price - avg_price) * shares
        
        # Execute trade
        self.user_manager.remove_from_portfolio(self.current_stock, shares)
        self.user_manager.update_balance(total_value)
        
        messagebox.showinfo(
            "Success", 
            f"Sold {shares} shares of {self.current_stock} at ${self.current_price:.2f}\n"
            f"Total: ${total_value:.2f}\n"
            f"Profit/Loss: ${profit:+.2f}"
        )
        
        # Update UI
        self.update_balance()
        self.update_portfolio()
        self.shares_entry.delete(0, tk.END)
    
    def update_portfolio(self):
        """Refresh portfolio display with current prices"""
        self.portfolio_tree.delete(*self.portfolio_tree.get_children())
        
        portfolio = self.user_manager.get_portfolio()
        
        for symbol, data in portfolio.items():
            try:
                current_price = self.stock_fetcher.get_current_price(symbol)
                avg_price = data['avg_price']
                shares = data['shares']
                pl = ((current_price - avg_price) / avg_price) * 100
                
                self.portfolio_tree.insert('', 'end', values=(
                    symbol,
                    shares,
                    f"${avg_price:.2f}",
                    f"${current_price:.2f}",
                    f"{pl:+.1f}%"
                ))
            except:
                # If can't fetch price, show with existing data
                self.portfolio_tree.insert('', 'end', values=(
                    symbol,
                    data['shares'],
                    f"${data['avg_price']:.2f}",
                    "N/A",
                    "N/A"
                ))
    
    def update_balance(self):
        """Update balance display"""
        self.balance_label.config(
            text=f"Balance: ${self.user_manager.get_balance():,.2f}"
        )
    
    def logout(self):
        """Logout and return to login page"""
        self.user_manager.logout()
        from gui.login_page import LoginPage
        LoginPage(self.root)