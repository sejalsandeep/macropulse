
import streamlit as st

from src.indigo_fuel_stress import (
    BASE_FUEL_COST,
    fuel_stress_test
)

st.set_page_config(
    page_title="MacroPulse",
    layout="wide"
)

st.title("MacroPulse")
st.subheader("IndiGo Fuel Risk Simulator")

st.metric(
    "Baseline Quarterly Fuel Expense",
    f"₹{BASE_FUEL_COST:,.2f} crore"
)

st.sidebar.header("Scenario Assumptions")

shock = st.sidebar.slider(
    "Fuel price change (%)",
    -50.0, 100.0, 10.0, 0.1
)

recovery = st.sidebar.slider(
    "Cost change passed through (%)",
    0.0, 100.0, 50.0, 0.1
)

cost, revenue, pbt = fuel_stress_test(
    shock / 100,
    recovery / 100
)

col1, col2, col3 = st.columns(3)

col1.metric(
    "Change in Fuel Expense",
    f"₹{cost:,.2f} crore"
)

col2.metric(
    "Revenue Impact",
    f"₹{revenue:,.2f} crore"
)

col3.metric(
    "PBT Impact",
    f"₹{pbt:,.2f} crore"
)

st.metric(
    "New Quarterly Fuel Expense",
    f"₹{BASE_FUEL_COST + cost:,.2f} crore"
)

st.info(
    "Model assumes unchanged passenger traffic, "
    "fuel consumption and other operating costs."
)