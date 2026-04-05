import streamlit as st
import yfinance as yf
import pandas as pd
import matplotlib.pyplot as plt

st.title("📈 Simple Trading Dashboard")

symbol = st.text_input("Enter Stock Symbol (Example: AAPL, TSLA, RELIANCE.NS, IOC.NS)")

if symbol:

    try:
        stock = yf.Ticker(symbol)
        data = stock.history(period="6mo")

        if data.empty:
            st.error("No data found. Please enter a valid stock symbol.")
        else:
            st.subheader("Stock Price Data")
            st.dataframe(data.tail())

            st.subheader("Closing Price Chart")

            fig, ax = plt.subplots()
            ax.plot(data.index, data["Close"])
            ax.set_xlabel("Date")
            ax.set_ylabel("Price")
            ax.set_title(symbol + " Closing Price")

            st.pyplot(fig)

            st.subheader("Company Information")

            info = stock.info

            st.write("Company Name:", info.get("longName", "N/A"))
            st.write("Sector:", info.get("sector", "N/A"))
            st.write("Market Cap:", info.get("marketCap", "N/A"))

    except Exception as e:
        st.error("Error fetching stock data. Please try another symbol.")