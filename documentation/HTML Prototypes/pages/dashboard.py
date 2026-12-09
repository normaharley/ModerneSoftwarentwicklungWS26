import streamlit as st

st.title("Dashboard")

st.write("Hier befindet sich die Dashboard-Übersicht.")

col1, col2 = st.columns(2)

with col1:
    st.metric("Benutzer", 120)

with col2:
    st.metric("Projekte", 15)
