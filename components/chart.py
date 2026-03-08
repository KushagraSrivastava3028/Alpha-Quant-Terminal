import plotly.graph_objects as go
import pandas as pd
from services.risk import calculate_reward_ratio_targets

def create_candlestick_chart(df: pd.DataFrame, ticker: str, signal_data: dict, risk_percent: float, account_value: float) -> go.Figure:
    """
    Creates an interactive Plotly candlestick chart with overlays for
    SMA, entry, stop loss, and take profit (R:R box).
    """
    fig = go.Figure()
    
    # 1. Base Candlestick
    fig.add_trace(go.Candlestick(
        x=df.index,
        open=df['Open'],
        high=df['High'],
        low=df['Low'],
        close=df['Close'],
        name="Price"
    ))
    
    # 2. Add SMA 50
    if 'SMA_50' in df.columns:
        fig.add_trace(go.Scatter(
            x=df.index,
            y=df['SMA_50'],
            mode='lines',
            line=dict(color='orange', width=2),
            name="SMA 50"
        ))
        
    # 3. Add Risk-Reward Boxes if there's a BUY signal
    if signal_data and signal_data.get("Signal") == "BUY":
        entry_price = signal_data.get("Close")
        # Ensure we have ATR for stop loss calculation
        atr = signal_data.get("ATR")
        if entry_price and atr and not pd.isna(atr):
            stop_loss = entry_price - (1.5 * atr) # 1.5 ATR trailing/initial stop
            take_profit = calculate_reward_ratio_targets(entry_price, stop_loss, reward_ratio=2.0)
            
            # Entry Line
            fig.add_hline(y=entry_price, line_dash="dash", line_color="blue", annotation_text="Entry")
            # Stop Loss Line
            fig.add_hline(y=stop_loss, line_dash="dash", line_color="red", annotation_text="Stop Loss")
            # Take Profit Line
            fig.add_hline(y=take_profit, line_dash="dash", line_color="green", annotation_text="Take Profit")
            
            # Risk Box (Red)
            fig.add_hrect(
                y0=stop_loss, y1=entry_price,
                fillcolor="red", opacity=0.1,
                layer="below", line_width=0,
            )
            # Reward Box (Green)
            fig.add_hrect(
                y0=entry_price, y1=take_profit,
                fillcolor="green", opacity=0.1,
                layer="below", line_width=0,
            )

    fig.update_layout(
        title=f"{ticker} - Alpha Quant Setup",
        yaxis_title="Price",
        xaxis_title="Date",
        template="plotly_dark",
        xaxis_rangeslider_visible=False,
        height=600
    )
    
    return fig
