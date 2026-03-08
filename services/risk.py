def calculate_position_size(
    account_value: float, 
    risk_percentage: float, 
    entry_price: float, 
    stop_loss: float
) -> int:
    """
    Calculates the exact share quantity based on account risk percentage.
    
    Args:
        account_value: Total portfolio value (e.g. 10,000)
        risk_percentage: Percentage of account to risk per trade (e.g. 1.0 for 1%)
        entry_price: The expected buy price
        stop_loss: The stop loss price (must be < entry_price for long trades)
        
    Returns:
        Number of shares to buy.
    """
    if entry_price <= stop_loss:
        raise ValueError("For a long setup, entry_price must be greater than stop_loss.")
        
    # Calculate the dollar amount willing to risk
    risk_amount = account_value * (risk_percentage / 100.0)
    
    # Calculate the risk per share
    risk_per_share = entry_price - stop_loss
    
    if risk_per_share <= 0:
        return 0
        
    # Calculate total shares (integer)
    shares = int(risk_amount / risk_per_share)
    
    return shares

def calculate_reward_ratio_targets(
    entry_price: float, 
    stop_loss: float, 
    reward_ratio: float = 2.0
) -> float:
    """
    Calculates the take profit target based on a given risk:reward ratio.
    Default is 1:2 R:R.
    """
    risk_per_share = entry_price - stop_loss
    take_profit = entry_price + (risk_per_share * reward_ratio)
    
    return take_profit
