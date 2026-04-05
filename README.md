# Workshop 3: Building Flexible Systems (Advanced OOP)

In Session 3, we explore how to make our objects behave like native Python types and how to structure complex relationships.

## The Core Concept: Composition vs. Inheritance
- **Inheritance (IS-A):** A `SavingsAccount` **is a** `BankAccount`. It inherits everything.
- **Composition (HAS-A):** A `BankAccount` **has a** `Logger` or **has a** `List` of `Transactions`. 

**Pro Tip:** Favor composition for flexibility. Inheritance can lead to "Fragile Base Class" problems.

## The Python Data Model (Dunder Methods)
Why do we use `len(my_list)` instead of `my_list.get_size()`? Because of **Dunder (Double Under) methods**.
By implementing `__str__`, `__repr__`, and `__len__`, you make your custom classes work seamlessly with Python's built-in functions.

## The Task
1. **The Bank System:** Implement a base `Account` and a specialized `SavingsAccount`. 
2. **Behavioral Logic:** Override methods to handle interest or withdrawal limits.
3. **Magic Methods:** Implement `__str__` so that printing an account looks professional.

## Files in this Repo
- `bank_system.py`: The skeletal structure of the bank.
- `dunders_lab.py`: A playground to experiment with how Python interacts with your objects.

## AI Prompting Tip
Instead of asking AI to "Write a bank system," try:
- *"I have a base Account class. I want a SavingsAccount that inherits from it but overrides the 'withdraw' method to add a $5 fee if the balance is below $100. How do I use 'super()' correctly here?"*
- *"How can I implement __getitem__ in my Bank class so I can access accounts using bank[0] syntax?"*
