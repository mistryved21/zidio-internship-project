

import streamlit as st

import pandas as pd

import random




st.title(
    "Real-Time Monitoring"
)



sales = random.randint(
    1000,
    10000
)

orders = random.randint(
    100,
    1000
)

inventory = random.randint(
    50,
    500
)


# ==================================================
# SHOW METRICS
# ==================================================

col1, col2, col3 = st.columns(3)


col1.metric(
    "Today's Sales",
    sales
)

col2.metric(
    "Orders",
    orders
)

col3.metric(
    "Inventory",
    inventory
)



if inventory < 100:

    st.error(
        "Low Inventory Alert!"
    )

else:

    st.success(
        "Inventory Stable"
    )