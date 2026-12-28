"""Streamlit UI for both tasks."""
import os
import streamlit as st

try:  # Streamlit Cloud secrets -> environment
    for key in ("GEMINI_API_KEY", "GEMINI_MODEL"):
        if key in st.secrets:
            os.environ[key] = st.secrets[key]
except FileNotFoundError:
    pass

from task1.agent import process, history
from task5.tools import run

st.title("OpsFlo AI Developer Assessment")
one, two = st.tabs(["Task 1: Maintenance Agent", "Task 5: Tool Calling"])
with one:
    complaint = st.text_area("Complaint", "The motor is overheating and there is a burning smell.")
    if st.button("Process complaint"):
        try:
            st.json(process(complaint))
        except Exception as error:
            st.error(error)
    st.subheader("Saved tickets")
    st.dataframe(history())
with two:
    request = st.text_area("Request", "Calculate downtime cost for 8 hours at 1500 per hour.")
    if st.button("Run"):
        try:
            st.json(run(request))
        except Exception as error:
            st.error(error)
