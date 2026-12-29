from app.agents.policy_agent import run_policy_agent
from app.agents.calculation_agent import run_calculation_agent
from app.agents.coverage_agent import run_coverage_agent


async def run_coordinator(question: str) -> dict:
    """Route user questions to the appropriate specialized agent."""

    if not question.strip():
        return {
            "agent": None,
            "response": "Please enter a question."
        }

    normalized_question = question.lower()

    coverage_keywords = [
        "covered", "coverage", "exclude",
        "exclusion", "eligible treatment"
    ]

    calculation_keywords = [
        "calculate", "compute", "discount",
        "remaining sum insured", "total premium",
        "additional charges", "claim amount"
    ]

    if any(word in normalized_question for word in coverage_keywords):
        agent_name = "Coverage Agent"
        response = run_coverage_agent(question)

    elif any(word in normalized_question for word in calculation_keywords):
        agent_name = "Calculation Agent"
        response = await run_calculation_agent(question)

    else:
        agent_name = "Policy Agent"
        response = await run_policy_agent(question)

    return {
        "agent": agent_name,
        "response": response
    }
