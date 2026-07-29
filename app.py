from models.gemini_model import get_llm


llm = get_llm()

response = llm.invoke("Hello Gemini! Introduce yourself in one sentence.")

print(response.content)