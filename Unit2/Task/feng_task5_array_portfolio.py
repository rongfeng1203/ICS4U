# Task 5: Two-Dimensional Arrays

grid = [
    [3, 5, 2],
    [4, 1, 6],
    [7, 2, 8]
]

# Print the grid row by row.
for row in grid:
    print (row)

# Access and print one element.
print (grid[0][0])
# Calculate the total for each row and each column.
for row in grid:
    total = 0
    for number in row:
        total+=number
    print(total) #stuck on this because forgot that I can output total inside loop

for col in range(len(grid[0])):#THIS ONE NEEDS REVIEW
    total = 0
    for row in grid:
        total += row[col]
    print(total)
# Update one selected row or column.
def update(row, col):
    (grid[row][col])=int(input("Enter updated number: "))
update(1, 2)
print(grid)
#or
grid[1] = [10, 20, 30]

for row in grid:
    row[1]=10

# Update only cells that meet a rule.
for row in grid:
    for col in range(len(row)):#fixed, used to write for col in row, which loops row instead of col
        if row[col]>=10:
            row[col]+=1
print(grid)