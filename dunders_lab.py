# DUNDERS LAB
# Experiment with Python's "Magic" methods.

class Transaction:
    def __init__(self, amount, category):
        self.amount = amount
        self.category = category

    def __repr__(self):
        """How the object looks in a list (for developers)."""
        return f"Transaction({self.amount}, '{self.category}')"

    def __add__(self, other):
        """TODO: Allow adding two transactions together by their amount!
        Example: t1 + t2 should return the sum of their amounts."""
        pass

# --- TASK ---
# 1. Create a few Transaction objects.
# 2. Print them in a list.
# 3. Try to add them: t1 + t2. 
# 4. Challenge: Implement __eq__ to compare if two transactions 
#    have the same amount and category.
