from semantic_kernel.contents import ChatHistory
from semantic_kernel.connectors.ai.ollama import (
    OllamaChatPromptExecutionSettings
)

from app.core.ai_engine import create_kernel
from app.rag.retriever import retrieve_policy_chunks
from app.services.policy_loader import load_policy_documents
from app.services.coverage_checker import check_coverage


async def answer_policy_question(question: str) -> str:
    """Answer insurance questions using RAG and explicit coverage rules."""

    documents = load_policy_documents()

    if not documents:
        return "No policy documents are currently available."

    full_policy_text = "\n".join(
        document["content"] for document in documents
    )

    coverage_result = check_coverage(
        question,
        full_policy_text
    )

    # Use deterministic rules for recognised treatment questions.
    if coverage_result["treatment"]:
        sources = ", ".join(
            document["source"] for document in documents
        )

        return (
            f"Coverage status: {coverage_result['status']}\n"
            f"Treatment: {coverage_result['treatment']}\n"
            f"Finding: {coverage_result['message']}\n"
            "A treatment-specific coverage limit must be verified "
            "separately from the overall sum insured.\n"
            f"Source: {sources}"
        )

    retrieved_chunks = retrieve_policy_chunks(question, top_k=3)

    if not retrieved_chunks:
        return (
            "I could not find relevant information in the "
            "available policy documents."
        )

    context = "\n".join(
        f"Source: {chunk['source']}\n"
        f"Chunk ID: {chunk['chunk_id']}\n"
        f"Content: {chunk['content']}"
        for chunk in retrieved_chunks
    )

    kernel = create_kernel()
    chat_service = kernel.get_service("ollama_local")

    chat_history = ChatHistory()

    chat_history.add_system_message(
        "You are a reliable insurance policy assistant. "
        "Use only the supplied policy context. "
        "Never invent benefits, exclusions or limits. "
        "Distinguish between covered, excluded and not specified. "
        "Not mentioned does not mean excluded. "
        "A general sum insured is not automatically a "
        "treatment-specific coverage limit. "
        "Include the source filename and chunk ID."
    )

    chat_history.add_user_message(
        f"Question: {question}\n\n"
        f"Retrieved Policy Context:\n{context}"
    )

    settings = OllamaChatPromptExecutionSettings(
        service_id="ollama_local"
    )

    response = await chat_service.get_chat_message_content(
        chat_history=chat_history,
        settings=settings
    )

    return str(response)
