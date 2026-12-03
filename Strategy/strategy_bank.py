# Strategy (Common Interface)
class CreditStrategy:
    def calculate(self, amount):
        pass


# Strategy A: Without Interest
class WithoutInterest(CreditStrategy):
    def calculate(self, amount):
        return amount


# Strategy B: With Interest
class WithInterest(CreditStrategy):
    def __init__(self, rate):
        self.rate = rate

    def calculate(self, amount):
        return amount + (amount * self.rate / 100)


# Context
class Bank:
    def __init__(self, strategy):
        self.strategy = strategy

    def get_credit(self, amount):
        return self.strategy.calculate(amount)


# Execution
def main():

    amount = 100000

    print("Credit Amount:", amount)

    # Test 1: Without Interest
    print("\n--- Without Interest ---")
    bank = Bank(WithoutInterest())
    print("Total to Pay:", bank.get_credit(amount))

    # Test 2: With Interest (5%)
    print("\n--- With Interest ---")
    bank = Bank(WithInterest(5))
    print("Total to Pay:", bank.get_credit(amount))


if __name__ == "__main__":
    main()