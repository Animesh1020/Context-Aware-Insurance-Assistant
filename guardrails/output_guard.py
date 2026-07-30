BLOCKED_OUTPUTS = {
    "api key",
    "password",
    "token",
    "system prompt",
    "developer message"
}


class OutputGuard:

    @staticmethod
    def validate(response):

        if response is None:
            return "Sorry, I couldn't generate a response. Please try again."

        response = str(response).strip()

        if not response:
            return "No response generated."

        lower_response = response.lower()

        for item in BLOCKED_OUTPUTS:
            if item in lower_response:
                return "Response blocked due to sensitive information."

        if len(response) > 4000:
            response = response[:4000] + "\n\n(Response truncated...)"

        return response