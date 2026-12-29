import asyncio

from semantic_kernel.functions import KernelArguments

from app.core.ai_engine import create_kernel


async def main():
    kernel = create_kernel()

    test_cases = [
        (
            "calculate_total_premium",
            {
                "base_premium": 12000,
                "additional_charges": 2000
            },
            14000.0
        ),
        (
            "calculate_discounted_premium",
            {
                "premium": 14000,
                "discount_percentage": 10
            },
            12600.0
        ),
        (
            "calculate_remaining_sum_insured",
            {
                "total_sum_insured": 500000,
                "claim_amount": 100000
            },
            400000.0
        )
    ]

    for function_name, arguments, expected in test_cases:
        result = await kernel.invoke(
            plugin_name="insurance_calculator",
            function_name=function_name,
            arguments=KernelArguments(**arguments)
        )

        actual = float(str(result))

        assert actual == expected, (
            f"{function_name}: expected {expected}, got {actual}"
        )

        print(f"{function_name}: {actual} - PASSED")

    print("\nAll integrated plugin tests passed!")


if __name__ == "__main__":
    asyncio.run(main())
