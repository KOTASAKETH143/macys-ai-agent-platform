import sys
import os

# Add project root to Python path
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(PROJECT_ROOT)

import streamlit as st
from agent.agent import MacysAIAgent

st.set_page_config(
    page_title="Macy's AI Retail Agent",
    page_icon="🛍️",
    layout="centered"
)

st.title("🛍️ Macy’s Internal AI Retail Agent")
st.caption("Policies • Returns • Retail Support")

agent = MacysAIAgent()

# Session state for chat history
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

    response = agent.run(user_query)

    st.chat_message("assistant").write(response)
    st.session_state.messages.append(
        {"role": "assistant", "content": response}
    )
