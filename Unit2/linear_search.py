data = [3, 8, 12, 15, 20]

def linear_search(data, target):
    for index in range(len(data)):
        if data[index] == target:
            return index
    return -1

print(linear_search([3, 8, 12, 15, 20], 15))
print(linear_search([3, 8, 12, 15, 20], 99))


