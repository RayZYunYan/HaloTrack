import streamlit as st
import pandas as pd
import datetime
import random
import altair as alt

# --- Page Configuration ---
st.set_page_config(page_title="HaloTrack OR Monitor", page_icon="🛡️", layout="wide")

# Custom CSS for medical-tech aesthetic
st.markdown("""
    <style>
    .main { background-color: #f8f9fa; }
    .stMetric { background-color: #ffffff; padding: 15px; border-radius: 10px; box-shadow: 0 2px 4px rgba(0,0,0,0.05); }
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

# --- Sidebar: Dynamic Identity Binding ---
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
        st.session_state.staff_states[cap_marker] = 0  # Reset flow for new bind
        st.sidebar.success(f"Linked: {cap_marker} -> {staff_name}")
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
        st.info("No active bindings. Use sidebar to register staff.")

with col_right:
    st.subheader("🕒 Live AI Detection Feed")

    if st.button("🔴 Simulate AI Detection (Gold Standard Workflow)"):
        if not st.session_state.bindings:
            st.warning("Please bind a staff member first.")
        else:
            active_marker = random.choice(list(st.session_state.bindings.keys()))
            staff_info = st.session_state.bindings[active_marker]

            # Expanded Workflow Sequence
            flow = [
                {"act": "Entered Antechamber", "status": "⚪ Tracking Initiated"},
                {"act": "Started Scrubbing", "status": "🔵 AI MONITORING: Detecting motion..."},
                {"act": "Scrubbing Complete", "status": "PENDING"},  # Logic handled below
                {"act": "Entered Operating Room", "status": "✅ ACCESS GRANTED"},
                {"act": "Exited Operating Room", "status": "⚪ Session Completed"}
            ]

            current_idx = st.session_state.staff_states.get(active_marker, 0)
            current_step = flow[current_idx].copy()

            # --- Hand Hygiene Gold Standard Verification Logic ---
            if current_step["act"] == "Scrubbing Complete":
                is_gold = random.random() > 0.15  # 85% compliance rate for simulation
                duration = random.randint(182, 215)
                if is_gold:
                    current_step["status"] = f"✅ GOLD STANDARD: {duration}s. Technique verified."
                    st.toast(f"Hygiene Verified: {staff_info['name']}", icon="✅")
                else:
                    current_step["status"] = "⚠️ PROTOCOL BREACH: Incomplete friction detected."
                    st.toast("Hygiene Warning!", icon="⚠️")

            # --- Check if OR Entry should be denied ---
            if current_step["act"] == "Entered Operating Room":
                # Check previous history for breaches
                history = [l for l in st.session_state.logs if l['Marker'] == active_marker]
                if history and "BREACH" in history[0]['Compliance']:
                    current_step["status"] = "❌ ACCESS DENIED: Re-scrubbing required."
                    st.error(f"ALERT: {staff_info['name']} attempted entry without proper hygiene!")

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
        log_df = pd.DataFrame(st.session_state.logs)
        st.dataframe(
            log_df, 
            use_container_width=True,
            column_config={
                "Timestamp": st.column_config.TextColumn(width="small"),
                "Marker": st.column_config.TextColumn(width="small"),
                "Name": st.column_config.TextColumn(width="small"),
                "Action": st.column_config.TextColumn(width="medium"),
                "Compliance": st.column_config.TextColumn(width="large")
            }
        )
    else:
        st.write("Awaiting AI signals...")

# --- Analytics Section ---
st.markdown("---")
st.subheader("📊 Daily Analytics Dashboard")
c1, c2, c3 = st.columns(3)

c1.metric("Today Cases", "14", "+3")
c2.metric("Avg. Compliance", "94.2%", "5.1%")
c3.metric("Risk Alerts", "2", "-30%")

st.markdown("#### Compliance Rate by Role")
chart_data = pd.DataFrame({
    'Role': ["Surgeon", "Nurse", "Anesthesiologist"],
    'Compliance (%)': [96, 88, 82]
})

# --- FIXED: Use Altair for Horizontal Labels ---
chart = alt.Chart(chart_data).mark_bar().encode(
    x=alt.X('Role:N', axis=alt.Axis(labelAngle=0)),  # Force horizontal labels
    y='Compliance (%):Q',
    color=alt.value('#007bff')
).properties(height=350)

st.altair_chart(chart, use_container_width=True)

st.caption("HaloTrack Prototype - Origin Weekend IMPACT Demo")