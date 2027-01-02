
import unittest

from src.indigo_fuel_stress import advanced_fuel_stress

from src.indigo_fx_risk import (
    fx_stress_test,
    international_fuel_shock
)

from src.indigo_financial_model import (
    BASELINE,
    financial_statement_stress
)

from src.indigo_liquidity_model import (
    liquidity_stress,
    liquidity_risk_indicators
)


class TestIndigoModel(unittest.TestCase):

    def test_zero_fuel_shock(self):

        result = advanced_fuel_stress(
            0.7, 0, 0, 0.5, 0.5
        )

        self.assertAlmostEqual(
            result["fuel_cost_change"], 0, places=2
        )

    def test_full_fuel_recovery(self):

        result = advanced_fuel_stress(
            0.7, 0.1, 0.1, 1, 0
        )

        self.assertAlmostEqual(
            result["pbt_impact"], 0, places=2
        )

    def test_fx_shock(self):

        result = fx_stress_test(3)

        self.assertAlmostEqual(
            result, -2700, places=2
        )

    def test_integrated_stress(self):

        effective_shock = international_fuel_shock(
            0.2, 95, 3
        )

        result = advanced_fuel_stress(
            0.7, 0.1, effective_shock, 0.5, 0.5
        )

        self.assertAlmostEqual(
            result["fuel_cost_change"],
            1408.99,
            places=2
        )

        self.assertAlmostEqual(
            result["revenue_impact"],
            340.23,
            places=2
        )

    def test_baseline_pbt(self):

        result = financial_statement_stress(
            0, 0, 0
        )

        self.assertAlmostEqual(
            result["pbt"],
            BASELINE["pbt"],
            places=2
        )

    def test_baseline_liquidity(self):

        result = liquidity_stress(
            0, 0, 0, 1, 1, 0
        )

        self.assertAlmostEqual(
            result["closing_cash"],
            40092.05,
            places=2
        )

    def test_unrealised_fx_cash_impact(self):

        result = liquidity_stress(
            0, 0, -2700, 1, 1, 0
        )

        self.assertAlmostEqual(
            result["closing_cash"],
            40092.05,
            places=2
        )

    def test_liquidity_buffer_breach(self):

        result = advanced_fuel_stress(
            0.7, 0.1, 0.2, 1, 2
        )

        liquidity = liquidity_stress(
            result["revenue_impact"],
            result["fuel_cost_change"],
            0, 1, 0.57, 0
        )

        risk = liquidity_risk_indicators(
            liquidity, 35000
        )

        self.assertEqual(
            risk["first_breach"], 3
        )

        self.assertAlmostEqual(
            risk["funding_gap"],
            0,
            places=2
        )


if __name__ == "__main__":
    unittest.main()