from semantic_kernel.functions import kernel_function


class InsuranceCalculatorPlugin:
    """Insurance-related mathematical calculations."""

    @kernel_function(
        name="calculate_total_premium",
        description="Calculate total premium from base premium and additional charges."
    )
    def calculate_total_premium(
        self,
        base_premium: float,
        additional_charges: float = 0
    ) -> float:
        if base_premium < 0 or additional_charges < 0:
            raise ValueError("Premium amounts cannot be negative")

        return round(base_premium + additional_charges, 2)

    @kernel_function(
        name="calculate_discounted_premium",
        description="Calculate premium after applying a discount percentage."
    )
    def calculate_discounted_premium(
        self,
        premium: float,
        discount_percentage: float
    ) -> float:
        if premium < 0:
            raise ValueError("Premium cannot be negative")

        if not 0 <= discount_percentage <= 100:
            raise ValueError("Discount must be between 0 and 100")

        discount = premium * discount_percentage / 100

        return round(premium - discount, 2)

    @kernel_function(
        name="calculate_remaining_sum_insured",
        description="Calculate remaining sum insured after a claim."
    )
    def calculate_remaining_sum_insured(
        self,
        total_sum_insured: float,
        claim_amount: float
    ) -> float:
        if total_sum_insured < 0 or claim_amount < 0:
            raise ValueError("Amounts cannot be negative")

        if claim_amount > total_sum_insured:
            raise ValueError("Claim amount cannot exceed sum insured")

        return round(total_sum_insured - claim_amount, 2)
