from services.context_builder import ContextBuilder
from prompts.insurance_prompt import insurance_prompt
from models.gemini_model import model


class InsuranceService:

    def __init__(self):
        self.context_builder = ContextBuilder()

    def ask(self, customer_id, question):

        context = self.context_builder.build_context(customer_id)

        if context is None:
            return "Customer not found."

        prompt = insurance_prompt.invoke(
            {
                "customer": context["customer"],
                "policy": context["policies"],
                "claims": context["claims"],
                "rules": context["rules"],
                "question": question,
            }
        )

        response = model.invoke(prompt)

        return response.content