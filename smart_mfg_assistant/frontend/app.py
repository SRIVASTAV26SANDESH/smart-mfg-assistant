import streamlit as st
from utils.ui_helper import inject_custom_css

st.set_page_config(
    page_title="Smart Plant Manager",
    layout="wide",
)

# Inject Global CSS
inject_custom_css()

# Hero Section
st.markdown("""
<div style='text-align: center; padding: 2rem 0;'>
    <h1 style='color: var(--primary-color); font-size: 3rem; margin-bottom: 0.5rem;'>🏭 Smart Manufacturing Hub</h1>
    <p style='font-size: 1.2rem; color: var(--text-secondary);'>Real-time monitoring and AI-powered efficient operations</p>
</div>
""", unsafe_allow_html=True)

st.divider()

# Main Features Cards
col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    <div style='background-color: var(--surface-color); padding: 1.5rem; border-radius: 10px; box-shadow: 0 4px 6px rgba(0,0,0,0.1); border-left: 5px solid var(--primary-color); height: 100%;'>
        <h3 style='margin-top: 0;'>📊 Real-time Dashboard</h3>
        <p>Monitor CNC machines, sensors, and production lines in real-time. Detect anomalies and visualize performance metrics.</p>
        <br>
        <a href='/dashboard' target='_self' style='text-decoration: none; color: var(--primary-color); font-weight: bold;'>Go to Dashboard &rarr;</a>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div style='background-color: var(--surface-color); padding: 1.5rem; border-radius: 10px; box-shadow: 0 4px 6px rgba(0,0,0,0.1); border-left: 5px solid var(--accent-color); height: 100%;'>
        <h3 style='margin-top: 0;'>🤖 AI Expert & RAG</h3>
        <p>Chat with the AI assistant to troubleshoot issues, search SOP documents, and analyze historical maintenance logs.</p>
        <br>
        <a href='/chat' target='_self' style='text-decoration: none; color: var(--accent-color); font-weight: bold;'>Ask the Assistant &rarr;</a>
    </div>
    """, unsafe_allow_html=True)

st.divider()

# System Status Section
st.subheader("System Status")
stat1, stat2, stat3 = st.columns(3)

with stat1:
    st.metric(label="Backend API", value="Online", delta="Stable")

with stat2:
    st.metric(label="Vector Database", value="Loaded", delta="Ready")

with stat3:
    st.metric(label="AI Model", value="Mistral-7B", delta="Local")

st.info("ℹ️ Navigate using the sidebar to access full modules.")
