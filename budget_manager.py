# BudgetManager handles budgets, expenses, calculations, and sorting.

from data_structures.hash_map import HashTable

class BudgetManager:

    def __init__(self):
        self.monthly_budget = 0
        self.expenses = HashTable()
        self.next_expense_id = 101

    # Set or update the monthly budget
    def set_budget(self, amount):
        if amount < 0:
            return False
        self.monthly_budget = amount
        return True

    # Add an expense
    def add_expense(self, expense_id, name, amount, category, priority):
        if amount < 0:
            return False

        # Check if the expense ID already exists
        if self.get_expense(expense_id) is not None:
            return False

        expense = {
            "id": expense_id,
            "name": name,
            "amount": amount,
            "category": category,
            "priority": priority
        }
        self.expenses.put(expense_id, expense)

        return True
    
    # Find an expense by ID
    def get_expense(self, expense_id):
        index = self.expenses._bucket_index(expense_id)
        bucket = self.expenses.buckets[index]

        for entry in bucket:
            if entry[0] == expense_id:
                return entry[1]

        return None
    
    # Remove an expense by ID
    def remove_expense(self, expense_id):
        expense = self.get_expense(expense_id)

        if expense is None:
            return False

        self.expenses.delete(expense_id)
        return True
    
    # Find expenses by category
    def find_expenses_by_category(self, category):
        expenses = []

        for bucket in self.expenses.buckets:
            for entry in bucket:
                # Check if the category matches
                if entry[1]["category"] == category:
                    # Append the matching expense
                    expenses.append(entry[1])

        return expenses
    
    # Update an expense by ID
    def update_expense(self, expense_id, name, amount, category, priority):
        expense = self.get_expense(expense_id)

        if expense is None:
            return False

        if amount < 0:
            return False

        expense = {
            "id": expense_id,
            "name": name,
            "amount": amount,
            "category": category,
            "priority": priority
        }    
        self.expenses.put(expense_id, expense)

        return True

      # Calculate total amount of expenses
    def calculate_total(self):                       
        total = 0
        for bucket in self.expenses.buckets:
            for entry in bucket:
                total += entry[1]["amount"]
        return total 

    # Calculate remaining budget
    def calculate_remaining(self):                  
        total_expenses = self.calculate_total()
        remaining_budget = self.monthly_budget - total_expenses 
        return remaining_budget 
    
    # Sort expenses by priority
    def sort_expenses_by_priority(self):              
        expenses = []
        for bucket in self.expenses.buckets:
            for entry in bucket:
                expenses.append(entry[1])

        order = {"High": 1, "Medium": 2, "Low": 3}

        for index in range(len(expenses)):
             for next_index in range(index + 1,len(expenses)):
                if order[expenses[index]["priority"]] > order[expenses[next_index]["priority"]]:
                    expenses[index], expenses[next_index] = expenses[next_index], expenses[index]
                   
        return expenses
                            