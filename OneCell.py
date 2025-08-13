class OneCell:
    def __init__(self):
        """
            Purpose: Creates a new cell without a defined value or link.
            Parameters: -
            Return value: -
            Comments: -
        """
        self._data = None
        self._link = None

    def setValue(self, data):
        """
            Purpose: Sets the cell's value to data.
            Parameters: data - the value to store in the cell
            Return value: -
            Comments: -
        """
        self._data = data

    def setLink(self, link):
        """
            Purpose: Sets the cell's link to the given link.
            Parameters: link - the link to another cell
            Return value: -
            Comments: -
        """
        self._link = link

    def inspectValue(self):
        """
            Purpose: Returns the cell's value.
            Parameters: -
            Return value: The value stored in the cell.
            Comments: -
        """
        return self._data

    def inspectLink(self):
        """
            Purpose: Returns the cell's link.
            Parameters: -
            Return value: The link to another cell.
            Comments: -
        """
        return self._link
