import streamlit as st
from datetime import datetime
from add_update_ui import *
from analytics import *



st.title("Expense Management System")

tab1, tab2 = st.tabs(["Add/Update", "Analytics"])
existing_expenses=[]

with tab1:
    add_update_tab()

with tab2:
    analytics_tab()



