import streamlit as st
import pandas as pd
from datetime import datetime
import time

# Basic page config
st.set_page_config(page_title="AntBox Copilot Demo", layout="centered")

# Initialize session state for the audit log
if 'audit_log' not in st.session_state:
    st.session_state.audit_log = []

st.title("AntBox Copilot - Internal Demo")
st.caption("Build for the Week-3 Trust Cliff problem. Mocked AI logic for the core trust flows.")

# Sidebar nav
page = st.sidebar.selectbox("Go to:", [
    "1. Day-1 Setup",
    "2. High Confidence Ticket",
    "3. Low Confidence / Override",
    "4. Audit Log"
])

st.markdown("---")

if page == "1. Day-1 Setup":
    st.header("Day-1 Policy Ingestion")
    st.write("Goal: Get the AI ready for the first real ticket in under 2 minutes.")

    policy_input = st.text_area("Paste your refund policy PDF text here:", height=150, placeholder="e.g. No refunds after 48 hours unless...")

    if st.button("Parse and Ingest"):
        if not policy_input:
            st.error("Please paste some text first.")
        else:
            # faking the API call
            with st.spinner("Parsing policy document..."):
                time.sleep(1.5) 
            st.success("Done! Policy ingested in 42 seconds. Ready for tickets.")
            st.info("Extracted rules: 1. 48h refund window. 2. Medical exceptions need manager approval.")

elif page == "2. High Confidence Ticket":
    st.header("High Confidence Case")
    st.write("Ticket #1042: 'Missed the tech summit due to a medical emergency. Want my $50 back.'")

    st.subheader("AI Suggestion")
    col1, col2 = st.columns([3, 1])

    with col1:
        st.markdown("**Recommendation:** DENY REFUND")
        st.markdown("**Reasoning:** Request made 72 hours after event. Strictly falls under the 48h rule.")
        st.markdown("**Source:** [Refund_Policy_v2.pdf > Section 4.2]")

    with col2:
        st.metric("Confidence", "96%")

    if st.button("Approve Decision"):
        st.session_state.audit_log.append({
            "Time": datetime.now().strftime("%H:%M:%S"),
            "Ticket": "#1042",
            "Action": "Approved AI Denial",
            "Confidence": "96%"
        })
        st.success("Logged. Ticket closed.")

elif page == "3. Low Confidence / Override":
    st.header("Low Confidence / Conflict Case")
    st.write("Ticket #1043: 'Bought ticket 2 days ago, need to cancel.'")

    st.warning("⚠️ POLICY CONFLICT DETECTED")
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("**Policy v1 (2024):** 48h window")
    with col2:
        st.markdown("**Policy v2 (2025):** 72h window")

    st.metric("AI Confidence", "42%")

    override_reason = st.text_input("Reason for override (required if overriding):")

    if st.button("Override: Approve Refund"):
        if override_reason:
            st.session_state.audit_log.append({
                "Time": datetime.now().strftime("%H:%M:%S"),
                "Ticket": "#1043",
                "Action": f"Overrode AI. Reason: {override_reason}",
                "Confidence": "42%"
            })
            st.success("Override saved. Refund processed.")
        else:
            st.error("You have to type a reason to override.")

elif page == "4. Audit Log":
    st.header("Audit Log & Trust Metrics")

    if len(st.session_state.audit_log) > 0:
        df = pd.DataFrame(st.session_state.audit_log)
        st.table(df)
    else:
        st.info("No actions yet. Go approve or override a ticket first.")

    st.markdown("---")
    st.subheader("System Metrics")
    overrides = len([x for x in st.session_state.audit_log if 'Overrode' in x['Action']])
    st.metric("Total Overrides", overrides)
    st.metric("AI Accuracy (Last 7 days)", "88%")
