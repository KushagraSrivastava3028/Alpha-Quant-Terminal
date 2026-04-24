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

---

## System Architecture 
<img width="2081" height="2358" alt="System Architecture - visual selection" src="https://github.com/user-attachments/assets/53546965-0dae-495d-8cfd-74ec89e58282" />

---

## Project Structure
```bash
Alpha-Quant-Terminal
│
├── app.py                     # Main Streamlit application
├── requirements.txt           # Python dependencies
├── run.bat                    # Windows startup script
│
├── components
│   └── chart.py               # Candlestick chart visualization
│
├── services
│   ├── scanner.py             # Market data scanner and signal generator
│   ├── sentiment.py           # News retrieval and sentiment analysis
│   ├── risk.py                # Risk management and position sizing
│   └── execution.py           # Trade execution logic
│
├── utils
│   └── db.py                  # Database connection utilities
│
├── scan_job.py                # Scheduled scanning task
│
├── install_ta.py              # Technical analysis dependency installer
└── download_ta.py             # Script for downloading TA libraries
```
---

## Installation

### 1. Clone the Repository
```bash
git clone https://github.com/KushagarSrivastava3028/alpha-quant-terminal.git
cd alpha-quant-terminal
```
### 2. Create a Virtual Environment
```bash
python -m venv venv
```
Activate the environment.

Linux or Mac:
```bash
source venv/bin/activate
```
Windows:
```bash
venv\Scripts\activate
```
### 3. Install Dependencies
```bash
pip install -r requirements.txt
```
---

## Environment Configuration

Create a .env file in the project root.
```bash
Example:

SUPABASE_URL=your_database_url
SUPABASE_KEY=your_api_key
GOOGLE_API_KEY=your_generative_ai_key
```

These variables are loaded using python-dotenv.

---

## Running the Application

### 1. Start the Streamlit server:
```bash
streamlit run app.py
```
### 2. Open the dashboard in your browser:
```bash
http://localhost:8501
```
---

## How to use
1. Launch the Streamlit dashboard
2. Configure trading parameters in the sidebar
3. Account size
4. Risk percentage
5. Select tickers to analyze
6. Review generated signals
7. Analyze charts and sentiment
8. Determine trade position sizes

--- 

## Key Modules
### 1. QuantScanner
Located in:
```bash
services/scanner.py
```
#### Responsibilities:
- Download historical price data using yfinance
- Process technical indicators
- Generate trading signals

### 2. Sentiment Engine
Located in:
```bash
services/sentiment.py
```
#### Responsibilities:
- Retrieve recent news articles
- Perform AI-driven sentiment analysis
- Output bullish or bearish sentiment indicators

### 3. Risk Engine
Located in:
```bash
services/risk.py
```
#### Responsibilities:
- Calculate position size
- Manage risk per trade
- Prevent overexposure

### 4. Chart Renderer
Located in:
```bash
components/chart.py
```
#### Responsibilities:
- Generate candlestick charts
- Display price data interactively
- Integrate with Streamlit UI

### 5. Scheduled Market Scanning
The file:
```bash
scan_job.py
```
can be used to run automated scans periodically. This allows the platform to identify signals continuously without manual interaction.
#### Possible integrations include:
- Cron jobs
- Task schedulers
- Cloud functions

---  

## Dependencies
Key libraries used in this project:
- streamlit
- pandas
- yfinance
- plotly
- supabase
- google-generativeai
- python-dotenv

---

## Future Improvements
- Potential enhancements for the platform include:
- Portfolio tracking
- Backtesting engine
- Live broker integration
- Advanced technical indicators
- Strategy builder
- Multi-asset support
- Real-time market data feeds

--- 

## Disclaimer
This project is for educational and research purposes only. It does not constitute financial advice. Trading financial markets involves risk, and users should conduct their own research before making investment decisions.

