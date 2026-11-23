
from budget_manager import BudgetManager


# Test 1: Set budget
manager = BudgetManager()
manager.set_budget(1500)

if manager.monthly_budget == 1500:
    print("Test 1: Set budget - PASSED")
else:
    print("Test 1: Set budget - FAILED")


# Test 2: Add expense
manager = BudgetManager()
manager.add_expense(101, "Groceries", 200, "Food", "High")

expense = manager.get_expense(101)

if expense is not None and expense["name"] == "Groceries":
    print("Test 2: Add expense - PASSED")
else:
    print("Test 2: Add expense - FAILED")


# Test 3: Remove expense
manager = BudgetManager()
manager.add_expense(101, "Groceries", 200, "Food", "High")
manager.remove_expense(101)

if manager.get_expense(101) is None:
    print("Test 3: Remove expense - PASSED")
else:
    print("Test 3: Remove expense - FAILED")


# Test 4: Update expense
manager = BudgetManager()
manager.add_expense(101, "Groceries", 200, "Food", "Medium")
manager.update_expense(101, "Groceries", 300, "Food", "High")

expense = manager.get_expense(101)

if expense["amount"] == 300 and expense["priority"] == "High":
    print("Test 4: Update expense - PASSED")
else:
    print("Test 4: Update expense - FAILED")


# Test 5: Search by category
manager = BudgetManager()
manager.add_expense(101, "Groceries", 200, "Food", "High")
manager.add_expense(102, "Coffee", 50, "Food", "Low")
manager.add_expense(103, "Bus", 30, "Transport", "Medium")

expenses = manager.find_expenses_by_category("Food")

if len(expenses) == 2:
    print("Test 5: Search by category - PASSED")
else:
    print("Test 5: Search by category - FAILED")


# Test 6: Budget calculations
manager = BudgetManager()
manager.set_budget(1500)
manager.add_expense(101, "Groceries", 200, "Food", "High")
manager.add_expense(102, "Bus", 50, "Transport", "Medium")

if manager.calculate_total() == 250 and manager.calculate_remaining() == 1250:
    print("Test 6: Budget calculations - PASSED")
else:
    print("Test 6: Budget calculations - FAILED")


# Test 7: Sort by priority
manager = BudgetManager()
manager.add_expense(101, "Coffee", 50, "Food", "Low")
manager.add_expense(102, "Bus", 30, "Transport", "Medium")
manager.add_expense(103, "Rent", 800, "Housing", "High")

expenses = manager.sort_expenses_by_priority()

if (expenses[0]["priority"] == "High" and
    expenses[1]["priority"] == "Medium" and
    expenses[2]["priority"] == "Low"):
    print("Test 7: Sort by priority - PASSED")
else:
    print("Test 7: Sort by priority - FAILED")


# Test 8: Hash Map resizing
manager = BudgetManager()

for expense_id in range(101, 108):
    manager.add_expense(expense_id, "Test", 10, "Other", "Low")

if len(manager.expenses.buckets) == 16:
    print("Test 8: Hash Map resizing - PASSED")
else:
    print("Test 8: Hash Map resizing - FAILED")
