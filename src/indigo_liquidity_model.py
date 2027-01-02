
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