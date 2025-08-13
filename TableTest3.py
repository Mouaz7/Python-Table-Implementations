# -*- coding: utf-8 -*-

"""
Test the performance of different table implementations. 
Gives the average time per element (operation).

Usage: python TableTest3.py <noOfElements> [-t tableType] [-o filename.csv]

Arguments:
    <noOfElements> - the number of elements to test with.
    [-t tableType] - optional, name of the table type to create and test: 
                     {TableAsArray, TableAsList, TableAsMTF}. 
                     If not given, all three will be tested.
    [-o filename.csv] - optional, name of the CSV file to save test results.

Examples:
    python TableTest3.py 500
    python TableTest3.py 500 -t TableAsArray
    python TableTest3.py 500 -o myResults.csv
    python TableTest3.py 500 -t TableAsArray -o myResults.csv
"""

import random
import time
import sys
import math
import csv
import os
import argparse
from TableAsArray import Table as ATable
from TableAsMTF import Table as MTFTable
from TableAsList import Table as LTable

def getTable(name):
    """Return an instance of the specified table type."""
    if name == "TableAsArray":
        return ATable()
    elif name == "TableAsList":
        return LTable()
    else:
        return MTFTable()

def testIsempty(tableType):
    """Check if isempty returns True for a newly created table."""
    table = getTable(tableType)
    if not table.isempty():
        sys.exit("A newly created table is not empty.")
    print("Isempty returns true for a new table - OK")

def testInsertSingleElement(tableType):
    """Check that a table with one inserted element is not empty."""
    table = getTable(tableType)
    table.insert("key1", "value1")
    if table.isempty():
        sys.exit("A table with one inserted element is seen as empty.")
    print("Isempty returns false after inserting one element - OK")

def testLookupExistingKey(table, key, value):
    """Check that lookup returns the correct value for an existing key."""
    (ok, returnValue) = table.lookup(key)
    if not ok:
        sys.exit("Lookup for existing key failed.")
    if returnValue != value:
        sys.exit(f"Expected value {value}, got {returnValue}.")

def testLookupSingleElement(tableType):
    """Insert one element and test lookup for both existing and non-existing keys."""
    table = getTable(tableType)
    table.insert("key1", "value1")
    (ok, _) = table.lookup("key2")
    if ok:
        sys.exit("Lookup for non-existing key returned True.")
    print("Lookup for non-existing key - OK")
    testLookupExistingKey(table, "key1", "value1")
    print("Lookup for existing key - OK")

def testInsertLookupDifferentKeys(tableType):
    """Insert multiple elements with unique keys and test lookups."""
    table = getTable(tableType)
    table.insert("key1", "value1")
    table.insert("key2", "value2")
    table.insert("key3", "value3")
    testLookupExistingKey(table, "key1", "value1")
    testLookupExistingKey(table, "key2", "value2")
    testLookupExistingKey(table, "key3", "value3")
    print("Lookup for multiple keys - OK")

def testInsertLookupSameKeys(tableType):
    """Insert multiple values with the same key and ensure the last one is returned."""
    table = getTable(tableType)
    table.insert("key1", "value1")
    table.insert("key1", "value2")
    table.insert("key1", "value3")
    testLookupExistingKey(table, "key1", "value3")
    print("Lookup returns last inserted value for duplicate keys - OK")

def testRemoveSingleElement(tableType):
    """Insert one element, remove it, and ensure table is empty."""
    table = getTable(tableType)
    table.insert("key1", "value1")
    table.remove("key1")
    if not table.isempty():
        sys.exit("Table not empty after removing last element.")
    print("Remove single element - OK")

def testRemoveElementsDifferentKeys(tableType):
    """Insert multiple unique keys, remove them one by one, ensure table is empty."""
    table = getTable(tableType)
    table.insert("key1", "value1")
    table.insert("key2", "value2")
    table.insert("key3", "value3")
    table.remove("key1")
    if table.isempty():
        sys.exit("Table says empty after removing one of three elements.")
    table.remove("key2")
    if table.isempty():
        sys.exit("Table says empty after removing two of three elements.")
    table.remove("key3")
    if not table.isempty():
        sys.exit("Table not empty after removing last element.")
    print("Remove multiple elements - OK")

def testRemoveElementsSameKeys(tableType):
    """Insert multiple values with the same key, remove it, and ensure table is empty."""
    table = getTable(tableType)
    table.insert("key1", "value1")
    table.insert("key1", "value2")
    table.insert("key1", "value3")
    table.remove("key1")
    if not table.isempty():
        sys.exit("Table not empty after removing last duplicate key.")
    print("Remove duplicate keys - OK")

def correctnessTest(tableType):
    """Run a full correctness test suite."""
    testIsempty(tableType)
    testInsertSingleElement(tableType)
    testLookupSingleElement(tableType)
    testInsertLookupDifferentKeys(tableType)
    testInsertLookupSameKeys(tableType)
    testRemoveSingleElement(tableType)
    testRemoveElementsDifferentKeys(tableType)
    testRemoveElementsSameKeys(tableType)

def speedTest(noOfElements, tableType, csvFile):
    """Run performance tests and optionally save to CSV."""
    table = getTable(tableType)
    test_results = []
    NROFACCESSES = noOfElements * 2
    RANDOMRANGE = noOfElements * 3
    keys = random.sample(range(RANDOMRANGE), noOfElements)
    values = random.sample(range(RANDOMRANGE), noOfElements)

    # Insert
    start = time.process_time()
    for i in range(noOfElements):
        table.insert(keys[i], values[i])
    adjusted_time = (time.process_time() - start) / noOfElements * 1000
    print(f"Insert: {adjusted_time:3.2f} ms")
    test_results.append([tableType, noOfElements, "Insert", f"{adjusted_time:3.2f}"])

    # Random lookup
    start = time.process_time()
    for _ in range(NROFACCESSES):
        pos = random.randint(0, noOfElements - 1)
        table.lookup(keys[pos])
    adjusted_time = (time.process_time() - start) / NROFACCESSES * 1000
    print(f"Random Lookup: {adjusted_time:3.2f} ms")
    test_results.append([tableType, noOfElements, "Random Lookup", f"{adjusted_time:3.2f}"])

    # Skewed lookup
    startindex = noOfElements // 3
    stopindex = (noOfElements * 2) // 3
    start = time.process_time()
    for _ in range(NROFACCESSES):
        pos = random.randint(startindex, stopindex)
        table.lookup(keys[pos])
    adjusted_time = (time.process_time() - start) / NROFACCESSES * 1000
    print(f"Skewed Lookup: {adjusted_time:3.2f} ms")
    test_results.append([tableType, noOfElements, "Skewed Lookup", f"{adjusted_time:3.2f}"])

    # Non-existent lookup
    startindex = RANDOMRANGE + 1
    start = time.process_time()
    for i in range(NROFACCESSES):
        table.lookup(startindex + i)
    adjusted_time = (time.process_time() - start) / NROFACCESSES * 1000
    print(f"Non-existent Lookup: {adjusted_time:3.2f} ms")
    test_results.append([tableType, noOfElements, "Non-existent Lookup", f"{adjusted_time:3.2f}"])

    # Remove
    random.shuffle(keys)
    start = time.process_time()
    for i in range(noOfElements):
        table.remove(keys[i])
    adjusted_time = (time.process_time() - start) / noOfElements * 1000
    print(f"Remove: {adjusted_time:3.2f} ms")
    test_results.append([tableType, noOfElements, "Remove", f"{adjusted_time:3.2f}"])

    # Save CSV
    if csvFile:
        write_header = not os.path.exists(csvFile)
        with open(csvFile, "a", newline="") as f:
            writer = csv.writer(f)
            if write_header:
                writer.writerow(["TableType", "# of elements", "Test", "Time (ms)"])
            writer.writerows(test_results)
            writer.writerow([])

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("noOfElements", type=int, help="Number of elements")
    parser.add_argument("-t", help="Table type to test: {TableAsArray, TableAsList, TableAsMTF}")
    parser.add_argument("-o", help="CSV file to save results")
    args = parser.parse_args()

    tables = [args.t] if args.t else ["TableAsArray", "TableAsList", "TableAsMTF"]

    if not args.o:
        for table in tables:
            print(f"Running correctness test: {table}")
            correctnessTest(table)
            input(f"\nCorrectness test of {table} complete. Press Enter to continue...\n")
    else:
        print("Saving results to CSV. Skipping correctness tests.")

    for table in tables:
        print(f"Running speed test: {table}")
        speedTest(args.noOfElements, table, args.o)
        if not args.o:
            input(f"\nSpeed test of {table} complete. Press Enter to continue...\n")

    if args.o:
        print(f"\nResults appended to {args.o}.")

if __name__ == "__main__":
    main()
