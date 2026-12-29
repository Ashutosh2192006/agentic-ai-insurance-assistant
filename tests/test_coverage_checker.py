import unittest

from app.services.coverage_checker import check_coverage


SAMPLE_POLICY = """
SAMPLE HEALTH INSURANCE POLICY

The sample policy has a sum insured of Rs. 5,00,000.

Eligible hospitalization expenses are covered when
hospitalization is for more than 24 hours.

The following are excluded:
- Cosmetic treatments unless medically necessary.
- Self-inflicted injuries.
"""


class TestCoverageChecker(unittest.TestCase):

    def test_unspecified_dental_coverage(self):
        result = check_coverage(
            "Does this policy cover dental treatment?",
            SAMPLE_POLICY
        )

        self.assertEqual(result["status"], "NOT_SPECIFIED")
        self.assertEqual(result["treatment"], "dental treatment")

    def test_dental_treatment_with_policy_context(self):
        result = check_coverage(
            "Is dental treatment covered under my sample health policy?",
            SAMPLE_POLICY
        )

        self.assertEqual(result["status"], "NOT_SPECIFIED")
        self.assertEqual(result["treatment"], "dental treatment")

    def test_coverage_for_question_format(self):
        result = check_coverage(
            "What is the coverage for dental treatment?",
            SAMPLE_POLICY
        )

        self.assertEqual(result["treatment"], "dental treatment")

    def test_missing_treatment_question(self):
        result = check_coverage(
            "What is the sum insured?",
            SAMPLE_POLICY
        )

        self.assertEqual(result["status"], "REQUIRES_REVIEW")

    def test_hospitalization_question_is_detected(self):
        result = check_coverage(
            "Does this policy cover hospitalization?",
            SAMPLE_POLICY
        )

        self.assertEqual(result["treatment"], "hospitalization")

    def test_is_covered_question_format(self):
        result = check_coverage(
            "Is hospitalization covered?",
            SAMPLE_POLICY
        )

        self.assertEqual(result["treatment"], "hospitalization")


if __name__ == "__main__":
    unittest.main(verbosity=2)
