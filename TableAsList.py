from DirectedList import DirectedList

class Table:
    """
    A table implemented using a directed list.
    """

    def __init__(self):
        """
        Purpose: Creates an empty table using a directed list.
        """
        self._table = DirectedList()
      
    def insert(self, key, obj):
        """
        Purpose: Adds or updates the table so that the given key is associated
                 with the given value.
        Parameters:
            key - the key (must be comparable)
            obj - the value to store
        Complexity: O(n)
        """
        if self.isempty():
            self._table.insert(self._table.first(), (key, obj))
        else:
            found = False
            pos = self._table.first()
            while (not found) and (not self._table.isEnd(pos)):
                (newKey, newObj) = self._table.inspect(pos)
                if newKey == key:
                    found = True
                    pos = self._table.remove(pos)
                    pos = self._table.insert(self._table.first(), (key, obj))
                pos = self._table.next(pos)
            if not found:
                self._table.insert(self._table.first(), (key, obj))
        
    def isempty(self):
        """
        Purpose: Checks if the table is empty.
        Returns: True if the table has no entries, otherwise False.
        Complexity: O(1)
        """
        return self._table.isempty()

    def lookup(self, key):
        """
        Purpose: Finds if the table contains the given key and returns
                 the associated value.
        Parameters:
            key - the key to search for
        Returns: (True, value) if found, otherwise (False, None)
        Complexity: O(n)
        """
        pos = self._table.first()
        while not self._table.isEnd(pos):
            (newKey, newObj) = self._table.inspect(pos)
            if newKey == key:
                return (True, newObj)
            pos = self._table.next(pos)
        return (False, None)
        
    def remove(self, key):
        """
        Purpose: Removes the given key and its associated value.
        Parameters:
            key - the key to remove
        Complexity: O(n)
        """
        if not self.isempty():
            found = False
            pos = self._table.first()
            while (not found) and (not self._table.isEnd(pos)):
                (newKey, newObj) = self._table.inspect(pos)
                if newKey == key:
                    found = True
                    pos = self._table.remove(pos)
                else:
                    pos = self._table.next(pos)
