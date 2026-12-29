from semantic_kernel.contents import ChatHistory
from semantic_kernel.connectors.ai.ollama import (
    OllamaChatPromptExecutionSettings
)
from semantic_kernel.connectors.ai.function_choice_behavior import (
    FunctionChoiceBehavior
)

from app.core.ai_engine import create_kernel
from app.core.function_tracker import register_function_tracker


async def ask_insurance_assistant(question: str) -> str:
    """Answer insurance questions with automatic calculator function calling."""

    kernel = create_kernel()

    register_function_tracker(kernel)

    chat_service = kernel.get_service("ollama_local")

    chat_history = ChatHistory()

    chat_history.add_system_message(
        "You are an AI insurance assistant. "
        "Use the insurance_calculator plugin for mathematical calculations. "
        "Explain calculations clearly and accurately. "
        "Never invent insurance policy details. "
        "If information is missing, clearly say so."
    )

    chat_history.add_user_message(question)

    settings = OllamaChatPromptExecutionSettings(
        service_id="ollama_local",
        function_choice_behavior=FunctionChoiceBehavior.Auto(
            auto_invoke=True,
            filters={
                "included_plugins": ["insurance_calculator"]
            }
        )
    )

    response = await chat_service.get_chat_message_content(
        chat_history=chat_history,
        settings=settings,
        kernel=kernel
    )

    return str(response)
