class GenericProduct:
    """Represents a generic product developed by the product team."""
    def __init__(self, name="Generic Data Processor"):
        self.name = name
        self.feedback_log = []

    def process_data_generic(self, data, filter_func=None):
        """Generic data processing, can apply an optional filter."""
        print(f"  Product '{self.name}' processing data (generic)...")
        if filter_func:
            processed_data = [item for item in data if filter_func(item)]
            return processed_data
        return list(data) # Return a copy

    def receive_feedback(self, feedback):
        """Simulates the product team receiving feedback from the FDE."""
        self.feedback_log.append(feedback)
        print(f"Product Team received feedback: '{feedback}'")

class Customer:
    """Represents a customer with unique requirements and system data."""
    def __init__(self, name, requirements, system_data):
        self.name = name
        self.requirements = requirements # e.g., "filter numbers > 10"
        self.system_data = system_data # e.g., [1, 5, 12, 8, 20]

class ForwardDeployedEngineer:
    """Simulates the Forward-Deployed Engineer (FDE) role.
    The FDE bridges the gap between the product and customer needs.
    """
    def __init__(self, name, product: GenericProduct):
        self.name = name
        self.product = product
        self.customer_adaptations = {} # To store specific adaptations per customer

    def understand_customer_needs(self, customer: Customer):
        """FDE understands the customer's unique requirements and context."""
        print(f"\n{self.name} (FDE) is understanding {customer.name}'s needs: '{customer.requirements}'")
        # In a real FDE scenario, this involves deep customer engagement,
        # technical analysis, and collaborative problem-solving.
        # Here, we simulate by parsing a simple requirement string to create an adaptation.

        if "filter numbers >" in customer.requirements:
            threshold = int(customer.requirements.split('>')[-1].strip())
            print(f"  -> Adapting product to filter numbers greater than {threshold}.")
            self.customer_adaptations[customer.name] = lambda x: x > threshold
        elif "filter numbers that are even" in customer.requirements:
            print(f"  -> Adapting product to filter even numbers.")
            self.customer_adaptations[customer.name] = lambda x: x % 2 == 0
        else:
            print(f"  -> No specific filter adaptation needed for '{customer.requirements}'. Using generic.")
            self.customer_adaptations[customer.name] = None # No specific filter

    def deploy_and_integrate(self, customer: Customer):
        """FDE deploys the adapted product and integrates it with the customer's system."""
        print(f"{self.name} (FDE) is deploying and integrating for {customer.name}...")
        adaptation_func = self.customer_adaptations.get(customer.name)

        # FDE ensures the product works seamlessly with customer's environment
        processed_data = self.product.process_data_generic(customer.system_data, adaptation_func)
        print(f"  Customer {customer.name}'s original data: {customer.system_data}")
        print(f"  Processed data for {customer.name}: {processed_data}")

        # Simulate gathering feedback based on the outcome
        feedback = self._generate_feedback(customer, processed_data)
        print(f"  Feedback gathered from {customer.name}: '{feedback}'")
        return feedback

    def _generate_feedback(self, customer: Customer, processed_data):
        # A simple feedback mechanism for demonstration
        if not processed_data and "filter" in customer.requirements:
            return f"Customer {customer.name} had no data matching '{customer.requirements}'. Needs review."
        elif len(processed_data) < len(customer.system_data) and "filter" in customer.requirements:
            return f"Customer {customer.name} successfully filtered data according to '{customer.requirements}'. Result count: {len(processed_data)}."
        else:
            return f"Customer {customer.name} processing completed. No specific issues."

    def report_feedback_to_product_team(self, feedback):
        """FDE acts as a bridge, bringing customer insights back to the product team."""
        self.product.receive_feedback(feedback)
        print(f"{self.name} (FDE) reported feedback to Product Team.")

def main():
    # 1. Initialize the Product
    product = GenericProduct()
    print(f"Product '{product.name}' initialized.")

    # 2. Initialize the FDE
    fde_alice = ForwardDeployedEngineer("Alice", product)
    print(f"FDE '{fde_alice.name}' initialized.")

    # 3. Define Customers with unique needs and data
    customer_a = Customer(
        name="GlobalCorp",
        requirements="filter numbers > 10",
        system_data=[1, 5, 12, 8, 20, 3, 15]
    )
    customer_b = Customer(
        name="InnovateTech",
        requirements="filter numbers that are even",
        system_data=[7, 2, 9, 4, 11, 6]
    )
    customer_c = Customer(
        name="StartupX",
        requirements="no specific filter, just process all",
        system_data=[100, 200, 300]
    )

    customers = [customer_a, customer_b, customer_c]

    # 4. FDE interacts with each customer
    all_feedback = []
    for customer in customers:
        # FDE understands customer's unique needs and adapts the product.
        fde_alice.understand_customer_needs(customer)

        # FDE ensures the product works seamlessly with customer's environment.
        customer_feedback = fde_alice.deploy_and_integrate(customer)
        all_feedback.append(customer_feedback)

    print("\n--- FDE Reporting Feedback ---")
    # 5. FDE aggregates and reports feedback to the Product Team
    for feedback in all_feedback:
        fde_alice.report_feedback_to_product_team(feedback)

    print("\n--- Product Team's Feedback Log ---")
    for i, fb in enumerate(product.feedback_log):
        print(f"  {i+1}. {fb}")

if __name__ == "__main__":
    main()
