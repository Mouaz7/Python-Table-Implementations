from DirectedList import DirectedList

class Table:
    """
    Table implemented using a directed (linked) list.
    Uses move-to-front strategy to improve lookup performance for frequently used keys.
    """

    def __init__(self):
        """
        Purpose: Create an empty table using a directed list.
        """
        self._table = DirectedList()

    def insert(self, key, obj):
        """
        Purpose: Add or update the value associated with the given key.
        Parameters:
            key - the key to associate the object with (comparable)
            obj - the value to store (any type)
        Complexity: O(n)
        """
        if self.isempty():
            self._table.insert(self._table.first(), (key, obj))
        else:
            found = False
            pos = self._table.first()
            while not found and not self._table.isEnd(pos):
                (k, _) = self._table.inspect(pos)
                if k == key:
                    found = True
                    self._table.remove(pos)
                    self._table.insert(self._table.first(), (key, obj))
                else:
                    pos = self._table.next(pos)
            if not found:
                self._table.insert(self._table.first(), (key, obj))

    def isempty(self):
        """
        Purpose: Check if the table is empty.
        Returns: True if empty, False otherwise.
        Complexity: O(1)
        """
        return self._table.isempty()

    def lookup(self, key):
        """
        Purpose: Return the value for the given key and move it to the front.
        Parameters:
            key - the key to look up (comparable)
        Returns: (True, value) if key exists, otherwise (False, None)
        Complexity: O(n)
        """
        pos = self._table.first()
        while not self._table.isEnd(pos):
            (k, v) = self._table.inspect(pos)
            if k == key:
                self._table.remove(pos)
                self._table.insert(self._table.first(), (k, v))
                return (True, v)
            pos = self._table.next(pos)
        return (False, None)

    def remove(self, key):
        """
        Purpose: Remove the entry with the given key if it exists.
        Parameters:
            key - the key to remove (comparable)
        Complexity: O(n)
        """
        if not self.isempty():
            found = False
            pos = self._table.first()
            while not found and not self._table.isEnd(pos):
                (k, _) = self._table.inspect(pos)
                if k == key:
                    self._table.remove(pos)
                    found = True
                else:
                    pos = self._table.next(pos)
