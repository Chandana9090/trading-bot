import streamlit as st
import time
import pandas as pd

from bot.orders import place_order
from bot.validators import validate_input
from bot.client import get_client

import bot.logging_config

client = get_client()

st.set_page_config(
    page_title="Neon Trading Bot",
    page_icon="⚡",
    layout="wide"
)


if "orders" not in st.session_state:
    st.session_state.orders = []

st.markdown("""
<style>

/* Background animation */
.stApp {
    background: linear-gradient(-45deg, #0f172a, #020617, #0b1b3a, #001f3f);
    background-size: 400% 400%;
    animation: gradientMove 10s ease infinite;
    color: white;
}

@keyframes gradientMove {
    0% {background-position:0% 50%;}
    50% {background-position:100% 50%;}
    100% {background-position:0% 50%;}
}

/* Title glow */
h1 {
    text-align:center;
    color:#00fff0;
    text-shadow: 0 0 10px #00fff0, 0 0 20px #00b3ff;
    animation: glow 2s infinite alternate;
}

@keyframes glow {
    from {text-shadow: 0 0 10px #00fff0;}
    to {text-shadow: 0 0 25px #00b3ff;}
}

/* Cards */
.card {
    padding: 18px;
    border-radius: 15px;
    background: rgba(255,255,255,0.06);
    backdrop-filter: blur(12px);
    border: 1px solid rgba(0,255,255,0.2);
    box-shadow: 0 0 15px rgba(0,255,255,0.2);
    transition: 0.3s ease;
}

.card:hover {
    transform: scale(1.03);
    box-shadow: 0 0 25px #00fff0;
}

/* Buttons */
.stButton > button {
    width: 100%;
    background: linear-gradient(90deg, #00fff0, #0077ff);
    color: black;
    font-weight: bold;
    border-radius: 12px;
    transition: 0.3s;
}

.stButton > button:hover {
    transform: scale(1.05);
    box-shadow: 0 0 20px #00fff0;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background: rgba(0,0,0,0.4);
}

</style>
""", unsafe_allow_html=True)

st.title("⚡ Neon Crypto Trading Terminal")

st.markdown("---")

left, right = st.columns([1, 2])

with left:

    st.subheader("🎛️ Controls")

    symbol = st.text_input("Symbol", "BTCUSDT")

    side = st.radio("Side", ["BUY", "SELL"], horizontal=True)

    order_type = st.selectbox("Order Type", ["MARKET", "LIMIT"])

    quantity = st.number_input("Quantity", 0.001, step=0.001, format="%.6f")

    price = None
    if order_type == "LIMIT":
        price = st.number_input("Price", value=30000.0)

    st.markdown("### ⚡ Quick Actions")

    auto_mode = st.toggle("🤖 Auto Mode")

    st.markdown("---")

    execute = st.button("🚀 EXECUTE TRADE")

with right:

    st.subheader("📊 Live Dashboard")

    col1, col2, col3 = st.columns(3)

    col1.metric("Market", "ACTIVE ⚡")
    col2.metric("Connection", "TESTNET 🟢")
    col3.metric("Status", "READY 🚀")

    st.markdown("---")

    st.subheader("📦 Order Preview")

    st.markdown(f"""
    <div class="card">
        <h3>Trade Setup</h3>
        <p>Symbol: <b>{symbol}</b></p>
        <p>Side: <b>{side}</b></p>
        <p>Type: <b>{order_type}</b></p>
        <p>Quantity: <b>{quantity}</b></p>
        <p>Price: <b>{price if price else "Market Execution"}</b></p>
    </div>
    """, unsafe_allow_html=True)

if execute:

    try:
        validate_input(symbol, side, order_type, quantity, price)

        with st.spinner("⚡ Sending order to Binance..."):
            time.sleep(1.2)

            order = place_order(symbol, side, order_type, quantity, price)

        if isinstance(order, dict) and "error" in order:
            st.error("❌ Order Failed")
            st.code(order["error"])

        else:
            st.success("✅ Trade Executed Successfully!")
            st.balloons()

            st.session_state.orders.append({
                "Symbol": symbol,
                "Side": side,
                "Type": order_type,
                "Qty": quantity,
                "OrderId": order.get("orderId"),
                "Status": order.get("status")
            })

    except Exception as e:
        st.error(str(e))

st.markdown("---")
st.subheader("📜 Trade History")

if st.session_state.orders:
    st.dataframe(pd.DataFrame(st.session_state.orders), use_container_width=True)
else:
    st.info("No trades yet ⚡")

st.markdown("---")
st.markdown(
    "<p style='text-align:center; color:#00fff0;'>⚡ Neon Trading Bot • Testnet Mode</p>",
    unsafe_allow_html=True
)