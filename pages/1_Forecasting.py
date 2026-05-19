

import streamlit as st

import pandas as pd

import plotly.express as px




st.title(
    "Demand Forecasting"
)




forecast = pd.read_csv(
    "data/hybrid_forecast.csv"
)



st.subheader(
    "Forecast Data"
)

st.dataframe(
    forecast
)



fig = px.line(

    forecast,

    y='Ensemble',

    title='Demand Forecast'
)



st.plotly_chart(

    fig,

    use_container_width=True
)



st.subheader(
    "What-If Analysis"
)


increase = st.slider(

    "Increase Demand %",

    0,

    100,

    10
)


forecast['Adjusted'] = (

    forecast['Ensemble']

    *

    (1 + increase/100)
)


fig2 = px.line(

    forecast,

    y='Adjusted',

    title='Adjusted Forecast'
)

st.plotly_chart(

    fig2,

    use_container_width=True
)