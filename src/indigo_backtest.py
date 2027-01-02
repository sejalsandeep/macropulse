import csv
from pathlib import Path

DATA_PATH = (
    Path(__file__).resolve().parents[1]
    / "data"
    / "processed"
    / "indigo_historical_data.csv"
)

with open(
    DATA_PATH,
    encoding="utf-8-sig",
    newline=""
) as file:

    reader = csv.DictReader(
        line for line in file if line.strip()
    )

    reader.fieldnames = [
        name.strip() for name in reader.fieldnames
    ]

    data = list(reader)

    print("CSV columns:", reader.fieldnames)

baseline = data[0]
actual = data[1]

metrics = [
    "fuel_expense",
    "passenger_revenue",
    "pbt",
    "free_cash"
]

print("IndiGo Historical Benchmark")
print("All amounts in INR crore")
print("-" * 65)

for metric in metrics:

    predicted = float(baseline[metric])
    observed = float(actual[metric])

    error = predicted - observed

    print(
        f"{metric}: "
        f"Predicted = {predicted:,.2f} | "
        f"Actual = {observed:,.2f} | "
        f"Error = {error:,.2f}"
    )


