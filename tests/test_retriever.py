import unittest

from app.rag.retriever import retrieve_policy_chunks


class TestPolicyRetriever(unittest.TestCase):

    def test_retrieves_sum_insured_information(self):
        results = retrieve_policy_chunks(
            "What is the sum insured?",
            top_k=3
        )

        self.assertGreater(len(results), 0)

        combined_content = " ".join(
            result["content"] for result in results
        ).lower()

        self.assertIn("5,00,000", combined_content)

    def test_source_metadata_exists(self):
        results = retrieve_policy_chunks(
            "What is the hospitalization coverage?",
            top_k=3
        )

        self.assertGreater(len(results), 0)

        for result in results:
            self.assertIn("source", result)
            self.assertIn("chunk_id", result)
            self.assertIn("content", result)
            self.assertIn("score", result)

    def test_empty_query_returns_no_results(self):
        results = retrieve_policy_chunks("the is a")

        self.assertEqual(results, [])

    def test_invalid_top_k_raises_error(self):
        with self.assertRaises(ValueError):
            retrieve_policy_chunks(
                "What is hospitalization?",
                top_k=0
            )


if __name__ == "__main__":
    unittest.main()
