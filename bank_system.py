class Account:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance
        self.transactions = [] # List of Transaction objects (Composition)

    def deposit(self, amount):
        """Adds to the balance and records a transaction."""
        pass

    def withdraw(self, amount):
        """Subtracts from the balance if enough funds exist. 
        Think: Should this method return a boolean or raise an exception?"""
        pass

    def __str__(self):
        """TODO: Should return 'Account Owner: [name], Balance: $[balance]'"""
        pass

    def __len__(self):
        """TODO: Should return the total number of transactions."""
        pass


class SavingsAccount(Account):
    def __init__(self, owner, balance=0, interest_rate=0.02):
        # TODO: Call the parent __init__ using super()
        pass

    def add_interest(self):
        """Calculates and deposits interest based on the balance."""
        pass

    def withdraw(self, amount):
        """TODO: Add a 'Withdrawal Limit' or a 'Penalty' 
        to show how to override parent behavior."""
        pass


if __name__ == "__main__":
    # Test your classes here.
    # Try printing an Account object to see if __str__ works!
    acc = Account("John Doe", 1000)
    print(acc)
