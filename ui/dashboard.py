import streamlit as st
import pandas as pd

st.title("GreenPulse Live Dashboard")

if "data" not in st.session_state:
    st.session_state.data = []

new = {"truck":"T1","fuel":90,"temp":72}

st.session_state.data.append(new)

df = pd.DataFrame(st.session_state.data)

st.dataframe(df)

if new["fuel"] > 80:
    st.error("⚠ Fuel anomaly detected")