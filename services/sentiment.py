import os
import google.generativeai as genai
import yfinance as yf
from datetime import datetime
import json

def get_recent_news(ticker: str) -> str:
    """
    Fetches recent news headlines and summaries for a given ticker using yfinance.
    Returns a formatted string of the news.
    """
    try:
        t = yf.Ticker(ticker)
        news_items = t.news
        
        if not news_items:
            return "No recent news found."
            
        news_text = ""
        for item in news_items[:5]: # Get top 5 news articles
            title = item.get("title", "No Title")
            publisher = item.get("publisher", "Unknown")
            
            # format timestamp if exists
            provider_time = item.get("providerPublishTime")
            if provider_time:
                date_str = datetime.fromtimestamp(provider_time).strftime('%Y-%m-%d %H:%M:%S')
            else:
                date_str = "Unknown Date"
                
            news_text += f"[{date_str}] {publisher}: {title}\n"
            
        return news_text
    except Exception as e:
        print(f"Error fetching news for {ticker}: {e}")
        return "Error fetching news."

def analyze_sentiment(ticker: str, news_context: str) -> dict:
    """
    Passes the news context to the Gemini API and asks for a structured sentiment analysis.
    Returns a dictionary with 'sentiment' (Bullish/Bearish/Neutral) and 'score' (1-10) and 'reasoning'.
    """
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key or api_key == "your-gemini-api-key":
        return {
            "sentiment": "Neutral", 
            "score": 5, 
            "reasoning": "Gemini API key not configured."
        }
        
    genai.configure(api_key=api_key)
    
    # We use gemini-1.5-flash as it is fast and suitable for this task
    model = genai.GenerativeModel("gemini-1.5-flash")
    
    prompt = f"""
    You are an expert quantitative financial analyst. Read the following recent news for {ticker}.
    Based on this news alone, assess the short-term sentiment for the stock.
    
    News Context:
    {news_context}
    
    Return a STRICT JSON object with the following schema, and no other markdown or text:
    {{
        "sentiment": "Bullish" | "Bearish" | "Neutral",
        "score": <integer from 1 to 10, where 1 is extremely bearish, 10 is extremely bullish>,
        "reasoning": "<1-2 sentences explaining why>"
    }}
    """
    
    try:
        response = model.generate_content(prompt)
        text = response.text.strip()
        
        # Clean up in case Gemini wraps in ```json ... ```
        if text.startswith("```json"):
            text = text[7:]
        if text.endswith("```"):
            text = text[:-3]
            
        result = json.loads(text.strip())
        return result
    except Exception as e:
        print(f"Error analyzing sentiment for {ticker}: {e}")
        return {
            "sentiment": "Neutral", 
            "score": 5, 
            "reasoning": f"Error during analysis: {e}"
        }
