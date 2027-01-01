
base_fuel_cost = 9966.8

fuel_shocks = [0.05, 0.10, 0.20]
recovery_rates = [0.00, 0.50, 1.00]

print("IndiGo Fuel Stress Test")
print("All amounts in INR crore")

for shock in fuel_shocks:
    for recovery in recovery_rates:

        additional_cost = base_fuel_cost * shock

        recovered_revenue = additional_cost * recovery

        pbt_impact = recovered_revenue - additional_cost

        print(
            f"Fuel shock: {shock:.0%} | "
            f"Recovery: {recovery:.0%} | "
            f"PBT impact: {pbt_impact:.2f}"
        )
        