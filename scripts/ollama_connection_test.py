 
import asyncio

from semantic_kernel import Kernel
from semantic_kernel.connectors.ai.ollama import (
    OllamaChatCompletion,
    OllamaChatPromptExecutionSettings
)
from semantic_kernel.contents import ChatHistory


async def main():
    print("Starting Semantic Kernel with Ollama...")

    # 1. Create Semantic Kernel instance
    kernel = Kernel()

    # 2. Configure local Ollama service
    ollama_service = OllamaChatCompletion(
        service_id="ollama_local",
        ai_model_id="llama3.2:latest",
        host="http://localhost:11434"
    )

    # 3. Register Ollama service
    kernel.add_service(ollama_service)

    print("Ollama service registered successfully!")

    # 4. Create chat history
    chat_history = ChatHistory()

    chat_history.add_system_message(
        "You are a helpful AI assistant. "
        "Answer questions clearly and simply."
    )

    chat_history.add_user_message(
        "Explain Semantic Kernel in simple language "
        "with a practical example."
    )

    # 5. Get chat completion service
    chat_service = kernel.get_service("ollama_local")

    # 6. Configure execution settings
    execution_settings = OllamaChatPromptExecutionSettings(
        service_id="ollama_local"
    )

    print("\nSending request to local Llama 3.2...\n")

    # 7. Generate AI response
    response = await chat_service.get_chat_message_content(
        chat_history=chat_history,
        settings=execution_settings
    )

    # 8. Display response
    print("AI Response:")
    print(response)

    print("\nLocal AI test completed successfully!")


if __name__ == "__main__":
    asyncio.run(main())

