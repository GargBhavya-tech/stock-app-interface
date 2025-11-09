"""
trading_strategies.py - Technical analysis and trading strategies
Implements various algorithmic trading strategies
"""

class TradingStrategies:
    """Collection of technical analysis strategies"""
    
    @staticmethod
    def moving_average_crossover(hist):
        """
        Moving Average Crossover Strategy
        Compares 20-day and 50-day moving averages
        
        Returns: str with buy/sell/hold signal
        """
        hist['MA20'] = hist['Close'].rolling(window=20).mean()
        hist['MA50'] = hist['Close'].rolling(window=50).mean()
        
        current_ma20 = hist['MA20'].iloc[-1]
        current_ma50 = hist['MA50'].iloc[-1]
        prev_ma20 = hist['MA20'].iloc[-2]
        prev_ma50 = hist['MA50'].iloc[-2]
        
        if current_ma20 > current_ma50 and prev_ma20 <= prev_ma50:
            return "📈 BUY Signal: MA20 crossed above MA50 (Golden Cross)\n\nThe short-term trend is turning bullish."
        elif current_ma20 < current_ma50 and prev_ma20 >= prev_ma50:
            return "📉 SELL Signal: MA20 crossed below MA50 (Death Cross)\n\nThe short-term trend is turning bearish."
        elif current_ma20 > current_ma50:
            return "🟢 HOLD: Uptrend - MA20 above MA50\n\nBullish trend continues."
        else:
            return "🔴 CAUTION: Downtrend - MA20 below MA50\n\nBearish trend continues."
    
    @staticmethod
    def rsi_indicator(hist):
        """
        RSI (Relative Strength Index) Strategy
        Identifies overbought (>70) and oversold (<30) conditions
        
        Returns: str with buy/sell/neutral signal
        """
        delta = hist['Close'].diff()
        gain = (delta.where(delta > 0, 0)).rolling(window=14).mean()
        loss = (-delta.where(delta < 0, 0)).rolling(window=14).mean()
        rs = gain / loss
        rsi = 100 - (100 / (1 + rs))
        
        current_rsi = rsi.iloc[-1]
        
        if current_rsi < 30:
            return f"📈 BUY Signal: RSI = {current_rsi:.1f} (Oversold)\n\nStock is potentially undervalued."
        elif current_rsi > 70:
            return f"📉 SELL Signal: RSI = {current_rsi:.1f} (Overbought)\n\nStock may be overvalued."
        else:
            return f"🟡 NEUTRAL: RSI = {current_rsi:.1f} (Normal Range)\n\nNo strong signal at this time."
    
    @staticmethod
    def macd_indicator(hist):
        """
        MACD (Moving Average Convergence Divergence) Strategy
        Tracks momentum and trend changes
        
        Returns: str with buy/sell/hold signal
        """
        # Calculate MACD
        exp1 = hist['Close'].ewm(span=12, adjust=False).mean()
        exp2 = hist['Close'].ewm(span=26, adjust=False).mean()
        macd = exp1 - exp2
        signal = macd.ewm(span=9, adjust=False).mean()
        
        current_macd = macd.iloc[-1]
        current_signal = signal.iloc[-1]
        prev_macd = macd.iloc[-2]
        prev_signal = signal.iloc[-2]
        
        if current_macd > current_signal and prev_macd <= prev_signal:
            return "📈 BUY Signal: MACD crossed above signal line\n\nBullish momentum building."
        elif current_macd < current_signal and prev_macd >= prev_signal:
            return "📉 SELL Signal: MACD crossed below signal line\n\nBearish momentum building."
        elif current_macd > current_signal:
            return "🟢 HOLD: MACD above signal (Bullish)\n\nPositive momentum continues."
        else:
            return "🔴 CAUTION: MACD below signal (Bearish)\n\nNegative momentum continues."
    
    @staticmethod
    def momentum_indicator(hist):
        """
        Momentum Strategy
        Analyzes 20-day price momentum
        
        Returns: str with buy/sell/neutral signal
        """
        returns = hist['Close'].pct_change(periods=20)
        current_momentum = returns.iloc[-1] * 100
        
        if current_momentum > 5:
            return f"📈 STRONG BUY: +{current_momentum:.1f}% momentum (20-day)\n\nStrong upward trend."
        elif current_momentum > 2:
            return f"🟢 BUY: +{current_momentum:.1f}% positive momentum\n\nModerate upward trend."
        elif current_momentum < -5:
            return f"📉 STRONG SELL: {current_momentum:.1f}% negative momentum\n\nStrong downward trend."
        elif current_momentum < -2:
            return f"🔴 SELL: {current_momentum:.1f}% negative momentum\n\nModerate downward trend."
        else:
            return f"🟡 NEUTRAL: {current_momentum:.1f}% low momentum\n\nSideways movement."
    
    @staticmethod
    def analyze(strategy_name, historical_data):
        """
        Main analysis function to run selected strategy
        
        Args:
            strategy_name: Name of strategy to run
            historical_data: pandas DataFrame with stock history
            
        Returns: str with analysis result
        """
        strategies = {
            "Moving Average": TradingStrategies.moving_average_crossover,
            "RSI": TradingStrategies.rsi_indicator,
            "MACD": TradingStrategies.macd_indicator,
            "Momentum": TradingStrategies.momentum_indicator
        }
        
        if strategy_name in strategies:
            return strategies[strategy_name](historical_data)
        else:
            return "Unknown strategy selected"