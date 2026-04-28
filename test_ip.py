import streamlit as st
import requests

st.title("Główny Test IP")

def get_public_ip():
    # To zapyta zewnętrzny serwer: "Z jakiego adresu do mnie piszesz?"
    try:
        response = requests.get('https://icanhazip.com')
        return response.text.strip()
    except:
        return "Nie udało się pobrać publicznego IP"

def get_header_ip():
    # To sprawdzi, co Streamlit widzi w nagłówkach
    headers = st.context.headers
    return headers.get("X-Forwarded-For", "Brak nagłówka")

if st.button("Ingest manually"):
    public_ip = get_public_ip()
    header_ip = get_header_ip()
    
    st.write(f"Twoje PRAWDZIWE publiczne IP (odczytane z zewnątrz): **{public_ip}**")
    st.write(f"Twoje IP z nagłówków Streamlit: **{header_ip}**")