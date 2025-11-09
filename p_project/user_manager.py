"""
user_manager.py - Handles user authentication and data persistence
Manages user accounts, portfolios, and balance
"""

import json
import os

class UserManager:
    """Manages user data including authentication and portfolio"""
    
    def __init__(self, users_file="users.json"):
        self.users_file = users_file
        self.users = {}
        self.current_user = None
        self.load_users()
    
    def load_users(self):
        """Load user data from JSON file"""
        if os.path.exists(self.users_file):
            with open(self.users_file, 'r') as f:
                self.users = json.load(f)
        else:
            # Create default demo account
            self.users = {
                "demo": {
                    "password": "demo123",
                    "balance": 100000.0,
                    "portfolio": {}
                }
            }
            self.save_users()
    
    def save_users(self):
        """Save user data to JSON file"""
        with open(self.users_file, 'w') as f:
            json.dump(self.users, f, indent=4)
    
    def authenticate(self, username, password):
        """
        Authenticate user credentials
        Returns: True if successful, False otherwise
        """
        if username in self.users and self.users[username]['password'] == password:
            self.current_user = username
            return True
        return False
    
    def register(self, username, password, initial_balance=100000.0):
        """
        Register a new user
        Returns: True if successful, False if username exists
        """
        if username in self.users:
            return False
        
        self.users[username] = {
            "password": password,
            "balance": initial_balance,
            "portfolio": {}
        }
        self.save_users()
        return True
    
    def get_balance(self):
        """Get current user's balance"""
        if self.current_user:
            return self.users[self.current_user]['balance']
        return 0
    
    def update_balance(self, amount):
        """Update current user's balance"""
        if self.current_user:
            self.users[self.current_user]['balance'] += amount
            self.save_users()
    
    def get_portfolio(self):
        """Get current user's portfolio"""
        if self.current_user:
            return self.users[self.current_user]['portfolio']
        return {}
    
    def add_to_portfolio(self, symbol, shares, price):
        """
        Add or update stock in portfolio
        Calculates average price for multiple purchases
        """
        if not self.current_user:
            return False
        
        portfolio = self.users[self.current_user]['portfolio']
        
        if symbol in portfolio:
            # Update existing position
            old_shares = portfolio[symbol]['shares']
            old_avg = portfolio[symbol]['avg_price']
            new_shares = old_shares + shares
            new_avg = ((old_shares * old_avg) + (shares * price)) / new_shares
            portfolio[symbol] = {'shares': new_shares, 'avg_price': new_avg}
        else:
            # New position
            portfolio[symbol] = {'shares': shares, 'avg_price': price}
        
        self.save_users()
        return True
    
    def remove_from_portfolio(self, symbol, shares):
        """
        Remove shares from portfolio
        Returns: True if successful, False if insufficient shares
        """
        if not self.current_user:
            return False
        
        portfolio = self.users[self.current_user]['portfolio']
        
        if symbol not in portfolio:
            return False
        
        if portfolio[symbol]['shares'] < shares:
            return False
        
        portfolio[symbol]['shares'] -= shares
        
        # Remove stock if no shares left
        if portfolio[symbol]['shares'] == 0:
            del portfolio[symbol]
        
        self.save_users()
        return True
    
    def logout(self):
        """Logout current user"""
        self.current_user = None