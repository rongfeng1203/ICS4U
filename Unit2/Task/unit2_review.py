#Convert total seconds into minutes and leftover seconds.
seconds=[125,60]
for second in seconds:
    sec=0
    minute=0
    sec=second%60
    minute=second//60
    print(f'{minute} minutes, {sec} seconds')

#Find the sum of the digits in a three-digit number using // and %.
number=[482,305]
for num in number:
    one=num%10
    hundred=num//100
    ten = (num // 10) % 10
    sum=one+ten+hundred
    print(f'{sum} is the sum of digits of {num}')
#Ask for a whole-number input. Check with isdigit() before converting. Print a clear message if it is not digits.
value=input('Please enter a whole number input: ')
if not value.isdigit():
    print('This is not a whole number')
else:
    print(f'Number: {value}')

#Use the records below. Print the total marks and the name of the student with the highest mark.
students = [
    {'name': 'Maya', 'mark': 87},
    {'name': 'Leo', 'mark': 92},
    {'name': 'Ana', 'mark': 78}
]
total=0
for student in range(len(students)):
    total+=students[student]['mark']
    if students[student]['mark']>students[0]['mark']:
        print (students[student]['name'])
print (total)


#Print the total of each row.
grid = [
    [3, 1, 4],
    [2, 5, 2]
]

for i in range(len(grid)):
    sum=0
    for j in range(len(grid[0])):
        sum+=grid[i][j]
    print(f'Row{i}:{sum}')

#Write linear_search(data, target). Add precondition and postcondition comments. Return the first matching index or -1.
data=[4, 7, 9]
def linear_search(data,target):
    #precondition:list with values
    #postcondition:return index of target or -1
    for i in range(len(data)):
        if data[i]==target:
            return i
    return -1
#Write code that inserts 25 at position 1 into a fixed-capacity array, checking position and capacity first.

arr=[]
def insertion(arr,pos,cap,value):
    if cap>len(arr) and bool(arr[pos]):
        for i in range(pos,len(arr)-1,-1):
            arr[i]=arr[i+1]
        arr[pos]=value
    print(arr)


#Write binary_search(sorted_data, target) with precondition and postcondition comments.
def binary_search(sorted_data, target):
    #Precondition: a valid list named sorted_data that is sorted
    #Postcondition: returns index of the target match
    low=0
    high=len(sorted_data)-1
    while low<=high:
        mid=(low+high)//2
        if sorted_data[mid]==target:
            return mid
        elif sorted_data[mid]<target:
            low=mid+1
        else:
            low=mid-1
    return -1

#Write insertion sort or selection sort as a function. Test all inputs.
    #Add comparison and swap or shift counters to a sort. Record the counts for a sorted and reverse-order list of five values.


#Write bubble sort
sorted_data=[]
def bubble_sort(sorted_data):
    for i in range (len(sorted_data)):
        for j in range ((len(sorted_data)-1-i)):#this line confused
            if sorted_data[j]>sorted_data[j+1]:
                sorted_data[j], sorted_data[j+1] = sorted_data[j+1], sorted_data[j]
    print(sorted_data)
