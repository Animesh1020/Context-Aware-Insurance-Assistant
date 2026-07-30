from guardrails.input_guard import InputGuard
from guardrails.output_guard import OutputGuard
from services.context_builder import ContextBuilder
from services.response_parser import ResponseParser
from prompts.insurance_prompt import insurance_prompt
from models.gemini_model import get_llm


class InsuranceService:

    def __init__(self):
        self.context_builder = ContextBuilder()
        self.llm = get_llm()

    def ask(self, customer_id, question):

        is_valid, message = InputGuard.validate(question)

        if not is_valid:
            return message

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

        response = self.llm.invoke(prompt)

        parsed_response = ResponseParser.parse(response)

        return OutputGuard.validate(parsed_response)