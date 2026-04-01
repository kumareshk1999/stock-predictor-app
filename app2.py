import streamlit as st
import yfinance as yf
import pandas as pd
import numpy as np

st.title("📈 Stock Market Prediction App")

ticker = st.text_input("Enter Stock Symbol (e.g. RELIANCE.NS, TCS.NS)", "RELIANCE.NS")

data = yf.download(ticker, period="6mo")

if not data.empty:
    st.subheader("Stock Price Chart")
    st.line_chart(data['Close'])

    # Moving Average
    data['MA20'] = data['Close'].rolling(20).mean()
    data['MA50'] = data['Close'].rolling(50).mean()

    st.subheader("Moving Averages")
    st.line_chart(data[['Close', 'MA20', 'MA50']])

    # Prediction (simple)
    last_price = data['Close'].iloc[-1]
    predicted = last_price * (1 + np.random.uniform(-0.05, 0.05))

    st.subheader("Prediction")
    st.write(f"Current Price: ₹{round(last_price,2)}")
    st.write(f"Predicted Price (Next Days): ₹{round(predicted,2)}")

    change = ((predicted - last_price) / last_price) * 100

    st.write(f"Expected Change: {round(change,2)}%")

    if change > 2:
        st.success("📊 Signal: BUY")
    elif change < -2:
        st.error("📉 Signal: SELL")
    else:
        st.warning("⚖️ Signal: HOLD")

else:
    st.error("Invalid stock symbol")
