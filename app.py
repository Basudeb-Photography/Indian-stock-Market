import streamlit as st
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import pandas as pd
from datetime import datetime

from stock_engine import (
    INDIAN_STOCKS_METADATA,
    fetch_stock_data,
    generate_prediction_and_levels,
    fetch_stock_news,
    calculate_investment_pnl,
    estimate_holding_period
)

# Page configuration
st.set_page_config(
    page_title="Deep Dive Stock Predictor & P&L Simulator",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Dark-themed high-contrast CSS styling matching the user's UI
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');
    
    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }
    
    /* Header title */
    .deep-header {
        font-size: 26px;
        font-weight: 800;
        margin-bottom: 2px;
        display: flex;
        align-items: center;
        gap: 8px;
    }
    .deep-sub {
        font-size: 13px;
        color: #94a3b8;
        margin-bottom: 18px;
    }
    
    /* Expected PnL Banner */
    .pnl-banner {
        background: linear-gradient(90deg, #0f2744, #13335a);
        border: 1px solid #1e4976;
        border-radius: 8px;
        padding: 12px 18px;
        margin: 14px 0 18px 0;
        font-size: 13.5px;
        color: #e2e8f0;
    }
    
    /* News Card */
    .news-box {
        background: #1e293b;
        border: 1px solid #334155;
        border-radius: 8px;
        padding: 14px;
        height: 100%;
        color: #f1f5f9;
        transition: transform 0.15s ease;
    }
    .news-box:hover {
        border-color: #3b82f6;
    }
    .badge-pos {
        background-color: #065f46;
        color: #6ee7b7;
        font-size: 11px;
        font-weight: 700;
        padding: 3px 8px;
        border-radius: 10px;
    }
    .badge-neg {
        background-color: #7f1d1d;
        color: #fca5a5;
        font-size: 11px;
        font-weight: 700;
        padding: 3px 8px;
        border-radius: 10px;
    }
    .badge-neu {
        background-color: #334155;
        color: #94a3b8;
        font-size: 11px;
        font-weight: 700;
        padding: 3px 8px;
        border-radius: 10px;
    }
</style>
""", unsafe_allow_html=True)

# ----------------- HEADER -----------------
st.markdown('<div class="deep-header">🎯 Deep Dive Analysis & P&L Simulator</div>', unsafe_allow_html=True)
st.markdown('<div class="deep-sub">Inspect ANY stock in detail with Plotly interactive candlestick charts, volatility-based SL/Target, position sizing, and live catalyst news.</div>', unsafe_allow_html=True)

# ----------------- STOCK SEARCH & INPUT CONTROLS -----------------
col_search, col_tf, col_rr = st.columns([3, 1.2, 1.8])

# Pre-populated list for quick select
popular_options = [s["symbol"] + " - " + s["ticker"] + " (" + s["name"] + ")" for s in INDIAN_STOCKS_METADATA]

with col_search:
    search_mode = st.radio("Stock Input Mode", ["Select from Popular Indian Stocks", "Search ANY Custom Ticker (NSE/BSE)"], horizontal=True)
    if search_mode == "Select from Popular Indian Stocks":
        selected_stock_str = st.selectbox(
            "Choose Stock",
            options=popular_options,
            index=0
        )
        active_symbol = selected_stock_str.split(" - ")[0]
    else:
        custom_input = st.text_input(
            "Enter Stock Symbol (e.g. SUZLON, IREDA, YESBANK, RVNL, BSE, CDSL, TATAPOWER)",
            value="SUZLON"
        ).strip().upper()
        active_symbol = custom_input if custom_input.endswith((".NS", ".BO")) else f"{custom_input}.NS"

with col_tf:
    selected_timeframe = st.selectbox(
        "Timeframe Mode",
        options=["1d", "15m", "1h"],
        format_func=lambda x: "📅 1D (Daily Swing)" if x == "1d" else ("⚡ 15m (Intraday MIS)" if x == "15m" else "⏱️ 1h (BTST / Positional)")
    )

with col_rr:
    rr_slider = st.slider("Target Risk-Reward Multiplier", min_value=1.5, max_value=3.5, value=2.0, step=0.5)

# Fetch Stock Data
try:
    with st.spinner(f"Fetching real-time data for {active_symbol}..."):
        stock_data = fetch_stock_data(active_symbol, timeframe=selected_timeframe, period="6mo" if selected_timeframe == "1d" else "5d")
        df = stock_data["df"]
        company_name = stock_data["name"]
        currency = stock_data["currency"]
        
        analysis = generate_prediction_and_levels(df, risk_reward_ratio=rr_slider, timeframe=selected_timeframe)
        stock_news = fetch_stock_news(company_name, active_symbol, limit=4)
except Exception as e:
    st.error(f"❌ Error loading stock '{active_symbol}': {e}")
    st.info("Tip: Enter valid NSE symbol (e.g. RELIANCE, SUZLON, IREDA, TCS, HDFCBANK) or append '.BO' for BSE.")
    st.stop()

cmp = analysis["cmp"]
sl = analysis["sl"]
target_1 = analysis["target_1"]
target_2 = analysis["target_2"]
holding_info = analysis["holding_period"]

st.divider()

# ----------------- CAPITAL ALLOCATION & P&L SIMULATOR -----------------
st.markdown("#### 💰 Capital Allocation & Profit/Loss Simulator")

pnl_col_input, pnl_col_shares, pnl_col_loss, pnl_col_t1, pnl_col_t2 = st.columns([1.8, 1.2, 1.3, 1.3, 1.3])

with pnl_col_input:
    invest_capital = st.number_input(
        "Your Investment Capital (₹)",
        min_value=500.0,
        max_value=10000000.0,
        value=50000.0,
        step=5000.0
    )
    margin_type = st.radio(
        "Margin Type",
        ["Delivery (1x Cash)", "Intraday MIS (5x Leverage)"],
        horizontal=True,
        index=1 if selected_timeframe == "15m" else 0
    )

pnl_result = calculate_investment_pnl(
    capital=invest_capital,
    cmp=cmp,
    sl=sl,
    target_1=target_1,
    target_2=target_2,
    trade_type=margin_type
)

with pnl_col_shares:
    st.metric(
        label="Shares to Buy",
        value=f"{pnl_result['quantity']} Qty",
        delta=f"₹{pnl_result['actual_investment']:,.0f} Margin"
    )

with pnl_col_loss:
    st.metric(
        label="🚨 Max Loss (SL Hit)",
        value=f"-₹{pnl_result['loss_at_sl']:,.2f}",
        delta=f"-{pnl_result['loss_pct_of_capital']}% Capital",
        delta_color="inverse"
    )

with pnl_col_t1:
    st.metric(
        label="🎯 Target 1 Profit",
        value=f"+₹{pnl_result['profit_at_t1']:,.2f}",
        delta=f"+{pnl_result['profit_t1_pct_of_capital']}% Capital"
    )

with pnl_col_t2:
    st.metric(
        label="🏆 Target 2 Profit",
        value=f"+₹{pnl_result['profit_at_t2']:,.2f}",
        delta=f"+{pnl_result['profit_t2_pct_of_capital']}% Capital"
    )

# Expected P&L & Holding Banner (Exact match to screenshot)
pattern_tag = f" | Pattern: **{analysis['patterns'][0]['name']}**" if analysis['patterns'] else ""
st.markdown(f"""
<div class="pnl-banner">
    💡 <strong>Expected P&L:</strong> {pnl_result['risk_reward_cash']} | <strong>Holding Duration:</strong> {holding_info['horizon']} ({holding_info['duration_desc']}) | <strong>AI Signal:</strong> <span style="color:#4ade80; font-weight:700;">{analysis['signal']}</span>{pattern_tag}
</div>
""", unsafe_allow_html=True)

# ----------------- CANDLESTICK CHART -----------------
fig = make_subplots(
    rows=2, cols=1,
    shared_xaxes=True,
    vertical_spacing=0.03,
    subplot_titles=(f"{company_name} ({active_symbol}) - {selected_timeframe.upper()} Candlesticks & Key Levels", "Volume"),
    row_width=[0.2, 0.8]
)

# Price Candlestick
fig.add_trace(go.Candlestick(
    x=df.index,
    open=df['Open'],
    high=df['High'],
    low=df['Low'],
    close=df['Close'],
    name="Price",
    increasing_line_color='#22c55e',
    decreasing_line_color='#ef4444'
), row=1, col=1)

# EMAs
fig.add_trace(go.Scatter(x=df.index, y=df['EMA_10'], line=dict(color='#06b6d4', width=1.2), name="EMA 10"), row=1, col=1)
fig.add_trace(go.Scatter(x=df.index, y=df['EMA_20'], line=dict(color='#3b82f6', width=1.5), name="EMA 20"), row=1, col=1)
fig.add_trace(go.Scatter(x=df.index, y=df['EMA_50'], line=dict(color='#f59e0b', width=1.5), name="EMA 50"), row=1, col=1)

# Horizontal Reference Price Lines (CMP, SL, T1, T2)
fig.add_hline(y=cmp, line_dash="dash", line_color="#eab308", annotation_text=f"CMP: ₹{cmp:.2f}", annotation_position="top left", row=1, col=1)
fig.add_hline(y=sl, line_dash="solid", line_color="#ef4444", annotation_text=f"SL: ₹{sl:.2f}", annotation_position="bottom left", row=1, col=1)
fig.add_hline(y=target_1, line_dash="dot", line_color="#10b981", annotation_text=f"T1: ₹{target_1:.2f}", annotation_position="top left", row=1, col=1)
fig.add_hline(y=target_2, line_dash="solid", line_color="#22c55e", annotation_text=f"T2: ₹{target_2:.2f}", annotation_position="top left", row=1, col=1)

# Volume Bars
vol_colors = ['#22c55e' if r['Close'] >= r['Open'] else '#ef4444' for _, r in df.iterrows()]
fig.add_trace(go.Bar(
    x=df.index,
    y=df['Volume'],
    marker_color=vol_colors,
    name="Volume",
    showlegend=False
), row=2, col=1)

fig.update_layout(
    height=550,
    margin=dict(l=15, r=15, t=30, b=15),
    xaxis_rangeslider_visible=False,
    legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1)
)

st.plotly_chart(fig, use_container_width=True)

# ----------------- REAL-TIME CATALYST NEWS & SENTIMENT -----------------
st.markdown("#### 📰 Live Catalyst News & Sentiment")
if stock_news:
    news_cols = st.columns(len(stock_news))
    for i, n in enumerate(stock_news):
        with news_cols[i]:
            badge_class = "badge-pos" if n["sentiment"] == "Positive" else ("badge-neg" if n["sentiment"] == "Negative" else "badge-neu")
            st.markdown(f"""
            <div class="news-box">
                <span class="{badge_class}">{n['sentiment']}</span>
                <p style="font-size:13.5px; font-weight:600; margin:10px 0 6px 0; line-height:1.4;">
                    <a href="{n['link']}" target="_blank" style="text-decoration:none; color:#60a5fa;">
                        {n['title']}
                    </a>
                </p>
                <small style="color:#94a3b8;">Source: {n['source']}</small>
            </div>
            """, unsafe_allow_html=True)
else:
    st.info("No recent news articles found for this stock.")

# ----------------- FOOTER -----------------
st.divider()
st.caption("""
**⚠️ Educational & Risk Disclaimer:**
This tool is strictly for technical analysis research, quantitative risk-reward calculation, and educational simulation. It does not provide SEBI-registered financial advisory or guaranteed trade tips. Always follow strict personal risk management.
""")
