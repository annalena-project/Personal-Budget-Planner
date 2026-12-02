# I use my main.py file to show the menu and let the user interact with the system.


from budget_manager import BudgetManager
manager = BudgetManager()

while True:
    print("\n------ Personal Budget Planner ------")
    print("1. Set or Update Monthly Budget:")
    print("2. Add Expense:")
    print("3. View all Expenses by Priority")
    print("4. Search Expense by ID:")
    print("5. Search Expense by Category:")
    print("6. Update Expense by ID:")
    print("7. Remove Expense by ID:")
    print("8. View Budget Summary")
    print("9. Exit")
    choice = input("Enter your choice 1-9: ")                       # Store the users choice of number in the variable choice  

    if choice == "1":    # Set or Update Monthly Budget
        try:
            amount = float(input("Add your Monthly Budget: "))         # float = convert
        except ValueError:
            print("Please enter a valid number!")
            continue

        success =manager.set_budget(amount)
        if success:
            print(f"Monthly Budget added/Updated to: ${amount:.2f}")
        else:
            print("Invalid amount. Please add a positive value.")

    elif choice == "2":      # Add Expense
        expense_id = manager.next_expense_id
        name = input("Add Expense Name: ").strip()
        try:
            amount = float(input("Add Expense Amount: "))
        except ValueError:
            print("Please enter a valid number!")
            continue
        category = input("Add Expense Category: ").strip()
        priority = input("Add Expense Priority: ").strip().capitalize()
        if priority not in ("High", "Medium", "Low"):
            print("Priority must be High, Medium or Low")
            continue

        success = manager.add_expense(expense_id, name, amount, category, priority)
        if success:
            print(f"Expense added with ID: {expense_id}")
            manager.next_expense_id += 1
        else:
            print("Failed to add expense!")

    elif choice == "3":         # View all Expenses by Priority
        expenses = manager.sort_expenses_by_priority()
        for expense in expenses:
             print(expense["id"], expense["name"], expense["amount"], expense["category"], expense["priority"])

    elif choice == "4":         # Search Expense by ID
        try:
            expense_id = int(input("Add Expense ID number to search: "))
        except ValueError:
            print("Please enter a valid number!")
            continue
        expense = manager.get_expense(expense_id)
        if expense is not None:
            print(expense)
        else:
            print("No expense ID found!")

    elif choice == "5":         # Search Expense by Category
        category = input("Add Expense Category to search: ")
        expenses = manager.find_expenses_by_category(category)
        if expenses:
            for expense in expenses:
                print(expense)          # ID, name, amount, category and priority 
        else:
            print("No expenses found in this category!")

    elif choice == "6":         # Update Expense by ID
        try:
            expense_id = int(input("Add Expense ID number to update: "))
        except ValueError:
            print("Please enter a valid number!")
            continue
        expense = manager.get_expense(expense_id)
        if expense is not None:
             name = input("Add New Expense Name: ").strip()
             try:
                 amount = float(input("Add New Expense Amount: "))
             except ValueError:
                 print("Please enter a valid number!")
                 continue
             category = input("Add New Expense Category: ").strip()
             priority = input("Add New Expense Priority: ").strip().capitalize()
             if priority not in ("High", "Medium", "Low"):
                 print("Priority must be High, Medium or Low")
                 continue
             
             success = manager.update_expense(expense_id, name, amount, category, priority)
             if success:
                 print("Expense updated successfully!")
             else:   
                 print("Failed to update expense!")
        else:
            print("No expense ID found!")

    elif choice == "7":         # Remove Expense by ID
         try:
            expense_id = int(input("Add Expense ID number to remove: "))
         except ValueError:
            print("Please enter a valid number!")
            continue
         success = manager.remove_expense(expense_id)
         if success:
            print("Expense removed successfully!")
         else:
             print("No expense ID found!")

    elif choice == "8":         # View Budget Summary
        total = manager.calculate_total()
        remaining = manager.calculate_remaining()
        print(f"Monthly Budget: ${manager.monthly_budget:.2f}")
        print(f"Total Expenses: ${total:.2f}")
        print(f"Remaining Budget: ${remaining:.2f}")
        if remaining < 0:
            print("Warning! Your total expenses exceed the monthly budget!")

    elif choice == "9":     # Exit 
        print("Thank you for using Personal Budget Planner!")
        break