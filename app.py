
import streamlit as st

from src.indigo_fuel_stress import (
    BASE_FUEL_COST,
    advanced_fuel_stress
)

st.set_page_config(
    page_title="MacroPulse",
    layout="wide"
)

st.title("MacroPulse")
st.subheader("IndiGo | Fuel and Demand Risk Simulator")

st.sidebar.header("Fuel Exposure")

domestic_share = st.sidebar.slider(
    "Domestic fuel expense share (%)",
    0, 100, 70
)

st.sidebar.write(
    f"International share: {100-domestic_share}%"
)

domestic_shock = st.sidebar.slider(
    "Domestic fuel price change (%)",
    -50.0, 100.0, 10.0, 0.1
)

international_shock = st.sidebar.slider(
    "International fuel price change in INR (%)",
    -50.0, 100.0, 20.0, 0.1
)

st.sidebar.header("Pricing and Demand")

recovery = st.sidebar.slider(
    "Target fuel cost recovery (%)",
    0.0, 100.0, 50.0, 0.1
)

elasticity = st.sidebar.slider(
    "Demand elasticity magnitude",
    0.0, 2.0, 0.5, 0.1
)

result = advanced_fuel_stress(
    domestic_share / 100,
    domestic_shock / 100,
    international_shock / 100,
    recovery / 100,
    elasticity
)

st.header("Fuel Risk")

a, b, c = st.columns(3)

a.metric(
    "Baseline Fuel Expense",
    f"₹{BASE_FUEL_COST:,.2f} cr"
)

b.metric(
    "Weighted Fuel Price Shock",
    f"{result['weighted_shock']:.2%}"
)

c.metric(
    "Change in Fuel Expense",
    f"₹{result['fuel_cost_change']:,.2f} cr"
)

st.header("Pricing and Demand Impact")

d, e, f = st.columns(3)

d.metric(
    "Required Fare Change",
    f"{result['fare_change']:.2%}"
)

e.metric(
    "Passenger Traffic Change",
    f"{result['traffic_change']:.2%}"
)

f.metric(
    "Passenger Revenue Impact",
    f"₹{result['revenue_impact']:,.2f} cr"
)

st.header("Profitability Impact")

st.metric(
    "PBT Impact",
    f"₹{result['pbt_impact']:,.2f} crore"
)

st.warning(
    "Fuel procurement mix, elasticity and recovery "
    "rates are scenario assumptions, not verified "
    "company disclosures."
)

st.caption(
    "Source: IndiGo Q2 FY27 results. "
    "Assumes fixed capacity, fuel consumption "
    "and other costs."
)