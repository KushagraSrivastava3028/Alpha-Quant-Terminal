# services/execution.py
import time

def execute_bracket_order(ticker: str, side: str, shares: int, limit_price: float, stop_loss: float, take_profit: float) -> dict:
    """
    Mocks sending a bracket order (Entry Limit, Stop Loss, Take Profit) to a broker
    like Interactive Brokers (ib_insync) or Alpaca.
    """
    print(f"Routing {side} for {shares} shares of {ticker}...")
    time.sleep(1) # Simulate network delay
    
    order_result = {
        "status": "FILLED_SIMULATED",
        "ticker": ticker,
        "side": side,
        "shares": shares,
        "entry_price": limit_price,
        "stop_loss": stop_loss,
        "take_profit": take_profit,
        "timestamp": time.time(),
        "broker_id": f"sim_order_{int(time.time())}"
    }
    
    return order_result
