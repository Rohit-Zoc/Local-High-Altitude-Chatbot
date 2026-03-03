"""
Streamlit Dashboard for the High-Altitude Knowledge Bot.
Local chatbot specialized in high-altitude related knowledge.
"""

import sys
from pathlib import Path

# Add project root to path
PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

import streamlit as st
from src.chain import answer_question

# Page config
st.set_page_config(
    page_title="High-Altitude Knowledge Bot",
    page_icon="🏔️",
    layout="centered",
    initial_sidebar_state="collapsed",
)

# Custom styling for a mountain/altitude theme
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;500;700&display=swap');
    
    .stApp {
        background: linear-gradient(180deg, #0f172a 0%, #1e293b 50%, #0f172a 100%);
    }
    
    h1 {
        font-family: 'Outfit', sans-serif !important;
        font-weight: 700 !important;
        color: #e2e8f0 !important;
        text-align: center;
        letter-spacing: -0.5px;
    }
    
    .disclaimer-box {
        background: linear-gradient(135deg, #1e3a5f 0%, #0f2744 100%);
        border: 1px solid #334155;
        border-radius: 12px;
        padding: 1rem 1.5rem;
        margin: 1.5rem 0;
        color: #94a3b8;
        font-size: 0.95rem;
        text-align: center;
    }
    
    .answer-section {
        background: linear-gradient(135deg, #1e293b 0%, #0f172a 100%);
        border: 1px solid #475569;
        border-radius: 16px;
        padding: 2rem;
        margin-top: 2rem;
    }
    
    .answer-label {
        font-family: 'Outfit', sans-serif;
        font-weight: 600;
        color: #38bdf8;
        font-size: 1.1rem;
        margin-bottom: 1rem;
    }
    
    div[data-testid="stTextInput"] input {
        background-color: #1e293b !important;
        color: #f1f5f9 !important;
        border: 1px solid #475569;
    }
    
    .stButton > button {
        background: linear-gradient(90deg, #0ea5e9 0%, #0284c7 100%) !important;
        color: white !important;
        font-weight: 600 !important;
        border: none !important;
        border-radius: 10px !important;
    }
</style>
""", unsafe_allow_html=True)

# Header
st.markdown("# 🏔️ High-Altitude Knowledge Bot")

st.markdown("""
<div class="disclaimer-box">
⚠️ <strong>Disclaimer:</strong> I only know about high-altitude related knowledge. 
Please ask me questions related to altitude sickness, acclimatization, mountain climbing, 
physiology at altitude, equipment, preparation, or similar topics.
</div>
""", unsafe_allow_html=True)

# Question input section
st.markdown("### Ask Your Question")
question = st.text_input(
    "Enter your high-altitude related question:",
    placeholder="e.g., What are the symptoms of altitude sickness?",
    label_visibility="collapsed",
)

# Answer button
col1, col2, col3 = st.columns([1, 1, 1])
with col2:
    submit = st.button("Get Answer", use_container_width=True)

# Answer section
if submit and question.strip():
    with st.spinner("Consulting the high-altitude knowledge base..."):
        try:
            answer = answer_question(question.strip())
            st.markdown("---")
            st.markdown('<div class="answer-label">📋 Answer</div>', unsafe_allow_html=True)
            st.markdown('<div class="answer-section">', unsafe_allow_html=True)
            st.markdown(answer)
            st.markdown("</div>", unsafe_allow_html=True)
        except Exception as e:
            st.error(
                f"Sorry, something went wrong. Ensure Ollama is running with the required models "
                f"(llama3.1:latest, mxbai-embed-large). Error: {str(e)}"
            )
elif submit and not question.strip():
    st.warning("Please enter a question first.")

# Footer
st.markdown("---")
st.caption("Built with Streamlit • Powered by Ollama (local LLM) • Specialized in high-altitude knowledge")
