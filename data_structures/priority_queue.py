
class PriorityQueue:                   # A class that will store expenses based on their priority
    def __init__(self):
        self._heap = []                # Creates an empty list to store all entries / expenses.
        self._arrival_order = 0         # All new entry get a unique arrival number

    def __len__(self):                   # Check how many entries are in the queue 
        return len(self._heap)         # Return the number of entries / expenses in the queue

    def queue_is_empty(self):          # Checking if the Queue is empty 
        return len(self._heap) == 0    # returns True if empty, otherwisr False

    def enqueue(self, expense, priority):                   # Adds a new expense with priority
        entry = (priority, self._arrival_order, expense)     # Store the priority, arrival num and expense together
        self._arrival_order += 1                             # Increases the arrival number by 1
        self._heap.append(entry)                             # Fill the next free space at the bottom 
        self._shift_up(len(self._heap) - 1)                  # Moves the new entry/expense up if needed. index 1-1=0

    def _shift_up(self, index):                              # Moves an entry/expense upward to keep the heap in the correct order
        while index > 0:                                     # Keeps checking until the entry reaches the root or its correct position.
            parent = (index -1) // 2                         # Calculate which position the parent has in the heap 
            if self._heap[parent][:2] <= self._heap[index][:2]: # Check if the parent has higher or equal priority
                break                                           # Stop because the parent and expense are already in the correct order
            self._heap[parent], self._heap[index] = self._heap[index], self._heap[parent]    # Swap the expense with its parent
            index = parent                                                                   # Move to the parent's position in the heap and continue checking

    def peek(self):                                  # Looks at the highest-priority item without removing it.
        if self.queue_is_empty():                    # Check if Queue is empty
            return None                              # Return None if there are no expenses to remove
        return self._heap[0][2]                      # Return the expense with the highest priority without removing it from the queue

    def dequeue(self):                               # Removes and returns the highest-priority item.
        if self.queue_is_empty():                    # Check if Queue is empty
            return None                              # Return None of the Queue is empty 
        first = self._heap[0]                        # Save the expenses with the highest priority
        last = self._heap.pop()                      # Remove and save the last entry in the heap 
        if not self.queue_is_empty():                # Check if there are still expenses left
            self._heap[0] = last                     # Put the expense from the end of the heap list at index 0, where the removed expense was
            self._shift_down(0)                      # Move the entry down if needed to keep the correct priority order
        return first[2]                              # Return the expense that was removed from the queue 

    def _shift_down(self, index):                    # Move an expense down to keep the correct priority order
        size = len(self._heap)                       # Count how many expenses are in the heap
        while True:                                  # Keep checking until the expense is in the correct position
            left = 2 * index + 1                     # Find the index of the left child in the heap list
            right = 2 * index + 2                    # Find the index of the right child in the heap list
            if left >= size:                         # Check if there is no left child, since the heap fills from left to right
                break                                # Stop the loop because there are no more children to check

            # Compare the left and right children, choose the one with the highest priority,
            # and move the expense down if needed to keep the heap in the correct order.
            smaller = left                                                                    # Start by choosing the left child as the one with the smaller priority number
            if right < size and self._heap[right][:2] < self._heap[left][:2]:                 # Check if the right child has a smaller priority number than the left child              
                smaller = right                                                               # Choose the right child instead because it has the smaller priority number
            if self._heap[index][:2] <= self._heap[smaller][:2]:                              # Check if the parent already has higher or equal priority
                break                                                                         # Stop the loop because the parent is already in the correct position
            self._heap[index], self._heap[smaller] = self._heap[smaller], self._heap[index]   # Swap the parent and child to put them in the correct order
            index = smaller                                                                   # Move to the child's position and continue checking down the heap

    def update_priority(self, expense_id, new_priority):
        for index in range(len(self._heap)):                                   # Go through every position in the heap to look for the expense
            entry = self._heap[index]                                          # Get the expense information stored at this position
            if entry[2] == expense_id:                                         # Check if the ID in this entry matches the expense ID we want to update
                self._heap[index] = (new_priority, entry[1], entry[2])         # Create a new tuple with the new priority, but keep the original arrival order and expense ID

                if new_priority < entry[0]:                                        # If the new number is smaller than the old number, the expense now has higher priority
                    self._shift_up(index)                                          # Move the expense up in the heap until it is in the correct position
                elif new_priority > entry[0]:                                      # If the new number is larger than the old number, the expense now has lower priority
                    self._shift_down(index)                                        # Move the expense down in the heap until it is in the correct position
                return True                                                    # Stop searching and return True because the expense was found and updated
        return False                                                       # Return False if we checked the entire heap and could not find the expense ID

    def display_by_priority(self):
        temporary_queue = PriorityQueue()             # Create a separate queue so the original expenses are not removed
        temporary_queue._heap = self._heap.copy()     # Copy all heap entries, including their priority and arrival order
        result = [] 

        while not temporary_queue.queue_is_empty():
             expense_id = temporary_queue.dequeue()
             result.append(expense_id) 
        return result                                 # Return all expense IDs in priority order without removing them from the original queue

    def remove(self, expense_id):                                  # Remove one expense from the queue
        for index in range(len(self._heap)):                       # Go through every position in the heap
            if self._heap[index][2] == expense_id:                 # Check if this entry has the expense ID we want to remove
                last = self._heap.pop()                            # Remove the last entry in the heap

                if index < len(self._heap):                        # Check if the removed entry was not the last one
                    self._heap[index] = last                       # Put the last entry where the removed expense was

                    if index > 0 and self._heap[index][:2] < self._heap[(index - 1) // 2][:2]:  # Check if the expense has higher priority than its parent
                        self._shift_up(index)                      # Move the expense up to its correct position
                    else:
                        self._shift_down(index)                    # Move the expense down if needed

                return True                                       # Return True because the expense was removed

        return False                                              # Return False if the expense ID was not found
           



#--------  Test adding expenses with different priorities-------------------------------------
# pq = PriorityQueue()

# pq.enqueue("Shopping", 3)  # Low
# pq.enqueue("Food", 2)      # Medium
# pq.enqueue("Housing", 1)   # High

# print(pq.peek())           # Expected: Housing
# print(len(pq))             # Expected: 3

# print(pq.dequeue())  # Expected: Housing
# print(pq.peek())     # Expected: Food
# print(len(pq))       # Expected: 2

# ------------ Test expenses with the same priority  ----------------------------------------
# pq2 = PriorityQueue()

# pq2.enqueue("Groceries", 1)
# pq2.enqueue("Rent", 1)

# print(pq2.dequeue())  # Expected: Groceries
# print(pq2.dequeue())  # Expected: Rent

# ------------ Test an empty Priority Queue ------------------------------------------------
# pq3 = PriorityQueue()

# print(pq3.queue_is_empty())  # Expected: True
# print(pq3.peek())            # Expected: None
# print(pq3.dequeue())         # Expected: None

# ------------- Test Update ----------------------------------------------------------------
# pq = PriorityQueue()  # Create a new empty priority queue

# pq.enqueue(101, 1)  # Add expense 101 with High priority
# pq.enqueue(102, 2)  # Add expense 102 with Medium priority
# pq.enqueue(103, 3)  # Add expense 103 with Low priority

# print("Update priority:", pq.update_priority(103, 1))  # Change expense 103 from Low to High

# print("First:", pq.dequeue())   # Expected: 101
# print("Second:", pq.dequeue())  # Expected: 103
# print("Third:", pq.dequeue())   # Expected: 102    

# ---------- Test High to Low ----------

# pq = PriorityQueue()  # Create a new empty priority queue

# pq.enqueue(101, 1)  # Add expense 101 with High priority
# pq.enqueue(102, 2)  # Add expense 102 with Medium priority
# pq.enqueue(103, 3)  # Add expense 103 with Low priority

# print("Update priority:", pq.update_priority(101, 3))  # Change expense 101 from High to Low

# print("First:", pq.dequeue())   # Expected: 102
# print("Second:", pq.dequeue())  # Expected: 101
# print("Third:", pq.dequeue())   # Expected: 103


# # ---------- Test expense ID not found ----------

# pq = PriorityQueue()  # Create a new empty priority queue

# pq.enqueue(101, 1)  # Add expense 101 with High priority
# pq.enqueue(102, 2)  # Add expense 102 with Medium priority

# print("Update missing ID:", pq.update_priority(999, 1))  # Try to update expense 999, which does not exist

# ---------- Test display_by_priority() ----------

# pq = PriorityQueue()  # Create a new empty priority queue

# pq.enqueue(101, 3)  # Add expense 101 with Low priority
# pq.enqueue(102, 1)  # Add expense 102 with High priority
# pq.enqueue(103, 2)  # Add expense 103 with Medium priority
# pq.enqueue(104, 1)  # Add expense 104 with High priority

# print("Expenses in priority order:", pq.display_by_priority())  # Show all expense IDs from High to Low
# print("Number of expenses after display:", len(pq))  # Check that all four expenses are still in the original queue
# print("First expense still in queue:", pq.peek())  # Check that the highest-priority expense is still available

# ---------- Test remove() ----------

pq = PriorityQueue()

pq.enqueue(101, 1)  # High priority
pq.enqueue(102, 2)  # Medium priority
pq.enqueue(103, 3)  # Low priority
pq.enqueue(104, 1)  # High priority

print("Before removal:", pq.display_by_priority())  # Expected: [101, 104, 102, 103]

print("Remove 102:", pq.remove(102))  # Expected: True
print("After removing 102:", pq.display_by_priority())  # Expected: [101, 104, 103]

print("Remove 101:", pq.remove(101))  # Expected: True
print("After removing 101:", pq.display_by_priority())  # Expected: [104, 103]

print("Remove 103:", pq.remove(103))  # Expected: True
print("After removing 103:", pq.display_by_priority())  # Expected: [104]

print("Remove missing ID:", pq.remove(999))  # Expected: False
print("Final queue:", pq.display_by_priority())  # Expected: [104]
print("Number of expenses:", len(pq))  # Expected: 1


