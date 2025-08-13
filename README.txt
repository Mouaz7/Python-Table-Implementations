def __init__(self):
    """
        Purpose: Creates an empty table using a directed list.
        Return value: -
        Comments: In the book, this function is called Empty.
    """

def insert(self, key, obj):
    """
        Purpose: Extends or redefines the table so that the key is associated
                 with the value obj.
        Return value: -
        Comments: The key must be of a type that can be compared for equality.
                  If it is a custom class, the __eq__ function must be overloaded.
    """

def isempty(self):
    """
        Purpose: Checks if the table is empty.
        Return value: Returns True if the table is empty, otherwise False.
        Comments:
    """

def lookup(self, key):
    """
        Purpose: Checks if the table contains the given key and returns
                 the value associated with the key if found.
        Return value: Returns a tuple (True, obj) where obj is the value
                 associated with the key if the key exists, otherwise (False, None).
        Comments: If the table is empty, returns (False, None).
    """

def remove(self, key):
    """
        Purpose: Removes the key and its associated value.
        Return value: -
        Comments: If the key does not exist, nothing happens to the table.
    """
