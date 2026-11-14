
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

    


