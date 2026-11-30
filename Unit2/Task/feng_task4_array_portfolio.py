# Task 4: Insert and Delete
arr=[10, 20, 30, 0, 0]

def insert_at(arr, size, pos, value):
    # Precondition: pos is from 0 to size, and there is spare capacity.
    # Postcondition: inserts value at pos, shifts later items, one spot right, and returns size + 1.
    # Shift right from the end.
    for i in range(size, pos, -1):#from the end
        arr[i] = arr[i - 1]#current index copy left(next), shift right
    # Place value and return the updated size.
    arr[pos] = value
    return size +1

insert_at(arr,3,5,25)

print(arr)

arr=[10, 20, 30, 0, 0]
def delete_at(arr, size, pos):
    # Precondition: pos is a valid used position.
    # Postcondition: removes the item at pos from the active array, shifts later items one spot left, and returns size - 1.
    # Shift left from pos.
    for i in range(pos, size-1):#from position, start
        arr[i] = arr[i+1]#this value equals next
    # Return the updated size.
    return size -1
delete_at(arr,3,1)
print(arr)