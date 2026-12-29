from app.services.coverage_checker import check_coverage
from app.services.policy_loader import load_policy_documents


def run_coverage_agent(question: str) -> dict:
    """Check coverage using explicit evidence from policy documents."""

    if not question.strip():
        return {
            "status": "REQUIRES_REVIEW",
            "treatment": None,
            "message": "Please provide a coverage-related question."
        }

    documents = load_policy_documents()

    if not documents:
        return {
            "status": "REQUIRES_REVIEW",
            "treatment": None,
            "message": "No policy documents are currently available."
        }

    policy_text = "\n".join(
        document["content"] for document in documents
    )

    result = check_coverage(question, policy_text)

    result["sources"] = [
        document["source"] for document in documents
    ]

    return result
