class MethodNotDefinedForThisPositionError(Exception):
    pass

from OneCell import OneCell

class DirectedList:

    def __init__(self):
        """
            Purpose: Creates an empty directed list with an empty OneCell as the "head" of the list.
            Return value: -
            Comments: In the book, this function is called Empty.
        """
        self._head = OneCell()

    def insert(self, position, obj):
        """
            Purpose: Inserts a new element with the value obj in the list before the given position.
            Parameters: position - A position in the list
                        obj - the value to insert into the list
            Return value: The position of the inserted element
            Comments: -
        """        
        tempCell = OneCell()
        tempCell.setValue(obj)
        tempCell.setLink(position.inspectLink())
        position.setLink(tempCell)
        return position

    def isempty(self):
        """
            Purpose: Returns True if the list is empty (contains no elements).
            Parameters: -
            Return value: True if the list is empty
            Comments: -
        """    
        return self._head.inspectLink() is None

    def inspect(self, position):
        """
            Purpose: Returns the value at the given position.
            Parameters: position - A position in the list
            Return value: The value at the given position
            Comments: Not defined for the last position in the list.
        """    
        if self.isEnd(position):
            raise MethodNotDefinedForThisPositionError("Error in inspect") 
        return position.inspectLink().inspectValue()

    def isEnd(self, position):
        """
            Purpose: Returns True if the given position is the last in the list.
            Parameters: position - A position in the list
            Return value: True if the given position is the last in the list
            Comments: -
        """    
        return position.inspectLink() is None

    def first(self):
        """
            Purpose: Returns the first position in the list.
            Parameters: -
            Return value: The first position in the list
            Comments: -
        """    
        return self._head

    def next(self, position):
        """
            Purpose: Returns the position after the given position.
            Parameters: position - A position in the list
            Return value: The position after the given position
            Comments: Not defined for the last position in the list (which has no element).
        """    
        if self.isEnd(position):
            raise MethodNotDefinedForThisPositionError("Error in next")       
        return position.inspectLink()

    def remove(self, position):
        """
            Purpose: Removes the element at the given position.
            Parameters: position - A position in the list
            Return value: The position of the element directly after the removed one
            Comments: Not defined for the last position in the list (which has no element).
        """    
        if self.isEnd(position):
            raise MethodNotDefinedForThisPositionError("Error in remove")        
        position.setLink(position.inspectLink().inspectLink())
        return position
