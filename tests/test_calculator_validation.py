import unittest

from app.plugins.insurance_calculator import InsuranceCalculatorPlugin


class TestCalculatorValidation(unittest.TestCase):

    def setUp(self):
        self.calculator = InsuranceCalculatorPlugin()

    def test_negative_base_premium(self):
        with self.assertRaises(ValueError):
            self.calculator.calculate_total_premium(-1000, 200)

    def test_negative_additional_charges(self):
        with self.assertRaises(ValueError):
            self.calculator.calculate_total_premium(1000, -200)

    def test_discount_above_100(self):
        with self.assertRaises(ValueError):
            self.calculator.calculate_discounted_premium(10000, 110)

    def test_negative_discount(self):
        with self.assertRaises(ValueError):
            self.calculator.calculate_discounted_premium(10000, -10)

    def test_claim_exceeds_sum_insured(self):
        with self.assertRaises(ValueError):
            self.calculator.calculate_remaining_sum_insured(
                500000, 600000
            )

    def test_negative_claim_amount(self):
        with self.assertRaises(ValueError):
            self.calculator.calculate_remaining_sum_insured(
                500000, -1000
            )


if __name__ == "__main__":
    unittest.main(verbosity=2)
