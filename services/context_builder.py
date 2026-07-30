from data.customers import customers
from data.policies import policies
from data.claim_history import claim_history
from data.company_rules import company_rules


class ContextBuilder:

    def get_customer(self, customer_id):
        return customers.get(customer_id)

    def get_policy(self, policy_id):
        return policies.get(policy_id)

    def get_claims(self, customer_id):
        return [
            claim
            for claim in claim_history
            if claim["customer_id"] == customer_id
        ]

    def get_company_rules(self):
        return company_rules

    def build_context(self, customer_id):

        customer = self.get_customer(customer_id)

        if customer is None:
            return None

        customer_policies = [
            self.get_policy(policy_id)
            for policy_id in customer["policy_ids"]
            if self.get_policy(policy_id)
        ]

        customer_claims = self.get_claims(customer_id)

        return {
            "customer": customer,
            "policies": customer_policies,
            "claims": customer_claims,
            "rules": self.get_company_rules(),
        } 