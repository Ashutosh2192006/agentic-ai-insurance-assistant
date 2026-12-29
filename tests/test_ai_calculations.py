import asyncio

from app.services.insurance_chat_service import ask_insurance_assistant


async def main():
    questions = [
        "My base premium is 12000 rupees and additional charges are 2000 rupees. Calculate the total premium.",
        "My insurance premium is 14000 rupees. Apply a 10 percent discount.",
        "My total sum insured is 500000 rupees and I have made a claim of 100000 rupees. Calculate the remaining sum insured."
    ]

    for index, question in enumerate(questions, start=1):
        print(f"\nTEST {index}")
        print("Question:", question)

        answer = await ask_insurance_assistant(question)

        print("Answer:", answer)
        print("=" * 65)


if __name__ == "__main__":
    asyncio.run(main())
