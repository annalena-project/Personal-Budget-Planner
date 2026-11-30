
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

def get_min_node(node):                  # Find the smallest category in a subtree
    current = node                       # Start at the given node
    while current.left is not None:      # Keep going left while a child exists
        current = current.left           # Move to the left child
    return current                       # Return the smallest node

def delete_category(node, wanted_category):  # Delete a category from the BST
    if node is None:                         # No matching category found
        return None                          # Return None if the node does not exist

    if wanted_category < node.category:
        node.left = delete_category(node.left, wanted_category)
    elif wanted_category > node.category:
        node.right = delete_category(node.right, wanted_category)
    else:
        if node.left is None:
            return node.right
        elif node.right is None:
            return node.left

        successor = get_min_node(node.right)
        node.category = successor.category
        node.expenses_ids = successor.expenses_ids 

        node.right = delete_category(node.right, successor.category)

    return node         # Return the updated node

def remove_expense_from_category(root, category, expense_id):   # Remove one expense ID from a category
    expense_ids = find_category(root, category)                 # Get the list of IDs for the category
    if expense_ids is None or expense_id not in expense_ids:    # Category or ID does not exist
        return root                                             # Nothing to remove

    expense_ids.remove(expense_id)                              # Remove only this expense ID
    if len(expense_ids) == 0:                                   # The category is now empty
        root = delete_category(root, category)                  # Remove the empty category node
    return root                                                 # Return the updated root
