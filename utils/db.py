import os
from supabase import create_client, Client

def get_supabase_client() -> Client:
    """
    Initializes and returns a Supabase client using environment variables.
    """
    url: str = os.getenv("SUPABASE_URL")
    key: str = os.getenv("SUPABASE_KEY")
    
    if not url or not key:
        raise ValueError("Missing Supabase credentials in environment variables.")
        
    return create_client(url, key)

def save_signal_to_db(client: Client, ticker: str, signal_data: dict):
    """
    Saves a generated signal to the Supabase 'signals' table.
    Expects a table named 'signals' with columns matching the keys in signal_data.
    """
    try:
        data = {
            "ticker": ticker,
            "close_price": signal_data.get("Close"),
            "rsi": signal_data.get("RSI"),
            "macd": signal_data.get("MACD"),
            "sma_50": signal_data.get("SMA_50"),
            "signal": signal_data.get("Signal"),
            "atr": signal_data.get("ATR")
        }
        # Upsert or Insert depending on database design
        response = client.table("signals").insert(data).execute()
        return response
    except Exception as e:
        print(f"Failed to save signal for {ticker}: {e}")
        return None
