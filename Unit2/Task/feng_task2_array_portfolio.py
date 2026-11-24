# Task 2: Array Basics
values = [12, 8, 15, 5]

# Change one value.
values[0]=10
# Access and print one value.
print(values[2])

total = 0

# Use a loop to add each value to total.
for value in values:
    total += value#bug: wrote += value[values]
# Calculate and print the average.
average=total/len(values)
print(f"The average is {average}.")#9.5
# Find and print the maximum and minimum.
print(f"The maximum is {max(values)}")#expected, 15, values[2]
print(f"The minimum is {min(values)}")#expected, 5, values[3]
# State the valid indexes in a comment.
