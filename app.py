import streamlit as st
import yfinance as yf
import pandas as pd
import numpy as np

st.set_page_config(page_title="Stock Predictor", layout="wide")

st.title("📈 Smart Stock Analysis & Prediction App")

# ✅ Stock list (you can expand this)
stocks = {
    "Reliance": "RELIANCE.NS",
    "TCS": "TCS.NS",
    "Infosys": "INFY.NS",
    "HDFC Bank": "HDFCBANK.NS",
    "ICICI Bank": "ICICIBANK.NS",
    "SBI": "SBIN.NS"
}

# Dropdown selection
selected_stock = st.selectbox("Select Stock", list(stocks.keys()))
ticker = stocks[selected_stock]

# Fetch data
data = yf.download(ticker, period="6mo")

# Fix multi-index
if isinstance(data.columns, pd.MultiIndex):
    data.columns = data.columns.get_level_values(0)

if data.empty:
    st.error("No data found")
else:
    # ✅ Metrics Row
    last_price = data['Close'].iloc[-1]
    high = data['High'].iloc[-1]
    low = data['Low'].iloc[-1]

    col1, col2, col3 = st.columns(3)
    col1.metric("Current Price", f"₹{round(last_price,2)}")
    col2.metric("Day High", f"₹{round(high,2)}")
    col3.metric("Day Low", f"₹{round(low,2)}")

    # ✅ Moving averages
    data['MA20'] = data['Close'].rolling(20).mean()
    data['MA50'] = data['Close'].rolling(50).mean()

    # ✅ RSI Calculation
    delta = data['Close'].diff()
    gain = (delta.where(delta > 0, 0)).rolling(14).mean()
    loss = (-delta.where(delta < 0, 0)).rolling(14).mean()
    rs = gain / loss
    data['RSI'] = 100 - (100 / (1 + rs))

    st.subheader("📊 Price & Moving Averages")
    st.line_chart(data[['Close', 'MA20', 'MA50']].dropna())

    st.subheader("📉 RSI Indicator")
    st.line_chart(data['RSI'].dropna())

    # ✅ Prediction Logic (Improved)
    trend = data['MA20'].iloc[-1] - data['MA50'].iloc[-1]
    volatility = data['Close'].pct_change().std()

    predicted = last_price * (1 + trend/last_price + np.random.uniform(-volatility, volatility))

    change = ((predicted - last_price) / last_price) * 100

    st.subheader("🔮 Prediction")

    col4, col5 = st.columns(2)
    col4.metric("Predicted Price", f"₹{round(predicted,2)}")
    col5.metric("Expected Change %", f"{round(change,2)}%")

    # ✅ Signal Logic
    if change > 2 and data['RSI'].iloc[-1] < 70:
        st.success("📊 Strong BUY Signal")
    elif change < -2 and data['RSI'].iloc[-1] > 30:
        st.error("📉 SELL Signal")
    else:
        st.warning("⚖️ HOLD / SIDEWAYS")

    # ✅ Extra Info
    st.subheader("📌 Insights")
    st.write(f"- RSI: {round(data['RSI'].iloc[-1],2)}")
    st.write(f"- Trend Strength: {round(trend,2)}")
    st.write(f"- Volatility: {round(volatility,4)}")

    st.caption("⚠️ This is not financial advice. For learning purposes only.")
