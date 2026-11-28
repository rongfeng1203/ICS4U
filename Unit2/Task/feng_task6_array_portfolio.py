# Task 6: Preconditions, Postconditions, and Linear Search
def find_index(data, target):
    # Precondition: data is a list; target is a value to search for
    # Postcondition: returns the first matching index, or -1 if not found
    for item in range(len(data)):
        if data[item] == target:
            return item
    # Check values one at a time.
    return -1


def count_matches(data, target):
    # Precondition: list has valid values and target
    # Postcondition: returns counts of matching values
    total=0
    for item in data:
        if item == target:
            total+=1#fixed, used to +1 instead of +=
    # Count every matching value.
    return total 