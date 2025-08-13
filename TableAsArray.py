from Array import Array

class Table:
    """
    A table implemented using a static array of (key, value) pairs.
    """

    MAX_SIZE = 1000  

    def __init__(self):
        """
        Purpose: Create an empty table using an array with fixed size.
        """
        self._table = Array((0,), (self.MAX_SIZE - 1,))
        self._size = 0  

    def isempty(self):
        """
        Purpose: Check if the table is empty.
        Returns: True if table has no elements, otherwise False.
        Complexity: O(1)
        """
        return self._size == 0

    def insert(self, key, obj):
        """
        Purpose: Insert a new key-value pair, or replace value if key already exists.
        Parameters: 
            key - the key (must be comparable)
            obj - the value to store
        Complexity: O(n) in worst case
        """
        for i in range(self._size):
            k, _ = self._table.inspectValue((i,))
            if k == key:
                self._table.setValue((i,), (key, obj))
                return

        if self._size < self.MAX_SIZE:
            self._table.setValue((self._size,), (key, obj))
            self._size += 1
    
    def lookup(self, key):
        """
        Purpose: Find value associated with given key.
        Parameters: 
            key - the key to look for
        Returns: (True, value) if found, else (False, None)
        Complexity: O(n)
        """
        for i in range(self._size):
            k, v = self._table.inspectValue((i,))
            if k == key:
                return (True, v)
        return (False, None)

    def remove(self, key):
        """
        Purpose: Remove the key and its associated value if it exists.
        Parameters: 
            key - the key to remove
        Complexity: O(n)
        """
        for i in range(self._size):
            k, _ = self._table.inspectValue((i,))
            if k == key:
                for j in range(i, self._size - 1):
                    next_item = self._table.inspectValue((j + 1,))
                    self._table.setValue((j,), next_item)
                self._size -= 1
                return
