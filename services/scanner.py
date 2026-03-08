import yfinance as yf
import pandas as pd
import numpy as np

class QuantScanner:
    """
    Core engine for fetching market data and generating trading signals.
    """
    def __init__(self, tickers: list = None):
        # Default universe of tickers if none provided. 
        # In a real scenario, this could be the S&P 500 or NASDAQ 100.
        self.tickers = tickers or ["AAPL", "MSFT", "GOOGL", "AMZN", "NVDA", "META", "TSLA"]

    def fetch_data(self, ticker: str, period: str = "1mo", interval: str = "1d") -> pd.DataFrame:
        """
        Fetches historical data for a given ticker using yfinance.
        """
        try:
            df = yf.download(ticker, period=period, interval=interval, progress=False)
            if df.empty:
                return df
            
            # yfinance sometimes returns multi-index columns, let's flatten or handle standard OHLCV
            if isinstance(df.columns, pd.MultiIndex):
                # Flatten MultiIndex to simple column names like "Close", "Open"
                df.columns = [col[0] for col in df.columns]
                
            return df
        except Exception as e:
            print(f"Error fetching data for {ticker}: {e}")
            return pd.DataFrame()

    def apply_technical_indicators(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        Applies MACD, RSI, and Moving Averages using pure pandas.
        """
        if df.empty or len(df) < 50:
            return df
            
        try:
            df_ta = df.copy()
            close = df_ta['Close']
            
            # 1. Moving Averages
            df_ta['SMA_20'] = close.rolling(window=20).mean()
            df_ta['SMA_50'] = close.rolling(window=50).mean()
            
            # 2. RSI (14)
            delta = close.diff()
            gain = (delta.where(delta > 0, 0)).rolling(window=14).mean()
            loss = (-delta.where(delta < 0, 0)).rolling(window=14).mean()
            rs = gain / loss
            df_ta['RSI_14'] = 100 - (100 / (1 + rs))
            
            # 3. MACD (12, 26, 9)
            exp1 = close.ewm(span=12, adjust=False).mean()
            exp2 = close.ewm(span=26, adjust=False).mean()
            df_ta['MACD_12_26_9'] = exp1 - exp2
            df_ta['MACDs_12_26_9'] = df_ta['MACD_12_26_9'].ewm(span=9, adjust=False).mean()
            
            # 4. ATR for stop-loss / position sizing
            high_low = df_ta['High'] - df_ta['Low']
            high_close = np.abs(df_ta['High'] - close.shift())
            low_close = np.abs(df_ta['Low'] - close.shift())
            ranges = pd.concat([high_low, high_close, low_close], axis=1)
            true_range = np.max(ranges, axis=1)
            df_ta['ATRr_14'] = true_range.rolling(window=14).mean()
            
            return df_ta
        except Exception as e:
            print(f"Error applying indicators: {e}")
            return df
            
    def generate_signals(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        Flags qualified long setups based on technical indicators.
        Criteria:
        - Price > 50 SMA
        - MACD > MACD Signal (Bullish Crossover / Trend)
        - RSI > 50 (Momentum)
        """
        if df.empty or len(df) < 50:
            return df
            
        # Get column names dynamically since pandas_ta appends with specific names
        close_col = "Close"
        sma_50_col = "SMA_50"
        macd_col = "MACD_12_26_9"
        macd_sig_col = "MACDs_12_26_9"
        rsi_col = "RSI_14"
        
        # Check if required columns exist
        required_cols = [sma_50_col, macd_col, macd_sig_col, rsi_col]
        for col in required_cols:
            if col not in df.columns:
                return df
                
        # Vectorized signal generation
        df['Signal'] = 'HOLD'
        
        bullish_condition = (
            (df[close_col] > df[sma_50_col]) & 
            (df[macd_col] > df[macd_sig_col]) & 
            (df[rsi_col] > 50.0)
        )
        
        df.loc[bullish_condition, 'Signal'] = 'BUY'
        
        return df

    def scan_universe(self) -> dict:
        """
        Scans all given tickers and returns a dictionary of latest signals.
        """
        results = {}
        for ticker in self.tickers:
            df = self.fetch_data(ticker, period="3mo", interval="1d")
            if df.empty:
                continue
                
            df_ta = self.apply_technical_indicators(df)
            df_sig = self.generate_signals(df_ta)
            
            if df_sig.empty:
                continue
                
            # Get the latest data point
            latest = df_sig.iloc[-1]
            
            # Format the data for the terminal
            results[ticker] = {
                "Close": float(latest.get("Close", 0.0)),
                "RSI": float(latest.get("RSI_14", 0.0)) if not pd.isna(latest.get("RSI_14")) else None,
                "MACD": float(latest.get("MACD_12_26_9", 0.0)) if not pd.isna(latest.get("MACD_12_26_9")) else None,
                "SMA_50": float(latest.get("SMA_50", 0.0)) if not pd.isna(latest.get("SMA_50")) else None,
                "Signal": latest.get("Signal", "HOLD"),
                "ATR": float(latest.get("ATRr_14", 0.0)) if not pd.isna(latest.get("ATRr_14")) else None,
            }
            
        return results
