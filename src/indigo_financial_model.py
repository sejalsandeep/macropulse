
import csv
from pathlib import Path


DATA_PATH = (
    Path(__file__).resolve().parents[1]
    / "data"
    / "processed"
    / "indigo_financial_baseline.csv"
)

def load_baseline():

    with open(DATA_PATH, encoding="utf-8-sig", newline="") as file:

        rows = csv.DictReader(
            line for line in file if line.strip()
        )

        rows.fieldnames = [
            name.strip() for name in rows.fieldnames
        ]

        return {
            row["metric"]: float(row["amount_inr_crore"])
            for row in rows
        }


BASELINE = load_baseline()


def financial_statement_stress(
    revenue_impact,
    fuel_cost_change,
    fx_impact
):

    stressed_revenue = (
        BASELINE["operating_revenue"]
        + revenue_impact
    )

    stressed_income = (
        BASELINE["total_income"]
        + revenue_impact
    )

    stressed_fuel = (
        BASELINE["fuel_expense"]
        + fuel_cost_change
    )

    stressed_forex_loss = (
        BASELINE["forex_loss"]
        - fx_impact
    )

    stressed_expenses = (
        BASELINE["total_expenses"]
        + fuel_cost_change
        - fx_impact
    )

    stressed_pbt = stressed_income - stressed_expenses

    return {
        "operating_revenue": stressed_revenue,
        "total_income": stressed_income,
        "fuel_expense": stressed_fuel,
        "forex_loss": stressed_forex_loss,
        "total_expenses": stressed_expenses,
        "pbt": stressed_pbt
    }
