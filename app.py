from services.insurance_service import InsuranceService


assistant = InsuranceService()

customer_id = "C101"

question = input("Ask your insurance question: ")

response = assistant.ask(customer_id, question)

print("\nAI Response:\n")
print(response)