import unittest
from unittest.mock import patch, AsyncMock

from app.agents.coordinator_agent import run_coordinator


class TestCoordinator(unittest.IsolatedAsyncioTestCase):

    @patch(
        "app.agents.coordinator_agent.run_coverage_agent"
    )
    async def test_coverage_question(self, mock_agent):
        mock_agent.return_value = {
            "status": "NOT_SPECIFIED"
        }

        result = await run_coordinator(
            "Is dental treatment covered?"
        )

        self.assertEqual(result["agent"], "Coverage Agent")
        self.assertEqual(
            result["response"]["status"],
            "NOT_SPECIFIED"
        )
        mock_agent.assert_called_once()

    @patch(
        "app.agents.coordinator_agent.run_calculation_agent",
        new_callable=AsyncMock
    )
    async def test_calculation_question(self, mock_agent):
        mock_agent.return_value = "Total premium is 14000 rupees."

        result = await run_coordinator(
            "Calculate my total premium."
        )

        self.assertEqual(result["agent"], "Calculation Agent")
        self.assertEqual(
            result["response"],
            "Total premium is 14000 rupees."
        )
        mock_agent.assert_awaited_once()

    @patch(
        "app.agents.coordinator_agent.run_policy_agent",
        new_callable=AsyncMock
    )
    async def test_policy_question(self, mock_agent):
        mock_agent.return_value = "The sum insured is Rs. 5,00,000."

        result = await run_coordinator(
            "What is the sum insured?"
        )

        self.assertEqual(result["agent"], "Policy Agent")
        self.assertEqual(
            result["response"],
            "The sum insured is Rs. 5,00,000."
        )
        mock_agent.assert_awaited_once()

    async def test_empty_question(self):
        result = await run_coordinator("   ")

        self.assertIsNone(result["agent"])
        self.assertEqual(
            result["response"],
            "Please enter a question."
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
