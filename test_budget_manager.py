from budget_manager import BudgetManager

# Test 1: Set budget
def test_set_budget():
    manager = BudgetManager()
    manager.set_budget(1500)

    assert manager.monthly_budget == 1500

# Test 2: Add expense
def test_add_expense():
    manager = BudgetManager()
    manager.add_expense(101, "Groceries", 200, "Food", "High")

    expense = manager.get_expense(101)

    assert expense is not None
    assert expense["name"] == "Groceries"
    assert expense["amount"] == 200
    assert expense["category"] == "Food"
    assert expense["priority"] == "High"

# Test 3: Remove expense
def test_remove_expense():
    manager = BudgetManager()
    manager.add_expense(101, "Groceries", 200, "Food", "High")
    manager.remove_expense(101)

    assert manager.get_expense(101) is None
    assert manager.find_expenses_by_category("Food") == []

# Test 4: Update expense
def test_update_expense():
    manager = BudgetManager()
    manager.add_expense(101, "Groceries", 200, "Food", "Medium")
    manager.update_expense(101, "Groceries", 300, "Food", "High")

    expense = manager.get_expense(101)

    assert expense["amount"] == 300
    assert expense["priority"] == "High"

# Test 5: Search by category
def test_search_by_category():
    manager = BudgetManager()
    manager.add_expense(101, "Groceries", 200, "Food", "High")
    manager.add_expense(102, "Coffee", 50, "Food", "Low")
    manager.add_expense(103, "Bus", 30, "Transport", "Medium")

    expenses = manager.find_expenses_by_category("Food")

    assert len(expenses) == 2
    assert expenses[0]["category"] == "Food"
    assert expenses[1]["category"] == "Food"

# Test 6: Budget calculations
def test_budget_calculations():
    manager = BudgetManager()
    manager.set_budget(1500)
    manager.add_expense(101, "Groceries", 200, "Food", "High")
    manager.add_expense(102, "Bus", 50, "Transport", "Medium")

    assert manager.calculate_total() == 250
    assert manager.calculate_remaining() == 1250

# Test 7: Sort by priority
def test_sort_by_priority():
    manager = BudgetManager()
    manager.add_expense(101, "Coffee", 50, "Food", "Low")
    manager.add_expense(102, "Bus", 30, "Transport", "Medium")
    manager.add_expense(103, "Rent", 800, "Housing", "High")

    expenses = manager.sort_expenses_by_priority()

    assert expenses[0]["priority"] == "High"
    assert expenses[1]["priority"] == "Medium"
    assert expenses[2]["priority"] == "Low"

# Test 8: Hash Map resizing
def test_hash_map_resizing():
    manager = BudgetManager()

    for expense_id in range(101, 108):
        manager.add_expense(expense_id, "Test", 10, "Other", "Low")

    assert len(manager.expenses.buckets) == 16

    for expense_id in range(101, 108):
        assert manager.get_expense(expense_id) is not None

# Test 9: Duplicate ID
def test_duplicate_id():
    manager = BudgetManager()
    manager.add_expense(101, "Groceries", 200, "Food", "High")

    result = manager.add_expense(101, "Coffee", 50, "Food", "Low")

    assert result == False
    assert manager.get_expense(101)["name"] == "Groceries"

# Test 10: Missing ID
def test_missing_id():
    manager = BudgetManager()

    assert manager.get_expense(999) is None
    assert manager.remove_expense(999) == False

# Test 11: Negative amount
def test_negative_amount():
    manager = BudgetManager()

    result = manager.add_expense(101, "Groceries", -200, "Food", "High")

    assert result == False
    assert manager.get_expense(101) is None

# Test 12: Zero budget
def test_zero_budget():
    manager = BudgetManager()
    result = manager.set_budget(0)

    assert result == True
    assert manager.monthly_budget == 0
    assert manager.calculate_remaining() == 0

# Test 13: Over budget
def test_over_budget():
    manager = BudgetManager()
    manager.set_budget(100)
    manager.add_expense(101, "Groceries", 150, "Food", "High")

    assert manager.calculate_total() == 150
    assert manager.calculate_remaining() == -50
