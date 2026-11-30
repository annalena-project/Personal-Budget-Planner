# Personal Budget Planner 💰

A Python program that helps users keep track of their monthly budget and expenses. Users can add, update, remove, and search for expenses, sort them by priority, and see how much money they have left in their budget.

The program uses a custom Hash Map to store expenses and find them by ID, and a Binary Search Tree (BST) to organize and search for expenses by category.

## Features

- Set and update a monthly budget
- Add, update, and remove expenses
- Search for expenses by ID or category
- Sort expenses by priority (High, Medium, Low)
- Calculate total expenses and remaining budget
- Display a warning when expenses exceed the monthly budget
- Handle invalid inputs with error messages


## ⚙️ Installation

### Prerequisites
- Python 3.10+
- Git
- pytest (for automated testing)

### Steps

1. **Clone the repository**

   ```bash
   git clone https://github.com/annalena-project/Personal-Budget-Planner.git
   cd Personal-Budget-Planner
   ```

2. **Run the program**

   ```bash
   python main.py
   ```

The program will start in the terminal and display the main menu, where users can manage their monthly budget and expenses.


## 🚀 Usage

When the program starts, users can choose from the following menu options:

| Option | Description |
|--------|-------------|
| 1. Set or Update Monthly Budget | Set or change the monthly budget |
| 2. Add Expense | Add a new expense with a name, amount, category, and priority |
| 3. View all Expenses by Priority | Display expenses sorted by High, Medium, and Low priority |
| 4. Search Expense by ID | Find an expense using its ID |
| 5. Search Expense by Category | Find expenses in a specific category |
| 6. Update Expense by ID | Update an existing expense |
| 7. Remove Expense by ID | Remove an expense using its ID |
| 8. View Budget Summary | Display the monthly budget, total expenses, and remaining budget |
| 9. Exit | Close the program |




## 📁 Project Structure

```text
Personal-Budget-Planner/
│
├── data_structures/
│   ├── hash_map.py          # Hash Map
│   └── bst.py               # Binary Search Tree
├── budget_manager.py        # Budget management
├── main.py                  # Main menu
├── test_budget_manager.py   # Automated tests
├── README.md                # Documentation
└── .gitignore               # Ignored files
```



## 🛠️ Data Structures Used

### Hash Map
The program uses a custom Hash Map to save expenses with their unique IDs. Each expense has a name, amount, category, and priority.

The Hash Map makes it easier and faster to search for, update, and remove expenses using their IDs. It uses buckets to store the expenses and handles collisions if two or more IDs end up in the same bucket.

### Binary Search Tree (BST)
The program uses a Binary Search Tree (BST) to organize expenses by category.

Each node represents a category and contains a list of expense IDs that belong to that category. The BST makes it possible to search for expenses by category and organizes the categories in alphabetical order.


## ⏱️ Time Complexity (Big-O)

| Operation | Data Structure | Average Case | Worst Case |
|-----------|----------------|--------------|------------|
| Add Expense | Hash Map + BST | O(log n) | O(n) |
| Search Expense by ID | Hash Map | O(1) | O(n) |
| Search Expense by Category | BST + Hash Map | O(log n + k) | O(n) |
| Update Expense | Hash Map + BST | O(log n) | O(n) |
| Remove Expense | Hash Map + BST | O(log n) | O(n) |
| Sort Expenses by Priority | Nested Loops | O(n²) | O(n²) |
| Calculate Total Expenses | Hash Map | O(n) | O(n) |
| Calculate Remaining Budget | Hash Map | O(n) | O(n) |

The Hash Map uses automatic resizing when the load factor exceeds 0.75. This helps keep searching, adding, and removing expenses efficient as more expenses are added.

The Binary Search Tree is not self-balancing, so operations can take longer if the tree becomes unbalanced.


## 🧪 Testing

The program has been tested with different inputs to check that the main features work correctly.

Tests include:
- Setting and updating the monthly budget
- Adding, updating, and removing expenses
- Searching for expenses by ID and category
- Searching for multiple expenses in the same category
- Sorting expenses by priority (High, Medium, Low)
- Checking total expenses and remaining budget
- Handling invalid inputs and expenses that do not exist
- Displaying a warning when expenses exceed the monthly budget
- Testing automatic Hash Map resizing when more expenses are added


### Automated Testing

The project includes 13 automated tests written using pytest.
The tests cover normal cases, boundary cases, and invalid input.

The tests cover:
- Setting the monthly budget
- Adding expenses
- Removing expenses
- Updating expenses
- Searching expenses by category
- Calculating total expenses and remaining budget
- Sorting expenses by priority
- Automatic Hash Map resizing
- Handling duplicate IDs
- Handling missing IDs
- Handling negative amounts
- Handling a zero budget
- Handling expenses that exceed the budget

To install pytest:

```bash
python -m pip install pytest
```

To run the tests:

```bash
python -m pytest -v
```

All 13 tests passed successfully.
