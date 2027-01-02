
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
from src.indigo_liquidity_model import liquidity_stress

st.sidebar.header("Liquidity Assumptions")

revenue_collection = st.sidebar.slider(
    "Incremental revenue cash collection (%)",
    0, 100, 100
)

fuel_payment = st.sidebar.slider(
    "Incremental fuel cost paid in cash (%)",
    0, 100, 100
)

fx_cash_settlement = st.sidebar.slider(
    "Illustrative one-off FX cash settlement (%)",
    0, 100, 0
)

liquidity = liquidity_stress(
    result["revenue_impact"],
    result["fuel_cost_change"],
    fx_impact,
    revenue_collection / 100,
    fuel_payment / 100,
    fx_cash_settlement / 100
)

st.divider()

st.header("Liquidity Stress Testing")

j, k, l = st.columns(3)

j.metric(
    "Opening Free Cash",
    f"₹{liquidity['opening_cash']:,.2f} cr"
)

k.metric(
    "Stressed Quarterly Cash Flow",
    f"₹{liquidity['stressed_cash_flow']:,.2f} cr"
)

l.metric(
    "Estimated Closing Free Cash",
    f"₹{liquidity['closing_cash']:,.2f} cr"
)

m, n = st.columns(2)

m.metric(
    "Recurring Monthly Cash Burn",
    f"₹{liquidity['monthly_cash_burn']:,.2f} cr"
)

n.metric(
    "Reported Current Ratio",
    f"{liquidity['current_ratio']:.2f}x"
)

st.subheader("Four-Quarter Liquidity Stress Path")

from src.indigo_liquidity_model import liquidity_risk_indicators

minimum_cash = st.sidebar.slider(
    "Minimum free cash buffer (INR crore)",
    min_value=0,
    max_value=60000,
    value=30000,
    step=500
)

risk = liquidity_risk_indicators(
    liquidity,
    minimum_cash
)

st.line_chart({
    "Projected Free Cash": liquidity["cash_path"],
    "Minimum Cash Buffer": [
        minimum_cash
    ] * len(liquidity["cash_path"])
})

st.subheader("Liquidity Risk Indicators")

col1, col2, col3 = st.columns(3)

runway = risk["cash_runway"]
buffer_months = risk["months_to_buffer"]

col1.metric(
    "Cash Runway (Months)",
    f"{runway:.2f}" if runway is not None
    else "No recurring burn"
)

col2.metric(
    "Cash Headroom",
    f"₹{risk['cash_headroom']:,.2f} cr"
)

col3.metric(
    "Months Until Buffer Breach",
    f"{buffer_months:.2f}"
    if buffer_months is not None
    else "No recurring burn"
)

if risk["first_breach"] is not None:
    st.error(
        f"Liquidity warning: Minimum cash buffer "
        f"reached or breached in Q{risk['first_breach']}."
    )
else:
    st.success(
        "No minimum cash buffer breach within "
        "the four-quarter scenario."
    )

st.metric(
    "Maximum Buffer Shortfall",
    f"₹{risk['buffer_shortfall']:,.2f} cr"
)

st.metric(
    "Estimated Funding Gap",
    f"₹{risk['funding_gap']:,.2f} cr"
)

st.caption(
    "Minimum cash buffer is an illustrative assumption. "
    "Runway estimates start at the end of the first "
    "stressed quarter and assume constant recurring burn."
)

st.caption(
    "Quarter 0 represents reported free cash. "
    "Subsequent quarters assume recurring stress "
    "and no new financing. FX cash settlement "
    "is treated as a one-off scenario assumption."
)

st.warning(
    "Cash flow is estimated using H1 FY27 averages. "
    "This is not a full cash flow forecast. "
    "Future debt maturities, working capital changes "
    "and FX payment schedules are not fully modelled."
)