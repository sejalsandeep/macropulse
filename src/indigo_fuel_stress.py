BASE_FUEL_COST = 9966.8


def fuel_stress_test(shock, recovery):

    additional_cost = BASE_FUEL_COST * shock

    recovered_revenue = additional_cost * recovery

    pbt_impact = recovered_revenue - additional_cost

    return additional_cost, recovered_revenue, pbt_impact
        