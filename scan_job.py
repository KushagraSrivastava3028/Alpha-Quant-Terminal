import os
from dotenv import load_dotenv
from services.scanner import QuantScanner
from services.sentiment import get_recent_news, analyze_sentiment
from utils.db import get_supabase_client, save_signal_to_db

def run_job():
    """
    Standalone job to be triggered via cron, n8n, or Airflow.
    It scans the market, filters for qualified buy setups, 
    evaluates AI sentiment, and saves to the database.
    """
    load_dotenv()
    print("Starting periodic scan job...")
    
    try:
        db_client = get_supabase_client()
        db_enabled = True
    except Exception as e:
        print(f"Supabase not initialized: {e}. Outputting to console only.")
        db_client = None
        db_enabled = False

    scanner = QuantScanner()
    
    print("Fetching data and applying technical indicators...")
    results = scanner.scan_universe()
    
    # Filter for signals that are not HOLD
    qualified_setups = {k: v for k, v in results.items() if v.get("Signal") == "BUY"}
    
    print(f"Found {len(qualified_setups)} technically qualified setups.")
    
    for ticker, info in list(qualified_setups.items())[:10]: # Limit AI sentiment to top 10 as per specs
        print(f"Evaluating Sentiment for {ticker}...")
        news = get_recent_news(ticker)
        ai_analysis = analyze_sentiment(ticker, news)
        
        info["Sentiment"] = ai_analysis.get("sentiment")
        info["SentimentScore"] = ai_analysis.get("score")
        info["SentimentReasoning"] = ai_analysis.get("reasoning")
        
        if db_enabled:
            save_signal_to_db(db_client, ticker, info)
            
        print(f"[{ticker}] Signal: {info['Signal']}, Sentiment: {info['Sentiment']} ({info['SentimentScore']}/10)")
        
    print("Scan job completed.")

if __name__ == "__main__":
    run_job()
