
class CategoryNode:                     # A node representing a category
    def __init__(self, category):      
        self.category = category        # Category name example Housing   
        self.expenses_ids = []          # An empty list, will contain/save ID:s for expenses in a category         
        self.left = None                # Node has no left kid
        self.right = None               # Node has no right kid 

def insert(root, category, expense_id):                 # Add an expense ID to a category in the BST.
    if root is None:                                    # Check if the tree is empty
        root = CategoryNode(category)                   # Create the first category node
        root.expenses_ids.append(expense_id)            # Save the expense ID
        return root                                     # Return the root

    current = root                                      # Start searching from the root
    while True:                                         # Keep searching until we find the right place
        if category == current.category:                # Check if the category already exists
            current.expenses_ids.append(expense_id)     # Add the ID to the existing category
            return root                                 # Return the root and stop

        if category < current.category:                          # If category comes before, go left
            if current.left is None:                             # Check if left child is empty / none 
                current.left = CategoryNode(category)            # Create a new category node
                current.left.expenses_ids.append(expense_id)     # Save the expense ID
                return root                                      # Return the root and stop
            current = current.left                               # Move to the left child
        else:                                                    # If category comes after, go right
            if current.right is None:                            # Check if right child is empty
                current.right = CategoryNode(category)           # Create a new category node
                current.right.expenses_ids.append(expense_id)    # Save the expense ID
                return root                                      # Return the root and stop
            current = current.right                              # Move to the right child

def find_category(root, wanted_category):                        # Search for a category in the BST
    current = root                                               # Start at the root node

    while current is not None:                                       # Keep searching while a node exist 
        if wanted_category == current.category:                  # Check if the category matches
            return current.expenses_ids                          # Return the expense IDs for thie category
        elif wanted_category < current.category:                 # Check if th ecategory comes befor 
            current = current.left                               # Move to left
        else:
            current = current.right 

    return None 
        





#--------------------------------------------- TEST ---------------------------------------------------------------------------
# root = None
# root = insert(root, "Food", 101)
# print(root.category)       # Expected: Food
# print(root.expenses_ids)   # Expected: [101]

# root = insert(root, "Food", 102)       # Add another expense to Food
# print(root.expenses_ids)               # Expected: [101, 102]

# root = insert(root, "Entertainment", 103)    # Add a new category
# print(root.left.category)                   # Expected: Entertainment
# print(root.left.expenses_ids)               # Expected: [103]

# root = insert(root, "Housing", 104)       # Add a category to the right
# print(root.right.category)               # Expected: Housing
# print(root.right.expenses_ids)           # Expected: [104]

# root = insert(root, "Shopping", 105)      # Add Shopping to the BST
# print(root.right.right.category)         # Expected: Shopping
# print(root.right.right.expenses_ids)     # Expected: [105]

# print(find_category(root, "Food"))       # Expected: [101, 102]
# print(find_category(root, "Shopping"))   # Expected: [105]
# print(find_category(root, "Travel"))     # Expected: None