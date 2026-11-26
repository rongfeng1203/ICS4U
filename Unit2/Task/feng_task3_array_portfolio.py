# Task 3: Arrays of Records

students = [
    {'Rina': 'Art', 'score': 87, 'Grade': 'Senior'},
    {'Teske': 'Calc', 'score': 76, 'Grade': 'Senior'},
    {'Alexa': 'Chem', 'score': 67, 'Grade': 'Junior'},
    {'Yuwa': 'Comp Sci', 'score': 78, 'Grade': 'Junior'}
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