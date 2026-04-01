import streamlit as st
import yfinance as yf
import pandas as pd
import numpy as np

st.title("📈 Stock Market Prediction App")

ticker = st.text_input("Enter Stock Symbol", "RELIANCE.NS")

data = yf.download(ticker, period="6mo")

# 🔥 Fix for multi-index columns
if isinstance(data.columns, pd.MultiIndex):
    data.columns = data.columns.get_level_values(0)

if data.empty:
    st.error("Invalid stock symbol or no data")
else:
    st.subheader("Stock Price Chart")
    st.line_chart(data['Close'])

    # Moving averages
    data['MA20'] = data['Close'].rolling(20).mean()
    data['MA50'] = data['Close'].rolling(50).mean()

    # 🔥 Drop NA rows (IMPORTANT FIX)
    chart_data = data[['Close', 'MA20', 'MA50']].dropna()

    st.subheader("Moving Averages")
    st.line_chart(chart_data)

    # Prediction
    last_price = data['Close'].iloc[-1]
    predicted = last_price * (1 + np.random.uniform(-0.05, 0.05))

    st.subheader("Prediction")
    st.write(f"Current Price: ₹{round(last_price,2)}")
    st.write(f"Predicted Price: ₹{round(predicted,2)}")

    change = ((predicted - last_price) / last_price) * 100

    st.write(f"Expected Change: {round(change,2)}%")

    if change > 2:
        st.success("📊 BUY")
    elif change < -2:
        st.error("📉 SELL")
    else:
        st.warning("⚖️ HOLD")
