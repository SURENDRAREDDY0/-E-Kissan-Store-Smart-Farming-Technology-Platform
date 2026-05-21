"""
E-Kissan Store — Main Application Entry Point
A smart farming platform connecting farmers with AI-powered crop diagnosis,
a digital marketplace, machinery rental, and modern farming education.

Author: Kalluri Surendra Reddy
"""

import streamlit as st
from disease_detection.detector import diagnose_crop
from marketplace.store import show_marketplace
from machinery_rental.rental import show_rental
from farming_insights.rag_insights import show_insights

st.set_page_config(
    page_title="E-Kissan Store",
    page_icon="🌾",
    layout="wide"
)

st.title("🌾 E-Kissan Store — Smart Farming Platform")
st.markdown("*Empowering farmers with AI-driven insights, marketplace access, and modern tools.*")

st.sidebar.title("Navigation")
page = st.sidebar.radio(
    "Go to",
    ["🦠 Crop Disease Detection", "🛒 Marketplace", "🚜 Machinery Rental", "📚 Farming Insights"]
)

if page == "🦠 Crop Disease Detection":
    diagnose_crop()
elif page == "🛒 Marketplace":
    show_marketplace()
elif page == "🚜 Machinery Rental":
    show_rental()
elif page == "📚 Farming Insights":
    show_insights()
