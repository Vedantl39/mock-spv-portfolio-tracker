"""
Mock SPV Portfolio Tracker - Streamlit Dashboard
Self-directed learning project simulating capital markets SPV administration
"""

import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import datetime

st.set_page_config(
    page_title="SPV Portfolio Tracker",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Header
st.title("Mock SPV Portfolio Tracker")
st.caption(
    "Self-directed learning project simulating Irish capital markets "
    "Special Purpose Vehicle (SPV) administration. All entities, dates, "
    "and counterparties are mock data."
)
st.markdown("---")

# Load data
@st.cache_data
def load_data():
    file_path = "SPV_Portfolio_Tracker.xlsx"
    portfolio = pd.read_excel(file_path, sheet_name="Portfolio Overview", header=2)
    obligations = pd.read_excel(file_path, sheet_name="Statutory Obligations", header=2)
    aml = pd.read_excel(file_path, sheet_name="AML KYC Tracker", header=2)
    calendar = pd.read_excel(file_path, sheet_name="Transaction Calendar", header=2)
    return portfolio, obligations, aml, calendar

try:
    portfolio, obligations, aml, calendar = load_data()
except FileNotFoundError:
    st.error("SPV_Portfolio_Tracker.xlsx not found. Make sure the file is in the same directory as this script.")
    st.stop()

# Recalculate days columns at runtime (Excel formulas don't persist)
today = pd.Timestamp(datetime.now().date())
obligations["Days to Deadline"] = (pd.to_datetime(obligations["Next Filing Due"]) - today).dt.days
obligations["Status"] = obligations["Days to Deadline"].apply(
    lambda d: "OVERDUE" if d < 0 else ("DUE SOON" if d < 30 else "ON TRACK")
)
aml["Days to Refresh"] = (pd.to_datetime(aml["Next Refresh Due"]) - today).dt.days
calendar["Days Until Event"] = (pd.to_datetime(calendar["Next Event Date"]) - today).dt.days

# KPI Row
st.subheader("Portfolio Overview")
col1, col2, col3, col4 = st.columns(4)
col1.metric("Total SPVs", len(portfolio))
col2.metric(
    "Filings Due (30d)",
    len(obligations[(obligations["Days to Deadline"] >= 0) & (obligations["Days to Deadline"] < 30)]),
)
col3.metric(
    "KYC Refresh (60d)",
    len(aml[(aml["Days to Refresh"] >= 0) & (aml["Days to Refresh"] < 60)]),
)
col4.metric(
    "Events (14d)",
    len(calendar[(calendar["Days Until Event"] >= 0) & (calendar["Days Until Event"] < 14)]),
)

col5, col6, col7, col8 = st.columns(4)
col5.metric("Overdue Filings", len(obligations[obligations["Days to Deadline"] < 0]))
col6.metric("High Risk Entities", len(aml[aml["Risk Rating"] == "High"]))
col7.metric("PEP/Sanctions Under Review", len(aml[aml["PEP/Sanctions Status"] == "Under Review"]))
col8.metric("BO Register Outstanding", len(aml[aml["Beneficial Owner Register Updated"] == "N"]))

st.markdown("---")

# Charts row
st.subheader("Portfolio Composition")
chart1, chart2 = st.columns(2)

with chart1:
    deal_counts = portfolio["Deal Type"].value_counts().reset_index()
    deal_counts.columns = ["Deal Type", "Count"]
    fig1 = px.pie(
        deal_counts,
        names="Deal Type",
        values="Count",
        title="SPVs by Deal Type",
        color_discrete_sequence=px.colors.qualitative.Set2,
    )
    st.plotly_chart(fig1, use_container_width=True)

with chart2:
    risk_counts = aml["Risk Rating"].value_counts().reset_index()
    risk_counts.columns = ["Risk Rating", "Count"]
    risk_order = ["Low", "Medium", "High"]
    risk_counts["Risk Rating"] = pd.Categorical(risk_counts["Risk Rating"], categories=risk_order, ordered=True)
    risk_counts = risk_counts.sort_values("Risk Rating")
    fig2 = px.bar(
        risk_counts,
        x="Risk Rating",
        y="Count",
        title="Portfolio Risk Rating Distribution",
        color="Risk Rating",
        color_discrete_map={"Low": "#70AD47", "Medium": "#FFC000", "High": "#C00000"},
    )
    st.plotly_chart(fig2, use_container_width=True)

st.markdown("---")

# Risk register table
st.subheader("Upcoming Statutory Obligations (Top 10 by Urgency)")
display_obligations = obligations.sort_values("Days to Deadline").head(10).copy()
display_obligations["Annual Return Date (ARD)"] = pd.to_datetime(display_obligations["Annual Return Date (ARD)"]).dt.strftime("%d-%b-%Y")
display_obligations["B1 Filing Due"] = pd.to_datetime(display_obligations["B1 Filing Due"]).dt.strftime("%d-%b-%Y")
display_obligations["Next Filing Due"] = pd.to_datetime(display_obligations["Next Filing Due"]).dt.strftime("%d-%b-%Y")

def color_status(val):
    if val == "OVERDUE":
        return "background-color: #F8CBAD; color: #C00000; font-weight: bold"
    elif val == "DUE SOON":
        return "background-color: #FFE699; color: #9C5700; font-weight: bold"
    elif val == "ON TRACK":
        return "background-color: #C6E0B4; color: #375623; font-weight: bold"
    return ""

styled_obligations = display_obligations[["SPV ID", "Annual Return Date (ARD)", "B1 Filing Due", "Next Filing Due", "Days to Deadline", "Status"]].style

# Use .map for pandas 2.1+, fall back to .applymap for older versions
if hasattr(styled_obligations, "map"):
    styled_obligations = styled_obligations.map(color_status, subset=["Status"])
else:
    styled_obligations = styled_obligations.applymap(color_status, subset=["Status"])

st.dataframe(styled_obligations, use_container_width=True)

st.markdown("---")

# Per-SPV deep dive
st.subheader("Per-SPV Detail View")
selected = st.selectbox("Select an SPV to drill into:", portfolio["SPV ID"].tolist())

if selected:
    spv_detail = portfolio[portfolio["SPV ID"] == selected].iloc[0]
    spv_obligations = obligations[obligations["SPV ID"] == selected]
    spv_aml = aml[aml["SPV ID"] == selected]
    spv_calendar = calendar[calendar["SPV ID"] == selected].sort_values("Days Until Event")

    d1, d2, d3 = st.columns(3)
    with d1:
        st.markdown(f"**Entity Name:** {spv_detail['Entity Name']}")
        st.markdown(f"**Jurisdiction:** {spv_detail['Jurisdiction']}")
        st.markdown(f"**Deal Type:** {spv_detail['Deal Type']}")
    with d2:
        st.markdown(f"**Underlying Asset:** {spv_detail['Underlying Asset']}")
        st.markdown(f"**Originator:** {spv_detail['Originator']}")
        st.markdown(f"**Trustee:** {spv_detail['Trustee Role']}")
    with d3:
        st.markdown(f"**Status:** {spv_detail['Status']}")
        if not spv_aml.empty:
            risk = spv_aml.iloc[0]["Risk Rating"]
            st.markdown(f"**Risk Rating:** {risk}")
            st.markdown(f"**PEP/Sanctions:** {spv_aml.iloc[0]['PEP/Sanctions Status']}")

    st.markdown("**Statutory Obligations:**")
    st.dataframe(spv_obligations, use_container_width=True, hide_index=True)

    st.markdown("**AML / KYC Status:**")
    st.dataframe(spv_aml, use_container_width=True, hide_index=True)

    st.markdown("**Upcoming Transaction Events:**")
    st.dataframe(spv_calendar, use_container_width=True, hide_index=True)

st.markdown("---")
st.caption(
    "Built by Vedant Limaye as a self-directed learning project ahead of "
    "capital markets transaction work. Not real client data."
)
