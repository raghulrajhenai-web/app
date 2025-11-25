import streamlit as st
import requests

st.title("NVIDIA RTX A6000 GPU Assistant")

session_id = st.session_state.get("session_id", "default")
history = st.session_state.get("history", [])

query = st.text_input("Ask a question about RTX A6000:")

if st.button("Send"):
    try:
        response = requests.post("http://localhost:8000/chat", json={"message": query, "session_id": session_id}, timeout=10)
        resp_json = response.json()
    except requests.exceptions.RequestException as e:
        st.error(f"Failed to connect to backend API: {e}")
        resp_json = {}
    if "response" in resp_json:
        answer = resp_json["response"]
    else:
        st.error(f"API Error: {resp_json}")
        answer = "No valid response from backend."
    history.append((query, answer))
    st.session_state["history"] = history

for q, a in history:
    st.markdown(f"**Q:** {q}")
    st.markdown(f"**A:** {a}")
