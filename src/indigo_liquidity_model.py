
from src.indigo_financial_model import BASELINE


def liquidity_stress(
    revenue_impact,
    fuel_cost_change,
    fx_impact,
    revenue_collection,
    fuel_payment,
    fx_cash_settlement
):

    baseline_quarterly_cash_flow = (
        BASELINE["operating_cash_flow"]
        + BASELINE["interest_received"]
        - BASELINE["lease_principal_paid"]
        - BASELINE["lease_interest_paid"]
        - BASELINE["borrowing_interest_paid"]
        - BASELINE["capital_expenditure"]
        - BASELINE["capitalised_overhaul"]
    ) / 2

    operating_cash_impact = (
        revenue_impact * revenue_collection
        - fuel_cost_change * fuel_payment
    )

    fx_cash_impact = fx_impact * fx_cash_settlement

    recurring_cash_flow = (
        baseline_quarterly_cash_flow
        + operating_cash_impact
    )

    stressed_cash_flow = (
        recurring_cash_flow + fx_cash_impact
    )

    opening_cash = BASELINE["free_cash"]

    closing_cash = opening_cash + stressed_cash_flow

    monthly_cash_burn = max(
        0, -recurring_cash_flow / 3
    )

    current_ratio = (
        BASELINE["current_assets"]
        / BASELINE["current_liabilities"]
    )

    cash_path = [opening_cash]

    for quarter in range(1, 5):
        cash_path.append(
            opening_cash
            + fx_cash_impact
            + recurring_cash_flow * quarter
        )

    return {
        "baseline_cash_flow": baseline_quarterly_cash_flow,
        "stressed_cash_flow": stressed_cash_flow,
        "opening_cash": opening_cash,
        "closing_cash": closing_cash,
        "monthly_cash_burn": monthly_cash_burn,
        "current_ratio": current_ratio,
        "cash_path": cash_path
    }
def liquidity_risk_indicators(liquidity, minimum_cash):

    closing_cash = liquidity["closing_cash"]
    monthly_burn = liquidity["monthly_cash_burn"]
    cash_path = liquidity["cash_path"]

    cash_headroom = closing_cash - minimum_cash

    if closing_cash <= 0:
        cash_runway = 0
    elif monthly_burn > 0:
        cash_runway = closing_cash / monthly_burn
    else:
        cash_runway = None

    if cash_headroom <= 0:
        months_to_buffer = 0
    elif monthly_burn > 0:
        months_to_buffer = cash_headroom / monthly_burn
    else:
        months_to_buffer = None

    first_breach = None

    for quarter, cash in enumerate(cash_path):
        if cash <= minimum_cash:
            first_breach = quarter
            break

    minimum_projected_cash = min(cash_path)

    buffer_shortfall = max(
        0, minimum_cash - minimum_projected_cash
    )

    funding_gap = max(0, -minimum_projected_cash)

    return {
        "cash_runway": cash_runway,
        "cash_headroom": cash_headroom,
        "months_to_buffer": months_to_buffer,
        "first_breach": first_breach,
        "buffer_shortfall": buffer_shortfall,
        "funding_gap": funding_gap
    }