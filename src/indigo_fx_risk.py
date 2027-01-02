
FX_SENSITIVITY = 900.0


def fx_stress_test(exchange_rate_change):

    fx_impact = -FX_SENSITIVITY * exchange_rate_change

    return fx_impact
def international_fuel_shock(
    usd_fuel_shock,
    base_exchange_rate,
    exchange_rate_change
):

    fx_change = exchange_rate_change / base_exchange_rate

    inr_fuel_shock = (
        (1 + usd_fuel_shock)
        * (1 + fx_change)
        - 1
    )

    return inr_fuel_shock