class IndexOutOFBoundaryError(Exception):
    pass

class IndexesDoNotMatchError(Exception):
    pass

"""
The Array data type as defined in the book
'Datatyper och algoritmer', 2nd revised edition.

Variables and functions starting with a single underscore "_" are private
to the class and should not be used outside of it.
"""
class Array(object):

    def __init__(self, lo=(0,), hi=(0,)):
        """
            Purpose: Creates an empty array with elements in lo and hi as
                     the lower and upper bounds for the indices.
            Parameters: lo - a tuple with the lower bounds for the indices
                        hi - a tuple with the upper bounds for the indices
            Return value: -
            Comments: In the book, this function is called Create.
                      If you want to create a vector (only one value for hi and lo),
                      remember to write (lo_val,) and (hi_val,) so they are tuples.
        """
        self._numDimensions = len(lo)
        if self._numDimensions != len(hi):
            raise IndexesDoNotMatchError
        self._low = lo
        self._high = hi
        self._numOfData = 1
        for i in range(self._numDimensions):
            self._numOfData *= (hi[i] - lo[i] + 1)
        # Create the internal vector
        self._array = [None] * self._numOfData
        # Build the base
        self._base = [0 for _ in range(self._numDimensions)]
        self._base[0] = 1
        for i in range(1, self._numDimensions):
            self._base[i] = self._base[i - 1] * (self._high[i - 1] - self._low[i - 1] + 1)

    def setValue(self, index, value):
        """
            Purpose: Sets the value at position index to the given value.
            Parameters: index - tuple specifying the position in the array
                        value - value to insert into the array
            Return value: -
            Comments: Behavior is undefined if the index is outside the allowed range.
        """
        ii = self._getInternalIndex(index)
        self._array[ii] = value

    def _getInternalIndex(self, index):
        """
            Purpose: Converts the given index tuple into an internal index.
            Parameters: index - tuple specifying the position in the array
            Return value: index in the internal array
            Comments: This is an internal function and should not be used outside the class.
        """
        internalIndex = 0
        for i in range(self._numDimensions):
            if (index[i] < self._low[i]) or (index[i] > self._high[i]):
                raise IndexOutOFBoundaryError
            internalIndex += (index[i] - self._low[i]) * self._base[i]
        return internalIndex

    def low(self):
        """
            Purpose: Returns the lower index bounds of the array.
            Parameters: -
            Return value: A tuple containing the minimum bounds of the array.
            Comments: -
        """
        return self._low

    def high(self):
        """
            Purpose: Returns the upper index bounds of the array.
            Parameters: -
            Return value: A tuple containing the maximum bounds of the array.
            Comments: -
        """
        return self._high

    def hasValue(self, index):
        """
            Purpose: Returns True if the value at position index in the array
                     has been set (with setValue).
            Parameters: index - tuple specifying the position in the array
            Return value: True if a value is set, False otherwise.
            Comments: Behavior is undefined if the index is outside the allowed range.
        """
        return self._array[self._getInternalIndex(index)] is not None

    def inspectValue(self, index):
        """
            Purpose: Returns the value at position index in the array.
            Parameters: index - tuple specifying the position in the array
            Return value: value at the given position.
            Comments: Behavior is undefined if the index is outside the allowed range.
        """
        return self._array[self._getInternalIndex(index)]
