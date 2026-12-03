import streamlit as st
#run with:
#python -m streamlit run app.py

st.set_page_config(
    page_title="Meine Anwendung",
    page_icon="📊",
    layout="wide"
)

st.title("Willkommen!")

st.write("Das ist die Startseite meiner Anwendung.")

st.info("Wähle links eine Seite aus, um fortzufahren.")