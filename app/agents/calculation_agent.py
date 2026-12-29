from app.services.insurance_chat_service import ask_insurance_assistant


async def run_calculation_agent(question: str) -> str:
    """Handle insurance calculations using the calculator plugin."""

    if not question.strip():
        return "Please provide a calculation request."

    return await ask_insurance_assistant(question)
