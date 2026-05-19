

import streamlit as st

import pandas as pd

import plotly.express as px


st.title(
    "Customer Segmentation & Churn"
)



df = pd.read_csv(
    "data/cleaned_superstore_data.csv"
)



segment_sales = df.groupby(

    'Segment'

)['Sales'].sum().reset_index()



fig = px.pie(

    segment_sales,

    names='Segment',

    values='Sales',

    title='Customer Segments'
)



st.plotly_chart(

    fig,

    use_container_width=True
)



st.subheader(
    "High Churn Risk Customers"
)


high_risk = df.nlargest(

    10,

    'Discount'
)[[

    'Customer Name',

    'Sales',

    'Discount'
]]


st.dataframe(
    high_risk
)