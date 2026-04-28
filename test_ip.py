import streamlit as st
from streamlit_javascript import st_javascript

st.title("IP Checker")

# Pobieramy IP do zmiennej (robi to przeglądarka)
user_ip = st_javascript("await fetch('https://api.ipify.org?format=json').then(res => res.json()).then(res => res.ip)")

if st.button("Ingest manually"):
    if user_ip:
        st.write(f"Twoje IP: **{user_ip}**")
    else:
        st.write("Pobieranie IP... spróbuj ponownie za sekundę.")