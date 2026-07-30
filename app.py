from data.customers import customers
from services.insurance_service import InsuranceService

assistant = InsuranceService()

line = "_" * 70

print(line)
print("        Context-Aware Insurance Assistant")
print(line)

print("\nAvailable Customers\n")

for customer_id, customer in customers.items():
    print(f"{customer_id} - {customer['name']}")

while True:

    customer_id = input("\nEnter Customer ID: ").strip().upper()

    if customer_id in customers:
        break

    print("\nInvalid Customer ID. Please select a valid customer.")

question = input("\nAsk your insurance question: ")

response = assistant.ask(customer_id, question)

print(f"\n{line}")
print("AI Response")
print(line)
print(response)
print(line)