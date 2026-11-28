# Task 2: Array Basics
values = [12, 8, 15, 5]

# Change one value.
values[0]=10
# Access and print one value.
print(values[2])

total = 0
maximum = values[0]
minimum = values[0]

# Use a loop to find the total, maximum, and minimum.
for value in values:
    total += value
    if value > maximum:
        maximum = value
    if value < minimum:
        minimum = value
# Calculate and print the average.
average=total/len(values)
print(f"The total is {total}.")
print(f"The average is {average}.")#9.5
# Find and print the maximum and minimum.
print(f"The maximum is {maximum}")#expected, 15, values[2]
print(f"The minimum is {minimum}")#expected, 5, values[3]
# Valid indexes: 0, 1, 2, 3.
