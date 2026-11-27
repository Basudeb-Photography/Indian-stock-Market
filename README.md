<<<<<<< HEAD
# Indian-stock-Market
=======
# 🎯 Deep Dive Stock Predictor & P&L Simulator

A clean, focused Indian stock market predictor with position sizing, profit/loss simulation, and live catalyst news.

---

## 🚀 Key Features

1. **Universal Stock Search**:
   * Search and analyze **ANY Indian stock** (NSE or BSE): e.g. `SUZLON`, `IREDA`, `RELIANCE`, `TCS`, `YESBANK`, `RVNL`, `BSE`, `CDSL`, `MAZDOCK`, `TATAPOWER`.
   * Switch between **1D (Daily Swing)**, **15m (Intraday MIS)**, and **1h (BTST)**.
   * Adjust Target Risk-to-Reward ratio (1.5x to 3.5x).

2. **💰 Capital Allocation & Profit/Loss Simulator**:
   * Enter your custom investment capital (e.g. ₹50,000).
   * Toggle between **Delivery (1x Cash)** and **Intraday MIS (5x Leverage)**.
   * Calculates:
     * Exact **Shares to Buy**.
     * **🚨 Max Loss if Stop Loss hits** (exact ₹ loss and % of capital).
     * **🎯 Target 1 Profit** (exact ₹ gain and % of capital).
     * **🏆 Target 2 Profit** (exact ₹ gain and % of capital).

3. **⏳ Holding Duration & Expectancy Banner**:
   * Tells you exactly how many sessions or minutes to hold the trade based on volatility (ATR).
   * Displays the active **AI Signal** and detected **Candlestick Pattern**.

4. **📊 Interactive Candlestick Chart**:
   * Candlesticks with EMA 10, 20, and 50 overlays.
   * Color-coded horizontal level lines:
     * **CMP** (Yellow dashed)
     * **Stop Loss** (Red solid)
     * **Target 1** (Green dotted)
     * **Target 2** (Green solid)
   * Volume bar charts.

5. **📰 Live Catalyst News & Sentiment**:
   * Real-time Google News RSS feeds for the selected company.
   * Sentiment tags (🟢 Positive, ⚪ Neutral, 🔴 Negative).

---

## 🛠️ How to Run

```powershell
cd C:\Users\ADMIN\.gemini\antigravity\scratch\indian-stock-predictor
.\.venv\Scripts\streamlit run app.py
```
*(Or double-click `run_app.bat`)*
>>>>>>> ccd8a81 (yes)
