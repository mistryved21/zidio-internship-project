

import streamlit as st

import pandas as pd

import plotly.express as px




st.title(
    "Inventory Optimization"
)




inventory = pd.read_csv(
    "data/inventory_recommendation.csv"
)



st.dataframe(
    inventory
)




fig = px.bar(

    inventory,

    y='Recommended_Inventory',

    title='Recommended Inventory'
)




st.plotly_chart(

    fig,

    use_container_width=True
)

# ==================================================
# EXPORT CSV
# ==================================================

csv = inventory.to_csv(

    index=False
)


st.download_button(

    label="Download CSV",

    data=csv,

    file_name='inventory.csv',

    mime='text/csv'
)
from fpdf import FPDF


pdf = FPDF()

pdf.add_page()

pdf.set_font(

    "Arial",

    size=12
)

pdf.cell(

    200,

    10,

    txt="Inventory Report",

    ln=True
)


pdf.output(
    "report.pdf"
)


with open(

    "report.pdf",

    "rb"
) as file:

    st.download_button(

        "Download PDF",

        file,

        file_name="report.pdf"
    )