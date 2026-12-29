import asyncio

from app.agents.coordinator_agent import run_coordinator


async def main():
    print("=" * 55)
    print("          AI INSURANCE ASSISTANT")
    print("=" * 55)
    print("Ask questions about insurance policies, coverage,")
    print("premiums and claims.")
    print("Type 'exit' to quit.")
    print("-" * 55)

    while True:
        question = input("\nYou: ").strip()

        if question.lower() in {"exit", "quit"}:
            print("\nThank you for using AI Insurance Assistant!")
            break

        if not question:
            print("Please enter a question.")
            continue

        try:
            result = await run_coordinator(question)

            print(f"\nSelected Agent: {result['agent']}")
            print(f"Assistant: {result['response']}")

        except Exception as error:
            print(f"\nAn error occurred: {error}")


if __name__ == "__main__":
    asyncio.run(main())
