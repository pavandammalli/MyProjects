from os import write
from unicodedata import category

import streamlit as st
from datetime import datetime
import requests
import logging_setup
import pandas as pd

logger = logging_setup.getLogger('analytics')

API_URL = "http://localhost:8000"
def analytics_tab():
    col1, col2 = st.columns(2)
    with col1:
        start_date = st.date_input("Start Date", datetime(2024, 8, 2))
    with col2:
        end_date = st.date_input("End Date", datetime(2024, 8, 2))

    if st.button("Get Analytics"):
        payload = {
            "start_date": start_date.strftime("%Y-%m-%d"),
            "end_date": end_date.strftime("%Y-%m-%d"),
        }
        response = requests.post(f"{API_URL}/analytics", json=payload)
        if response.status_code == 200:
            response = response.json()
        else:
            response = []
        #st.write(response)

        data = {
            "Category": list(response.keys()),
            "Total":[response[category]["total"] for category in response],
            "Percentage": [response[category]["percentage"] for category in response],
        }
        df = pd.DataFrame.from_dict(data)

        df_sorted = df.sort_values(by="Percentage", ascending=False)
        st.write(df_sorted.set_index("Category"))
        st.title("Expense Breakdown by Category")
        st.bar_chart(df_sorted.set_index("Category")['Percentage'])