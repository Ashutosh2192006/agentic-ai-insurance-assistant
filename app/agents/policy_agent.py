from app.services.policy_qa import answer_policy_question


async def run_policy_agent(question: str) -> str:
    """Answer policy-related questions using document retrieval."""

    if not question.strip():
        return "Please provide a policy-related question."

    return await answer_policy_question(question)
