# dashboard.py - Simple monitoring dashboard

import streamlit as st
import json
import os
from datetime import datetime

st.set_page_config(
    page_title="The Sports Pulse HQ - Dashboard",
    page_icon="🏆",
    layout="wide"
)

st.title("🏆 The Sports Pulse HQ - Control Center")

# Load state
if os.path.exists('state.json'):
    with open('state.json', 'r') as f:
        state = json.load(f)
        stats = state.get('stats', {})
else:
    stats = {
        'videos_today': 0,
        'approved_today': 0,
        'rejected_today': 0,
        'costs_today': 0.00,
        'system_status': 'offline'
    }

# Status
status = stats.get('system_status', 'offline')
status_emoji = '🟢' if status == 'running' else '🔴'

st.markdown(f"### System Status: {status_emoji} {status.upper()}")
st.divider()

# Metrics
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Videos Today", stats.get('videos_today', 0))

with col2:
    st.metric("Approved", stats.get('approved_today', 0))

with col3:
    st.metric("Rejected", stats.get('rejected_today', 0))

with col4:
    st.metric("Costs Today", f"${stats.get('costs_today', 0.00):.2f}")

st.divider()

# Agent Status
st.subheader("🤖 AI Agents")

agents = [
    ("📰 Scout", "Monitoring news"),
    ("✍️ Writer", "Ready"),
    ("👁️ Quality", "Reviewing"),
    ("🎬 Producer", "Creating"),
    ("📤 Publisher", "Posting"),
    ("📱 Marketing", "Promoting"),
    ("📊 Analytics", "Tracking"),
    ("🧠 Strategy", "Learning"),
    ("💰 Financial", "Monitoring")
]

cols = st.columns(3)
for i, (name, status) in enumerate(agents):
    with cols[i % 3]:
        st.markdown(f"**{name}** 🟢")
        st.caption(status)

st.divider()

# Quick actions
col1, col2 = st.columns(2)

with col1:
    if st.button("🔄 Refresh"):
        st.rerun()

with col2:
    st.markdown("**Last Updated:** " + datetime.now().strftime("%I:%M %p"))

st.divider()

# Recent activity
st.subheader("📋 Activity Log")

if os.path.exists('activity.log'):
    with open('activity.log', 'r') as f:
        lines = f.readlines()[-20:]
        for line in lines:
            st.text(line.strip())
else:
    st.info("System will log activity here once running.")