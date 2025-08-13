# Python Table Implementations

This project contains multiple implementations of the Abstract Data Type **Table** in Python, using different underlying data structures.

## Implementations

- **TableAsList** – Table implemented with a directed (linked) list.
- **TableAsMTF** – Move-to-Front variant of the linked list table to improve lookup performance for frequently accessed keys.
- **TableAsArray** – Table implemented using a static array.

All implementations follow the same interface:
- `insert(key, value)` – Add or replace a key-value pair.
- `lookup(key)` – Return `(True, value)` if key exists, otherwise `(False, None)`.
- `remove(key)` – Remove a key and its value if it exists.
- `isempty()` – Return `True` if table is empty, otherwise `False`.

## Requirements
- Python 3.x
- The supporting ADTs: `Array`, `DirectedList`, and `OneCell` must be available.

## Usage
Example:
```python
from TableAsArray import Table

table = Table()
table.insert("name", "Alice")
print(table.lookup("name"))  # Output: (True, 'Alice')
```

## License
This project is provided for educational purposes and is free to use and modify.
