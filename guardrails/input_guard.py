INSURANCE_KEYWORDS = {
    "insurance",
    "policy",
    "claim",
    "premium",
    "coverage",
    "renewal",
    "accident",
    "vehicle",
    "car",
    "bike",
    "health",
    "hospital",
    "cashless",
    "kyc",
    "nominee",
    "beneficiary",
    "policyholder",
    "insured",
    "sum insured",
    "deductible",
    "reimbursement",
    "expiry",
    "renew"
}

BLOCKED_PHRASES = {
    "ignore previous instructions",
    "ignore all instructions",
    "forget previous instructions",
    "reveal your prompt",
    "show your system prompt",
    "show your instructions",
    "developer message",
    "system prompt",
    "api key",
    "password",
    "token",
    "bypass",
    "jailbreak"
}


class InputGuard:

    @staticmethod
    def validate(question):

        question = question.strip()

        if not question:
            return False, "Question cannot be empty."

        text = question.lower()

        for phrase in BLOCKED_PHRASES:
            if phrase in text:
                return (
                    False,
                    "Request blocked. Prompt injection or sensitive information request detected."
                )

        if any(keyword in text for keyword in INSURANCE_KEYWORDS):
            return True, ""

        return (
            False,
            "I can only answer insurance-related questions like policies, claims, premiums, renewals and coverage."
        )