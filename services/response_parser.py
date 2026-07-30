class ResponseParser:

    @staticmethod
    def parse(response):

        if response is None:
            return "No response received."

        if isinstance(response, str):
            return response.strip()

        if hasattr(response, "content"):
            return str(response.content).strip()

        return str(response).strip()