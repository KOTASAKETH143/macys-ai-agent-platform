import sys
import os
import requests
import streamlit as st

# Streamlit config
st.set_page_config(
    page_title="Macy's AI Retail Agent",
    page_icon="🛍️",
    layout="centered"
)

st.title("🛍️ Macy’s Internal AI Retail Agent")
st.caption("Policies • Returns • Retail Support")

# Backend URL (production-friendly)
BACKEND_URL = os.getenv(
    "BACKEND_URL",
    "http://localhost:8000/query")

# Session state
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat history
for msg in st.session_state.messages:
    st.chat_message(msg["role"]).write(msg["content"])

# Chat input
user_query = st.chat_input("Ask about returns, policies, promotions...")

if user_query:
    st.chat_message("user").write(user_query)
    st.session_state.messages.append(
        {"role": "user", "content": user_query}
    )

    # Call FastAPI backend
    response = requests.post(
        BACKEND_URL,
        json={"query": user_query},
        timeout=10
    )

    if response.status_code == 200:
        answer = response.json()["response"]
    else:
        answer = "Backend error. Please try again."

    st.chat_message("assistant").write(answer)
    st.session_state.messages.append(
        {"role": "assistant", "content": answer}
    )
