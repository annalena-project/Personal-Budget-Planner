
class HashTable:
    def __init__(self, bucket_count=8):                         # Create the main list. 
        self.buckets = [[] for _ in range(bucket_count)]        # Each item is an empty bucket list.
        self.size =  0                                          # Start with 0 expenses because nothing has been added yet

    def _bucket_index(self, key):                               # Find which bucket the key belongs to.
        hash_code = hash(key)                                   # Convert the key to a hash number.
        return hash_code % len(self.buckets)                    # Find the bucket number where the key should go.

    def put(self, key, value):
        index = self._bucket_index(key)                         # Find the bucket number for this key.
        bucket = self.buckets[index]                            # Get the bucket at this index.

        # Step 2: Check if the key (ID) already exists in this bucket.
        for entry in bucket:                                    # Go through each saved entry in this bucket.
            if entry[0] == key:                                 # Check if the saved ID (entry[0]) matches the ID (key).
                # The ID already exists, so update its information instead of adding it again.                              
                entry[1] = value                                # If the IDs match, replace the old information with the new value.
                return 
        # Step 3: If the ID was not found, add the new expense to this bucket.
        bucket.append([key, value])                              # Add the new ID and its information to the bucket [key, value].
        self.size += 1                                           # Increase the number of saved expenses by 1.
        if self.load_factor() > 0.75:
            self.resize()                                        # Resize the hash table if the load factor exceeds 0.75


    def get(self, key):
        # Step 1: Use the ID (key) to find which bucket contains the expense.
        index = self._bucket_index(key)                          # Find the bucket number for the ID (key).
        bucket = self.buckets[index]                             # Get the bucket at this number (index).

        # Step 2: Search only the selected bucket.
        for expenses_key, stored_value in bucket:                # Go through each saved ID and its information in this bucket.
            if expenses_key == key:                              # Check if the saved ID (expenses_key) matches the ID (key).
                return stored_value                              # If the IDs match, return the saved expense information (stored_value).

        #  The loop ended without finding the key, error message.
        raise KeyError(f"No expense found for ID {key}.")

    def load_factor(self):
        # Divide the number of saved expenses (self.size) by the number of buckets.
        return self.size / len(self.buckets)

    def resize(self):
        old_buckets = self.buckets
        self.buckets = [[] for _ in range(len(old_buckets) * 2)]
        self.size = 0

        for bucket in old_buckets:
            for key, value in bucket:
                self.put(key, value)

    def display(self):
        # Go through each bucket using its index number.
        for index in range(len(self.buckets)):
            print(index, self.buckets[index])                   # Print the bucket number (index) and what is stored in that bucket.

    def delete(self, key):                                      # Removes information using a key
        bucket = self.buckets[self._bucket_index(key)]          # Finds the correct bucket
        for position in range(len(bucket)):                     # Go through each position in the bucket
            if bucket[position][0] == key:                      # Check if the ID matches the key
                bucket.pop(position)                            # Removes the entry
                self.size -= 1                                  # Decreases the number of entries by 1
                return True                                     # True = entry was removed 
        return False                                            # False = key not found 




# ------- Testing  ----------------------
# budget_map = HashTable()
# budget_map.put(101, "Rent")
# budget_map.put(102, "Groceries")

# print(budget_map.buckets)
# print(budget_map.size)
# budget_map.put(101, "Updated Rent")
# print(budget_map.get(101))

# budget_map = HashTable()

# budget_map.put(101, "Rent")
# budget_map.put(102, "Groceries")

# print(budget_map.delete(101))
# print(budget_map.size)

# print(budget_map.delete(999))
# #-----------------------------------------

# ---------- Test Hash Map with expense information ----------

# budget_map = HashTable()  # Create an empty Hash Map

# expense = {  # Store information about one expense
#     "name": "Rent",
#     "amount": 1200,
#     "category": "Housing",
#     "priority": 1
# }

# budget_map.put(101, expense)  # Add expense 101 to the Hash Map

# print("Original expense:", budget_map.get(101))  # Show the saved expense
# print("Size:", budget_map.size)  # Expected: 1

# expense["amount"] = 1500  # Change the amount from 1200 to 1500
# budget_map.put(101, expense)  # Update the existing expense

# print("Updated expense:", budget_map.get(101))  # Show the updated information
# print("Size after update:", budget_map.size)  # Expected: 1
