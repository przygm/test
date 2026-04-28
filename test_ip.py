import streamlit as st

st.set_page_config(page_title="IP Detector Test")

def get_remote_ip():
    # Pobieramy nagłówki z nowego, zalecanego miejsca
    headers = st.context.headers
    
    # 1. Sprawdzamy X-Forwarded-For (standard w chmurze/proxy)
    ip_header = headers.get("X-Forwarded-For")
    if ip_header:
        return ip_header.split(",")[0]
    
    # 2. Jeśli nie ma powyższego, próbujemy innych standardowych nagłówków
    if "X-Real-Ip" in headers:
        return headers.get("X-Real-Ip")
    
    # 3. Jeśli wszystko inne zawiedzie i jesteśmy lokalnie
    return "127.0.0.1 (Localhost)"

st.title("Simple IP Checker")
st.write("Sprawdźmy, jak widzi Cię system.")

if st.button("Ingest manually"):
    user_ip = get_remote_ip()
    
    st.success("Przycisk naciśnięty!")
    st.info(f"Twoje wykryte IP to: **{user_ip}**")
    
    if user_ip == "127.0.0.1 (Localhost)":
        st.warning("⚠️ Jesteś na localhost. Prawdziwe publiczne IP zobaczysz dopiero po wrzuceniu aplikacji do sieci (np. Streamlit Cloud) lub łącząc się z innego urządzenia przez IP sieciowe.")