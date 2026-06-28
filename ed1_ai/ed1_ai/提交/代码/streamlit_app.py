import streamlit as st
import os
from chatbot.agent import CustomerSupportAgent

# Page configuration
st.set_page_config(
    page_title="Ninja Van AI Control Tower - Customer Support",
    page_icon="📦",
    layout="wide"
)

# Initialize paths
base_dir = os.path.dirname(os.path.abspath(__file__))
faq_path = os.path.join(base_dir, 'data', 'faqs.json')
tracking_path = os.path.join(base_dir, 'data', 'tracking.json')
ct_path = os.path.join(base_dir, 'data', 'control_tower_results.json')

# Initialize Agent
@st.cache_resource
def get_agent():
    return CustomerSupportAgent(faq_path, tracking_path, ct_path)

agent = get_agent()

def run_quick_action(user_text):
    st.session_state.messages.append({"role": "user", "content": user_text})
    response_text = agent.handle_query(user_text)
    st.session_state.messages.append({"role": "assistant", "content": response_text})

# Sidebar
st.sidebar.title("Agent Status")
st.sidebar.success("🟢 Customer Support Agent: Online")
st.sidebar.info("🔵 Forecast Agent: Connected")
st.sidebar.info("🔵 Route Agent: Connected")
st.sidebar.info("🔵 Risk Agent: Connected")

st.sidebar.markdown("---")
st.sidebar.subheader("Olist Multi-Agent System")
st.sidebar.write("**Cycle:** Forecast → Plan → Monitor → Communicate")
st.sidebar.write("**Role:** Communication & Feedback Loop")

# Main UI
st.title("📦 Ninja Van AI Customer Support Assistant (Olist Project)")
st.markdown("---")

# Chat history
if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "content": "Hello! I'm the Ninja Van AI assistant. I can help you track Olist shipments, check delivery status across Brazil, and answer common logistics questions. Please enter your tracking ID (e.g., SHP789012) or your question."}
    ]

# Display chat messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# User input
if prompt := st.chat_input("Type your question..."):
    # Add user message to history
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Generate response
    with st.chat_message("assistant"):
        response = agent.handle_query(prompt)
        st.markdown(response)
    
    # Add assistant response to history
    st.session_state.messages.append({"role": "assistant", "content": response})

# Example buttons in sidebar
st.sidebar.markdown("---")
st.sidebar.subheader("Quick Actions")
if st.sidebar.button("Check high-risk shipment (SHP789012)"):
    run_quick_action("Track shipment SHP789012")
if st.sidebar.button("See Sao Paulo logistics status"):
    run_quick_action("How is the logistics situation in Sao Paulo?")
