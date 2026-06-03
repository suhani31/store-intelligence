import streamlit as st
import json

st.set_page_config(
    page_title="Store Intelligence Dashboard",
    layout="wide"
)

st.title("🛍️ Store Intelligence Dashboard")

with open("analytics.json", "r") as f:
    analytics = json.load(f)

with open("advanced_analytics.json", "r") as f:
    advanced = json.load(f)

col1, col2 = st.columns(2)

with col1:
    st.metric(
        "Total Visitors",
        analytics["total_unique_visitors"]
    )

with col2:
    st.metric(
        "Total Events",
        analytics["total_events"]
    )

import pandas as pd

st.subheader("Visitor Tracking Summary")

visitor_data = pd.DataFrame(
    list(advanced["visitor_details"].items()),
    columns=["Track ID", "Appearances"]
)

st.dataframe(visitor_data)

st.subheader("Visitor Activity Chart")

st.bar_chart(
    visitor_data.set_index("Track ID")
)
st.subheader("Top 5 Visitors")

top_visitors = visitor_data.sort_values(
    by="Appearances",
    ascending=False
).head(5)

st.dataframe(top_visitors)


st.metric(
    "Most Active Visitor",
    advanced["most_active_visitor"]["track_id"]
)

st.metric(
    "Average Appearances",
    advanced["average_appearances"]
)