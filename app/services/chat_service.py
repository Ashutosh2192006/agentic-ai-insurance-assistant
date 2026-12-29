from semantic_kernel.contents import ChatHistory
from semantic_kernel.connectors.ai.ollama import (
    OllamaChatPromptExecutionSettings
)

from app.core.ai_engine import create_kernel


async def ask_ai(question: str) -> str:
    """Send a question to the local Llama model."""

    kernel = create_kernel()
    chat_service = kernel.get_service("ollama_local")

    chat_history = ChatHistory()

    chat_history.add_system_message(
        "You are an AI insurance assistant. "
        "Explain insurance concepts clearly and accurately. "
        "Do not invent policy details. "
        "If information is missing, clearly say so."
    )

    chat_history.add_user_message(question)

    execution_settings = OllamaChatPromptExecutionSettings(
        service_id="ollama_local"
    )

    response = await chat_service.get_chat_message_content(
        chat_history=chat_history,
        settings=execution_settings
    )

    return str(response)
