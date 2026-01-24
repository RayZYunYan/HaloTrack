import streamlit as st
import pandas as pd
import datetime
import random
import time

# --- Page Configuration ---
st.set_page_config(page_title="HaloTrack OR Monitor", page_icon="🛡️", layout="wide")

# Custom CSS for medical-tech aesthetic
st.markdown("""
    <style>
    .main { background-color: #f8f9fa; }
    .stMetric { background-color: #ffffff; padding: 15px; border-radius: 10px; box-shadow: 0 2px 4px rgba(0,0,0,0.05); }
    [data-testid="stTable"] { background-color: white; border-radius: 10px; }
    </style>
    """, unsafe_allow_html=True)

st.title("🛡️ HaloTrack: Zero-Wearable OR Hand Hygiene Monitor")
st.markdown("---")

# --- Session State Initialization ---
if 'logs' not in st.session_state:
    st.session_state.logs = []
if 'bindings' not in st.session_state:
    st.session_state.bindings = {}
if 'staff_states' not in st.session_state:
    st.session_state.staff_states = {}

# --- Sidebar: Identity Binding ---
st.sidebar.header("👤 Staff Check-in")
st.sidebar.info("Link a cap pattern to a staff member for the current shift.")

staff_name = st.sidebar.text_input("Staff Name", placeholder="e.g., Dr. Smith")
role = st.sidebar.selectbox("Role", ["Surgeon", "Nurse", "Anesthesiologist", "Technician"])
cap_marker = st.sidebar.selectbox("Assigned Cap Pattern", [
    "🔴 Red Triangle", "🔵 Blue Circle", "🟢 Green Star", "🟡 Yellow Square"
])

if st.sidebar.button("Assign & Bind"):
    if staff_name:
        st.session_state.bindings[cap_marker] = {"name": staff_name, "role": role}
        st.session_state.staff_states[cap_marker] = 0  # Reset workflow for new binding
        st.sidebar.success(f"Linked: {cap_marker} -> {staff_name}")
    else:
        st.sidebar.error("Please enter a name.")

# --- Main Dashboard ---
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
        st.info("No active bindings. Register staff in sidebar.")

with col_right:
    st.subheader("🕒 Live AI Detection Feed")

    if st.button("🔴 Simulate AI Detection (Step-by-Step Workflow)"):
        if not st.session_state.bindings:
            st.warning("Please bind a staff member first.")
        else:
            active_marker = random.choice(list(st.session_state.bindings.keys()))
            staff_info = st.session_state.bindings[active_marker]

            # Expanded Professional Workflow
            flow = [
                {"act": "Entered Antechamber", "status": "⚪ Tracking Initiated"},
                {"act": "Started Scrubbing", "status": "🔵 AI MONITORING: Detecting scrubbing motion..."},
                {"act": "Finished Scrubbing", "status": "PENDING"},  # Logic below
                {"act": "Entered Operating Room", "status": "✅ ACCESS GRANTED"},
                {"act": "Exited Operating Room", "status": "⚪ Session Completed"}
            ]

            current_idx = st.session_state.staff_states.get(active_marker, 0)
            current_step = flow[current_idx].copy()

            # --- Logic for Hand Hygiene "Gold Standard" Verification ---
            if current_step["act"] == "Finished Scrubbing":
                is_gold = random.random() > 0.2  # 80% success rate for demo
                duration = random.randint(180, 210)
                if is_gold:
                    current_step["status"] = f"✅ GOLD STANDARD: {duration}s. All zones cleaned."
                    st.toast(f"Hygiene Verified for {staff_info['name']}", icon="✅")
                else:
                    current_step["status"] = "⚠️ PROTOCOL BREACH: Incomplete thumb/wrist friction."
                    st.toast("Hygiene Warning!", icon="⚠️")

            # --- Logic for OR Entry based on Hygiene ---
            if current_step["act"] == "Entered Operating Room":
                # Check previous log for this marker to see if they passed
                prev_logs = [l for l in st.session_state.logs if l['Marker'] == active_marker]
                if prev_logs and "BREACH" in prev_logs[0]['Compliance']:
                    current_step["status"] = "❌ ACCESS DENIED: Re-scrubbing required."
                    st.error(f"ALERT: {staff_info['name']} attempted entry without proper hygiene!")

            # Log Entry
            new_log = {
                "Timestamp": datetime.datetime.now().strftime("%H:%M:%S"),
                "Marker": active_marker,
                "Name": staff_info['name'],
                "Action": current_step["act"],
                "Compliance": current_step["status"]
            }
            st.session_state.logs.insert(0, new_log)
            st.session_state.staff_states[active_marker] = (current_idx + 1) % len(flow)

    if st.session_state.logs:
        st.dataframe(pd.DataFrame(st.session_state.logs), use_container_width=True)
    else:
        st.write("Awaiting AI signals...")

# --- Analytics Section ---
st.markdown("---")
st.subheader("📊 Impact Analytics")
c1, c2, c3 = st.columns(3)

# Dynamic Metric Simulation
cases = 14 + (len(st.session_state.logs) // 5)
c1.metric("Cases Monitored", str(cases), "+2")
c2.metric("Avg. Compliance", "94.2%", "5.1%")
c3.metric("Risk Alerts", "2", "-30%")

st.markdown("#### Compliance Rate by Role")
chart_data = pd.DataFrame({
    'Role': ["Surgeon", "Nurse", "Anesthesiologist"],
    'Compliance (%)': [96, 88, 82]
})

# FIXED: Chart with horizontal labels
st.bar_chart(chart_data, x="Role", y="Compliance (%)", use_container_width=True)

st.caption("HaloTrack Prototype - IMPACT Demo 2026")