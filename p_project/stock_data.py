"""
stock_data.py - Fetches real-time stock data from Yahoo Finance
Provides stock information, prices, and historical data
"""

import yfinance as yf
from datetime import datetime

class StockDataFetcher:
    """Handles all stock data retrieval operations"""
    
    @staticmethod
    def get_stock_info(symbol):
        """
        Get basic stock information
        Returns: dict with name, price, and change percentage
        """
        try:
            stock = yf.Ticker(symbol)
            info = stock.info
            
            return {
                'symbol': symbol.upper(),
                'name': info.get('longName', symbol),
                'price': info.get('currentPrice', info.get('regularMarketPrice', 0)),
                'change': info.get('regularMarketChangePercent', 0),
                'success': True
            }
        except Exception as e:
            return {
                'success': False,
                'error': str(e)
            }
    
    @staticmethod
    def get_current_price(symbol):
        """
        Get current stock price
        Returns: float price or 0 if error
        """
        try:
            stock = yf.Ticker(symbol)
            info = stock.info
            return info.get('currentPrice', info.get('regularMarketPrice', 0))
        except:
            return 0
    
    @staticmethod
    def get_historical_data(symbol, period='3mo'):
        """
        Get historical stock data
        Args:
            symbol: Stock ticker symbol
            period: Time period (1d, 5d, 1mo, 3mo, 6mo, 1y, 2y, 5y, 10y, ytd, max)
        Returns: pandas DataFrame with historical data
        """
        try:
            stock = yf.Ticker(symbol)
            hist = stock.history(period=period)
            return hist
        except Exception as e:
            raise Exception(f"Could not fetch historical data: {str(e)}")
    
    @staticmethod
    def validate_symbol(symbol):
        """
        Check if stock symbol is valid
        Returns: True if valid, False otherwise
        """
        try:
            stock = yf.Ticker(symbol)
            info = stock.info
            # Check if we got meaningful data
            return 'regularMarketPrice' in info or 'currentPrice' in info
        except:
            return False