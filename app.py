
import streamlit as st
import pandas as pd
import os

st.set_page_config(
    page_title="Zippto Night Owl",
    page_icon="🌙",
    layout="wide"
)

st.title("🌙 Zippto Night Owl")
st.subheader("Are late-night orders making or losing money?")

st.markdown("""
An analytical dashboard exploring order trends,
contribution margins, refunds and delivery performance.
""")

st.info("Zippto Night Owl dashboard")

# Display generated EDA charts
chart_files = [
    "01_order_distribution.png",
    "02_contribution_margin.png",
    "03_city_contribution.png",
    "04_refund_rate.png",
    "05_night_repeat_rate.png",
    "06_experiment_lift.png",
    "07_on_time_delivery.png"
]

for chart in chart_files:
    path = os.path.join("reports", chart)

    if os.path.exists(path):
        st.image(path, caption=chart.replace("_", " ").replace(".png", "").title())
    else:
        st.warning(f"Chart not found: {path}")

st.success("Zippto Night Owl analysis dashboard loaded.")
