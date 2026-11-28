# Task 8: Sorting and Efficiency
#REWVIEWVEIWEWIEVIWEVIW
def sort_values(values):
    # Precondition: values contains comparable numbers.
    # Postcondition: values is in ascending order.
    comparisons = 0
    swaps = 0
    for i in range(len(values)-1):#-1 cause last is guarteed to be sorted, checks each value
        for j in range(len(values)-1-i):#filter past sorted values, and only check neighbor
            comparisons += 1
            if values[j]>values[j+1]:#moves right
                values[j], values[j + 1] = values[j + 1], values[j]
                swaps += 1
    # Add your chosen sorting algorithm.
    # Increase the counters where appropriate.

    return values, comparisons, swaps
numbers = [1, 2, 3, 4, 5, 6]
print(sort_values(numbers))