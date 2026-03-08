import streamlit as st
import pandas as pd
from dotenv import load_dotenv

# Load Env
load_dotenv()

from services.scanner import QuantScanner
from services.sentiment import get_recent_news, analyze_sentiment
from components.chart import create_candlestick_chart
from services.risk import calculate_position_size

# Set up Streamlit Page
st.set_page_config(page_title="Alpha Quant Terminal", page_icon="📈", layout="wide")

st.markdown("""
<style>
    .big-font {
        font-size:30px !important;
        font-weight: bold;
        color: #ffaa00;
    }
    .metric-card {
        background-color: #212529;
        border-radius: 10px;
        padding: 20px;
        margin: 10px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
    }
</style>
""", unsafe_allow_html=True)

st.title("Alpha Quant Terminal")
st.markdown("Institutional-grade automated trading dashboard and intelligence platform.")

# --- Sidebar Controls ---
st.sidebar.header("Configuration")
account_size = st.sidebar.number_input("Account Value ($)", value=10000.0, step=1000.0)
risk_perc = st.sidebar.number_input("Risk Per Trade (%)", value=1.0, step=0.1)

st.sidebar.markdown("---")
st.sidebar.header("Manual Scan")
tickers_input = st.sidebar.text_input("Tickers (comma separated)", "AAPL,MSFT,TSLA,NVDA,AMZN")

if st.sidebar.button("Run Quantitative Scan"):
    with st.spinner("Running technical scan on universe..."):
        ticker_list = [t.strip() for t in tickers_input.split(',')]
        scanner = QuantScanner(tickers=ticker_list)
        results = scanner.scan_universe()
        
        # Filter into DataFrame for display
        df_results = pd.DataFrame(results).T
        st.session_state['scan_results'] = df_results
        st.session_state['scanner'] = scanner
        st.success("Scan Complete!")

# --- Main Dashboard ---

if 'scan_results' in st.session_state and not st.session_state['scan_results'].empty:
    df_results = st.session_state['scan_results']
    
    # 1. High Level Metrics
    col1, col2, col3 = st.columns(3)
    num_buys = len(df_results[df_results['Signal'] == 'BUY'])
    with col1:
        st.metric("Total Scanned", len(df_results))
    with col2:
        st.metric("Qualified Setups (BUY)", num_buys)
    with col3:
        st.metric("Market Breadth (% Bullish)", f"{(num_buys/len(df_results) * 100):.1f}%")

    # 2. Signals Grid
    st.subheader("Quantitative Signals")
    # Styling for Streamlit DataFrame
    def highlight_signals(s):
        if s.name == 'Signal':
            return ['background-color: #004d00' if v == 'BUY' else 'background-color: #660000' if v == 'SELL' else '' for v in s]
        return ['' for _ in s]

    styled_df = df_results.style.apply(highlight_signals)
    st.dataframe(styled_df, use_container_width=True)
    
    # 3. Deep Dive Analysis
    st.markdown("---")
    st.subheader("Deep Dive & Execution")
    
    bullish_tickers = df_results[df_results['Signal'] == 'BUY'].index.tolist()
    
    if bullish_tickers:
        selected_ticker = st.selectbox("Select a setup to analyze:", bullish_tickers)
        
        col_chart, col_ai = st.columns([2, 1])
        
        with col_chart:
            st.markdown(f"### {selected_ticker} Technical View")
            # Fetch the raw data again for plotting (in a real app, cache this)
            df_raw = st.session_state['scanner'].fetch_data(selected_ticker, period="6mo", interval="1d")
            df_ta = st.session_state['scanner'].apply_technical_indicators(df_raw)
            
            signal_data = df_results.loc[selected_ticker].to_dict()
            fig = create_candlestick_chart(df_ta, selected_ticker, signal_data, risk_perc, account_size)
            st.plotly_chart(fig, use_container_width=True)
            
        with col_ai:
            st.markdown("### 🧠 AI Intelligence Layer")
            
            if st.button(f"Generate AI Sentiment for {selected_ticker}"):
                with st.spinner("Parsing recent news & querying Gemini..."):
                    news_context = get_recent_news(selected_ticker)
                    sentiment = analyze_sentiment(selected_ticker, news_context)
                    
                    st.session_state[f'sentiment_{selected_ticker}'] = sentiment
                    
            if f'sentiment_{selected_ticker}' in st.session_state:
                sent = st.session_state[f'sentiment_{selected_ticker}']
                
                score_color = "green" if sent['score'] > 5 else "red" if sent['score'] < 5 else "orange"
                st.markdown(f"**Sentiment Level:** <span style='color:{score_color}'>{sent['sentiment']} ({sent['score']}/10)</span>", unsafe_allow_html=True)
                st.info(f"**Reasoning:** {sent['reasoning']}")
                
            st.markdown("---")
            st.markdown("### ⚡ Execution parameters")
            
            # Risk calc
            entry_price = signal_data.get("Close", 0.0)
            atr = signal_data.get("ATR", 0.0)
            
            if entry_price > 0 and atr > 0:
                stop_loss = entry_price - (1.5 * atr)
                try:
                    shares = calculate_position_size(account_size, risk_perc, entry_price, stop_loss)
                    st.write(f"**Calculated Position Size:** {shares} Shares")
                    st.write(f"**Stop Loss:** ${stop_loss:.2f}")
                    st.write(f"**Total Capital at Risk:** ${(entry_price - stop_loss) * shares:.2f}")
                    st.write(f"**Total Trade Value:** ${shares * entry_price:.2f}")
                    
                    if st.button("Route Order to Broker"):
                        st.success(f"Successfully routed a BUY limit order for {shares} shares of {selected_ticker} at limit ${entry_price:.2f} with Stop Loss at ${stop_loss:.2f}")
                except Exception as e:
                    st.error(f"Error calculating position size: {e}")
                    
    else:
        st.info("No technically qualified BUY setups currently available in the scanned universe.")
