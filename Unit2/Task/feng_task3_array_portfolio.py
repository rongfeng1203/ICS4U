# Task 3: Arrays of Records

students = [
    {'class': 'Art', 'score': 87, 'grade': 'Senior'},
    {'class': 'Calc', 'score': 76, 'grade': 'Senior'},
    {'class': 'Chem', 'score': 67, 'grade': 'Junior'},
    {'class': 'Comp Sci', 'score': 78, 'grade': 'Junior'}
]

# Print every record.
for student in students:
    print(student)

# Find the record with the highest number value.
max = students[0]
for student in students:
    if student['score'] > max['score']:
        max = student
print(max)

# Update one field in one record.
students[0]['score'] = 90
print(students[0])