class ResponseParser:

    @staticmethod
    def parse(response):

        if response is None:
            return "No response received."

        if isinstance(response, str):
            return response.strip()

        if hasattr(response, "content"):

            content = response.content

            if isinstance(content, str):
                return content.strip()

            if isinstance(content, list):

                text = []

                for block in content:

                    if isinstance(block, dict):
                        if block.get("type") == "text":
                            text.append(block.get("text", ""))

                if text:
                    return "\n".join(text).strip()

            return str(content).strip()

        return str(response).strip()