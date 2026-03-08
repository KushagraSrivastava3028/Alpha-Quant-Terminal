# Alpha Quant Terminal
Alpha Quant Terminal is a quantitative trading dashboard built with Streamlit that combines market scanning, sentiment analysis, risk management, and visualization into a single interface. The platform is designed to simulate an institutional-style trading terminal capable of generating insights from financial data, news sentiment, and technical signals.

The application fetches market data, analyzes signals, visualizes price action, and calculates position sizing based on configurable risk parameters.

---

## Overview
Alpha Quant Terminal is designed as a modular trading intelligence platform. It integrates multiple components that together simulate a simplified quant research and trading environment.

Core capabilities include:
- Market data scanning and signal generation
- News sentiment analysis
- Interactive price chart visualization
- Risk-based position sizing
- Configurable trading parameters
- Modular service architecture

The platform is built using Python and Streamlit, making it lightweight and easy to deploy locally.

--- 

## Features
### Quantitative Market Scanner
- Fetches historical price data using Yahoo Finance
- Generates signals from technical indicators
- Supports multiple tickers simultaneously

### Sentiment Analysis
- Fetches recent financial news
- Uses AI-based sentiment analysis to evaluate market sentiment
- Integrates sentiment insights into trading context

### Risk Management
Calculates position size based on:
- Account size
- Risk percentage
- Stop loss distance

### Interactive Charts
- Candlestick charts powered by Plotly
- Visual representation of price action
- Useful for quick technical analysis

### Dashboard Interface
- Built with Streamlit
- Sidebar configuration controls
- Real-time analytics display
