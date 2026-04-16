import streamlit as st
import requests
import pandas as pd
import plotly.express as px

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Retail Intelligence System",
    page_icon="🛒",
    layout="wide"
)

# ---------------- SESSION STATE ----------------
if 'forecast_data' not in st.session_state:
    st.session_state.forecast_data = None
if 'inventory_data' not in st.session_state:
    st.session_state.inventory_data = None

# ---------------- TITLE ----------------
st.markdown(
    "<h1 style='text-align: center;'>🛒 Retail Forecasting & Inventory Optimization</h1>",
    unsafe_allow_html=True
)

st.caption("🔄 Data updated in real-time via API")

st.markdown(
    "### 📊 AI-powered system to forecast demand and optimize inventory decisions in retail supply chains."
)

st.markdown("---")

# ---------------- SIDEBAR ----------------
st.sidebar.header("⚙️ Input Parameters")

on_hand = st.sidebar.number_input(
    "📦 On-hand Inventory",
    min_value=0,
    value=80
)

lead_time = st.sidebar.number_input(
    "⏳ Lead Time (days)",
    min_value=1,
    value=7
)

# ---------------- API ----------------
FORECAST_API = "http://127.0.0.1:8000/forecast"
INVENTORY_API = "http://127.0.0.1:8000/inventory"

# ---------------- LAYOUT ----------------
col1, col2 = st.columns(2, gap="large")

# ================= FORECAST =================
with col1:
    st.subheader("📈 Sales Forecast")

    if st.button("🔍 Generate AI Forecast", use_container_width=True):
        try:
            response = requests.get(FORECAST_API)
            if response.status_code == 200:
                st.session_state.forecast_data = response.json()["forecast"]
                st.success("Forecast generated successfully!")
            else:
                st.error("Error fetching forecast from API.")
        except Exception as e:
            st.error(f"API Connection Error: {e}")

    if st.session_state.forecast_data:

        df = pd.DataFrame({
            "Day": range(1, len(st.session_state.forecast_data) + 1),
            "Forecasted Sales": st.session_state.forecast_data
        })

        fig = px.line(
            df,
            x="Day",
            y="Forecasted Sales",
            markers=True,
            color_discrete_sequence=["#00b4d8"]
        )

        fig.update_layout(
            xaxis_title="Days Ahead",
            yaxis_title="Predicted Sales Units",
            plot_bgcolor="rgba(0,0,0,0)",
            paper_bgcolor="rgba(0,0,0,0)",
            margin=dict(l=0, r=0, t=30, b=0)
        )

        st.plotly_chart(fig, use_container_width=True)

        st.info(
            "📌 This forecast represents expected demand for the next 10 days based on historical sales patterns."
        )

# Divider between sections
st.markdown("---")

# ================= INVENTORY =================
with col2:
    st.subheader("📦 Inventory Optimization")

    if st.button("📊 Calculate Optimal Inventory", use_container_width=True):
        try:
            response = requests.get(INVENTORY_API)
            if response.status_code == 200:
                st.session_state.inventory_data = response.json()
                st.success("Inventory metrics calculated!")
            else:
                st.error("Error fetching inventory data from API.")
        except Exception as e:
            st.error(f"API Connection Error: {e}")

    if st.session_state.inventory_data:

        st.write("")

        m_col1, m_col2 = st.columns(2)

        ss = round(st.session_state.inventory_data["Safety Stock"], 2)
        rop = round(st.session_state.inventory_data["Reorder Point"], 2)
        eoq = round(st.session_state.inventory_data["EOQ"], 2)
        order = round(st.session_state.inventory_data["Recommended Order Quantity"], 2)

        with m_col1:
            st.metric("Safety Stock", ss)
            st.metric("Economic Order Qty (EOQ)", eoq)

        with m_col2:
            st.metric("Reorder Point", rop)
            st.metric("Recommended Order", order)

        st.info(
            "📦 Recommendation: Trigger replenishment when inventory falls below the reorder point to prevent stockouts and maintain service levels."
        )

        # Smart Alert Logic
        if on_hand < rop:
            st.warning("⚠️ Current stock is BELOW reorder point. Immediate replenishment recommended!")
        else:
            st.success("✅ Inventory level is sufficient. No immediate action needed.")

# ---------------- FOOTER ----------------
st.markdown("---")
st.markdown(
    "<p style='text-align: center;'>Built with ❤️ by Vani</p>",
    unsafe_allow_html=True
)