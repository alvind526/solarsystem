import streamlit as st

import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from modules.performance import calculate_pr
from modules.battery import analyze_battery
from modules.availability import analyze_availability

st.set_page_config(page_title="Solar + BESS Performance Portal", layout="wide")

st.title("🔆 Solar + BESS Performance Dashboard")

# Tabs for each section
tabs = st.tabs(["📈 Performance Ratio", "🔋 Battery Analysis", "⚡ Availability Tracker"])

# Tab 1: PR
with tabs[0]:
    st.header("Performance Ratio Analysis")
    calculate_pr()

# Tab 2: Battery
with tabs[1]:
    st.header("Battery Cycle & Efficiency")
    analyze_battery()

# Tab 3: Availability
with tabs[2]:
    st.header("Inverter Availability Tracker")
    analyze_availability()
