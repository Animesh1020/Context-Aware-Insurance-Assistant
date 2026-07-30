from langchain_google_genai import ChatGoogleGenerativeAI

from config.settings import Settings


def get_llm():
    return ChatGoogleGenerativeAI(
        model=Settings.MODEL_NAME,
        google_api_key=Settings.GOOGLE_API_KEY,
        temperature=Settings.TEMPERATURE,
        max_output_tokens=Settings.MAX_OUTPUT_TOKENS,
    )