import streamlit as st
import pandas as pd
import datetime
import random
import time

# --- Page Configuration ---
st.set_page_config(page_title="HaloTrack OR Monitor", page_icon="🛡️", layout="wide")

# Custom CSS for a clean, medical-tech aesthetic
st.markdown("""
    <style>
    .main { background-color: #f8f9fa; }
    .stMetric { background-color: #ffffff; padding: 15px; border-radius: 10px; box-shadow: 0 2px 4px rgba(0,0,0,0.05); }
    </style>
    """, unsafe_allow_html=True)

st.title("🛡️ HaloTrack: Zero-Wearable OR Hand Hygiene Monitor")
st.markdown("---")

# --- Session State Initialization (Simulating Database) ---
if 'logs' not in st.session_state:
    st.session_state.logs = []
if 'bindings' not in st.session_state:
    st.session_state.bindings = {}

# --- Sidebar: Dynamic Identity Binding ---
st.sidebar.header("👤 Staff Check-in (Dynamic Binding)")
st.sidebar.info("Assign a temporary cap pattern to a staff member for the current shift.")

staff_name = st.sidebar.text_input("Staff Name", placeholder="e.g., Dr. Smith")
role = st.sidebar.selectbox("Role", ["Surgeon", "Nurse", "Anesthesiologist", "Technician"])
cap_marker = st.sidebar.selectbox("Assigned Cap Pattern", [
    "🔴 Red Triangle", "🔵 Blue Circle", "🟢 Green Star", "🟡 Yellow Square"
])

if st.sidebar.button("Assign & Bind"):
    if staff_name:
        st.session_state.bindings[cap_marker] = {"name": staff_name, "role": role}
        st.sidebar.success(f"Successfully linked: {cap_marker} -> {staff_name}")
    else:
        st.sidebar.error("Please enter a name.")

# --- Main Dashboard Layout ---
col_left, col_right = st.columns([1, 2])

with col_left:
    st.subheader("📋 Active OR Bindings")
    if st.session_state.bindings:
        bind_df = pd.DataFrame([
            {"Marker": k, "Name": v['name'], "Role": v['role']}
            for k, v in st.session_state.bindings.items()
        ])
        st.table(bind_df)
    else:
        st.info("No active bindings. Please register staff in the sidebar.")

with col_right:
    st.subheader("🕒 Live AI Detection Feed")

    # Simulation Button
    if st.button("🔴 Simulate AI Detection Signal"):
        if not st.session_state.bindings:
            st.warning("Please bind at least one staff member first.")
        else:
            # Randomly pick a bound marker
            active_marker = random.choice(list(st.session_state.bindings.keys()))
            staff_info = st.session_state.bindings[active_marker]

            # Randomize actions
            actions = ["OR Entry", "Surgical Scrubbing", "OR Exit"]
            current_action = random.choice(actions)

            # Compliance Logic for Demo
            if current_action == "Surgical Scrubbing":
                status = "✅ COMPLIANT"
            elif current_action == "OR Entry":
                status = "🚨 ALERT: Scrubbing Required"
            else:
                status = "⚪ Logged"

            new_log = {
                "Timestamp": datetime.datetime.now().strftime("%H:%M:%S"),
                "Marker": active_marker,
                "Name": staff_info['name'],
                "Role": staff_info['role'],
                "Action": current_action,
                "Compliance": status
            }
            st.session_state.logs.insert(0, new_log)

    # Display Logs
    if st.session_state.logs:
        log_df = pd.DataFrame(st.session_state.logs)
        st.dataframe(log_df, use_container_width=True)
    else:
        st.write("Awaiting AI signals...")

# --- Analytics Section (Demonstrating Impact) ---
st.markdown("---")
st.subheader("📊 Analytics Dashboard (IMPACT Insights)")
c1, c2, c3 = st.columns(3)

# Metrics simulating weekend progress and value proposition
c1.metric("Current Cases Monitored", "14", "+3")
c2.metric("Average Compliance Rate", "94.2%", "5.1%")
c3.metric("High-Risk Alerts Prevented", "2", "-30%")

st.markdown("#### Compliance Rate by Role")
chart_data = pd.DataFrame({
    'Role': ["Surgeon", "Nurse", "Anesthesiologist"],
    'Compliance (%)': [96, 88, 82]
})
st.bar_chart(chart_data.set_index('Role'))

st.caption("HaloTrack Prototype - Origin Weekend IMPACT Demo")