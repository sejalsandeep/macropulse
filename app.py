
import streamlit as st

from src.indigo_fuel_stress import (
    BASE_FUEL_COST,
    advanced_fuel_stress
)

from src.indigo_fx_risk import (
    FX_SENSITIVITY,
    fx_stress_test,
    international_fuel_shock
)

st.set_page_config(
    page_title="MacroPulse",
    layout="wide"
)

st.title("MacroPulse")
st.subheader("IndiGo | Integrated Macro Risk Simulator")

# FX assumptions

st.sidebar.header("Foreign Exchange Risk")

reference_rate = st.sidebar.number_input(
    "Reference USD-INR rate",
    min_value=50.0,
    max_value=150.0,
    value=95.0,
    step=0.5
)

fx_change = st.sidebar.slider(
    "USD-INR movement (₹)",
    -10.0, 10.0, 0.0, 0.1
)

# Fuel assumptions

st.sidebar.header("Fuel Risk")

domestic_share = st.sidebar.slider(
    "Domestic fuel expense share (%)",
    0, 100, 70
)

domestic_shock = st.sidebar.slider(
    "Domestic ATF price change (%)",
    -50.0, 100.0, 10.0, 0.1
)

usd_fuel_shock = st.sidebar.slider(
    "International fuel price change in USD (%)",
    -50.0, 100.0, 20.0, 0.1
)

effective_international_shock = international_fuel_shock(
    usd_fuel_shock / 100,
    reference_rate,
    fx_change
)

# Pricing and demand assumptions

st.sidebar.header("Pricing and Demand")

recovery = st.sidebar.slider(
    "Target fuel cost recovery (%)",
    0.0, 100.0, 50.0, 0.1
)

elasticity = st.sidebar.slider(
    "Demand elasticity magnitude",
    0.0, 2.0, 0.5, 0.1
)

# Run the financial models

result = advanced_fuel_stress(
    domestic_share / 100,
    domestic_shock / 100,
    effective_international_shock,
    recovery / 100,
    elasticity
)

fx_impact = fx_stress_test(fx_change)

combined_pbt_impact = result["pbt_impact"] + fx_impact

# Fuel risk dashboard

st.header("Fuel Risk")

a, b, c = st.columns(3)

a.metric(
    "Baseline Fuel Expense",
    f"₹{BASE_FUEL_COST:,.2f} cr"
)

b.metric(
    "International INR Fuel Shock",
    f"{effective_international_shock:.2%}"
)

c.metric(
    "Additional Fuel Expense",
    f"₹{result['fuel_cost_change']:,.2f} cr"
)

# Demand dashboard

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

# Integrated risk dashboard

st.header("Combined Financial Impact")

g, h, i = st.columns(3)

g.metric(
    "Fuel and Demand PBT Impact",
    f"₹{result['pbt_impact']:,.2f} cr"
)

h.metric(
    "FX Accounting Impact",
    f"₹{fx_impact:,.2f} cr"
)

i.metric(
    "Combined PBT Impact",
    f"₹{combined_pbt_impact:,.2f} cr"
)

st.warning(
    "Illustrative stress test, not a financial forecast. "
    "Fuel mix, elasticity, reference exchange rate "
    "and recovery rates are model assumptions."
)

st.caption(
    "Historical FX sensitivity may differ from "
    "current exposure. Combined impact assumes "
    "no overlap between operating and accounting "
    "exposures. FX accounting losses are not "
    "necessarily immediate cash outflows."
)