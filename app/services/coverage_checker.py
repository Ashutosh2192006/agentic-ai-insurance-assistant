import re


def check_coverage(
    question: str,
    policy_text: str
) -> dict:
    """Classify policy information using explicit policy evidence."""

    question_lower = question.lower()
    policy_lower = policy_text.lower()

    treatment = None

    # Pattern 1: "Is dental treatment covered?"
    match = re.search(
        r"\b(?:is|are|was|were)\s+(.+?)\s+"
        r"(?:covered|excluded)\b",
        question_lower
    )

    if match:
        treatment = match.group(1).strip()

    # Pattern 2: "Coverage for dental treatment?"
    if not treatment:
        match = re.search(
            r"\bcoverage\s+for\s+(.+?)(?:\?|$)",
            question_lower
        )

        if match:
            treatment = match.group(1).strip()

    # Pattern 3: "Cover dental treatment"
    if not treatment:
        match = re.search(
            r"\bcover(?:s|ed)?\s+"
            r"(?:for\s+)?(.+?)(?:\?|$)",
            question_lower
        )

        if match:
            treatment = match.group(1).strip()

    if not treatment:
        return {
            "status": "REQUIRES_REVIEW",
            "treatment": None,
            "message": "The requested coverage needs further review."
        }

    treatment = re.sub(r"[?.!,]+$", "", treatment).strip()

    treatment_pattern = re.escape(treatment)

    covered_pattern = (
        rf"\b{treatment_pattern}\b.{{0,100}}\bcovered\b"
    )

    excluded_pattern = (
        rf"\b{treatment_pattern}\b.{{0,100}}\bexcluded\b"
    )

    if re.search(excluded_pattern, policy_lower):
        status = "EXCLUDED"
        message = "The policy explicitly mentions this treatment as excluded."

    elif re.search(covered_pattern, policy_lower):
        status = "COVERED"
        message = "The policy explicitly mentions this treatment as covered."

    else:
        status = "NOT_SPECIFIED"
        message = "The policy does not explicitly specify this treatment."

    return {
        "status": status,
        "treatment": treatment,
        "message": message
    }
