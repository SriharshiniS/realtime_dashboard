import streamlit as st
import websocket
import json

st.title("🚀 Real-Time AI Dashboard")

placeholder = st.empty()

def on_message(ws, message):
    data = json.loads(message)

    with placeholder.container():
        st.metric("Live Value", data["value"])
        st.metric("Prediction (0=Normal, 1=Anomaly)", data["prediction"])

ws = websocket.WebSocketApp(
    "ws://127.0.0.1:8000/ws",
    on_message=on_message
)

ws.run_forever()