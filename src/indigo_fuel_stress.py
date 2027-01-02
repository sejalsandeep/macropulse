BASE_FUEL_COST = 9966.8
BASE_PASSENGER_REVENUE = 20652.2
BASE_LOAD_FACTOR = 0.803


def fuel_stress_test(shock, recovery):

    additional_cost = BASE_FUEL_COST * shock
    recovered_revenue = additional_cost * recovery
    pbt_impact = recovered_revenue - additional_cost

    return additional_cost, recovered_revenue, pbt_impact


def advanced_fuel_stress(
    domestic_share,
    domestic_shock,
    international_shock,
    recovery,
    elasticity
):

    international_share = 1 - domestic_share

    weighted_shock = (
        domestic_share * domestic_shock
        + international_share * international_shock
    )

    fuel_cost_change = BASE_FUEL_COST * weighted_shock

    target_revenue = fuel_cost_change * recovery

    fare_change = target_revenue / BASE_PASSENGER_REVENUE

    traffic_multiplier = 1 - elasticity * fare_change

    traffic_multiplier = min(
        1 / BASE_LOAD_FACTOR,
        max(0, traffic_multiplier)
    )

    traffic_change = traffic_multiplier - 1

    new_passenger_revenue = (
        BASE_PASSENGER_REVENUE
        * (1 + fare_change)
        * traffic_multiplier
    )

    revenue_impact = (
        new_passenger_revenue - BASE_PASSENGER_REVENUE
    )

    pbt_impact = revenue_impact - fuel_cost_change

    return {
        "weighted_shock": weighted_shock,
        "fuel_cost_change": fuel_cost_change,
        "fare_change": fare_change,
        "traffic_change": traffic_change,
        "revenue_impact": revenue_impact,
        "pbt_impact": pbt_impact
    }
        