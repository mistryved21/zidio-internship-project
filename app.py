# ==================================================
# DAY 15 - MAIN DASHBOARD
# ==================================================

import streamlit as st


# ==================================================
# PAGE CONFIG
# ==================================================

st.set_page_config(

    page_title="Retail AI Dashboard",

    layout="wide"
)


# ==================================================
# TITLE
# ==================================================

st.title(
    "Retail Demand Forecasting Dashboard"
)


# ==================================================
# SIDEBAR
# ==================================================

st.sidebar.title(
    "Navigation"
)


st.sidebar.success(
    "Select a page above"
)


# ==================================================
# MAIN CONTENT
# ==================================================

st.write(

    """
    Welcome to the AI Retail Dashboard.

    This dashboard includes:

    - Demand Forecasting
    - Customer Segmentation
    - Churn Prediction
    - Inventory Optimization
    - Real-time Monitoring
    """
)