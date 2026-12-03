import streamlit as st
import pandas as pd

st.title("Datenübersicht")

data = {
    "Name": ["Anna", "Max", "Lisa"],
    "Punkte": [85, 92, 78]
}

df = pd.DataFrame(data)

st.dataframe(df)