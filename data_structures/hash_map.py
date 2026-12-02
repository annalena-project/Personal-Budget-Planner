
class HashTable:
    def __init__(self, bucket_count=8):                         
        self.buckets = [[] for _ in range(bucket_count)]      
        self.size =  0                                          

    def _bucket_index(self, key):                               # Finds the correct bucket 
        hash_code = hash(key)                                  
        return hash_code % len(self.buckets)                    # Modulo 

    def put(self, key, value):                                  # Add ot update value 
        index = self._bucket_index(key)                         
        bucket = self.buckets[index]                            

        # Check if the key (ID) already exists in this bucket.
        for entry in bucket:                                    
            if entry[0] == key:                                 
                # If ID already exists                               
                entry[1] = value                                 # Repplace old information with new 
                return 
        # If the ID was not found, add new key-value pair
        bucket.append([key, value])                             
        self.size += 1                                           
        if self.load_factor() > 0.75:
            self.resize()                                        # Resize the hash table if the load factor exceeds 75%


    def get(self, key):                                         # Show expense information 
        index = self._bucket_index(key)                          
        bucket = self.buckets[index]                             

        # Search only the selected bucket.
        for expenses_key, stored_value in bucket:                # Go through each saved key
            if expenses_key == key:                              
                return stored_value                             

        # No key match 
        raise KeyError(f"No expense found for ID {key}.")

    def load_factor(self):                                      # Check how full the Hash Table is 
        # Entries / nr buckets 
        return self.size / len(self.buckets)

    def resize(self):                                           
        old_buckets = self.buckets                                  # Saving old bucket and info 
        self.buckets = [[] for _ in range(len(old_buckets) * 2)]    # Double the number of buckets
        self.size = 0

        for bucket in old_buckets:
            for key, value in bucket:
                self.put(key, value)                                # Add key-value pairs to new hash table 

    def display(self):
        # Display all buckets and their stored expenses
        for index in range(len(self.buckets)):
            print(index, self.buckets[index])                   

    def delete(self, key):                                      # Removes key-value pair using a key
        bucket = self.buckets[self._bucket_index(key)]          
        for position in range(len(bucket)):                     
            if bucket[position][0] == key:                      
                bucket.pop(position)                           
                self.size -= 1                                  
                return True                                     # True = entry was removed 
        return False                                            # False = key not found 

