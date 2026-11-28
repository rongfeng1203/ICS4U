# Task 7: Binary Search
sorted_data = [2, 5, 8, 11, 14, 17, 20, 23, 26, 29, 32, 35, 38, 41, 44, 47]
def binary_search(sorted_data, target):
    # Precondition: sorted_data is in ascending order.
    # Postcondition: returns an index of target, or -1 if absent.
    low=0
    high=len(sorted_data)-1
    
    while low<=high:#once logic error, used forloop
        mid = (low + high) // 2
        if sorted_data[mid] == target:
            return mid
        elif target > sorted_data[mid]:
            low=mid+1#upper half
        else:
            high=mid-1#lower half
    return -1#important
    # Add the binary search steps from class.
result = binary_search(sorted_data, 35)

if result != -1:
    print(f"Target found at index {result}")
else:
    print("Target not found")