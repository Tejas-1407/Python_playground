student = ("Tejas", 19, "IIT Jodhpur")

print(student)
print(type(student))

a = (10, 20, 30)
b = ("Python", "Java")
c = (10,)       # Single-element tuple
d = ()          # Empty tuple
a = 2,          #tuple, the comma creates a single-element tuple, not the parenthesis
print(a, type(a))


x = (10)
y = (10,)

print(type(x))  # int
print(type(y))  # tuple

languages = "c++","java","html","c","python"
print(languages)
print(languages[:1]) # this are slices , so the python returns the tuples not elements individual
print(languages[-1:]) #=---
print(len(languages))
print(languages[::-1])
t1 = "python",
print(type(t1))



#tuples are immutable so we must modify them indirectly by tht use of list

languages = ("C++", "Java", "Python")
print(languages, type(languages))
result = list(languages)
result[0] = "C"
languages = tuple(result)
print(languages, type(languages))


# mission 2 tuple operations

numbers = (10, 20, 30, 20, 40, 20)
print(numbers.count(20)) 
print(numbers.index(30)) # first occurance or ValueError
print(20 in numbers) 
print(50 not in numbers)

l1 = list(numbers[::-1])
print(len(l1)-1-l1.index(20))
print(numbers.count(40))


#mission 4: Tuple unpacking
student = ("Tejas", 19, "CSE")

name, age, branch = student

print(name)
print(age)
print(branch)
# Tejas
# 19
# CSE
record = ("Rahul", 85, 90, 95)
name, s1, s2, s3 = record
print(name, s1,s2,s3)


#mission 5 : extended unpacking *

record = ("Rahul", 85, 90, 95, 88)

name, *marks = record

print(name)
print(marks) # list of remaining elements
print(type(marks))
# Rahul
# [85, 90, 95, 88]
# <class 'list'>

first, *middle, last = (10, 20, 30, 40, 50)
print(first)
print(middle) # * gets the remaining
print(last)
# 10
# [20, 30, 40]
# 50


# mission : tuple concatenation and repetition

a = (1, 2, 3)
b = (4, 5)

print(a + b)# tuple
print(a * 3)# tuple
# (1, 2, 3, 4, 5)
# (1, 2, 3, 1, 2, 3, 1, 2, 3)

a = (10, 20)
b = (30,)
result = a + b
print(result)
print(a * 0)
print(a * -1)
# (10, 20, 30)
# ()


#mission 7: Tuple comparison
# tuples can be compared lexicographically.Python compares the elements in sequence, rather than comparing their lengths or sums.
a = (10, 20, 30)
b = (10, 25, 5)

print(a < b)
print(a == b)
print(a > b)



data = (10, 20, 30, 20, 40)

print(data.count(20))
print(data.index(20))
print(data.index(20, 2))# start searching for the 20 from index 2 onwards, skips the indexes before 2 , its not a shifting of origin
# tuple.index(value, start, end) end is excluded



#mission 9: tuple unpacking with enumerate()
# enumerate(iterable, start=0) 

subjects = ("Python", "DBMS", "OS", "DSA")
for index, subject in enumerate(subjects,start = 1):
    print (index,subject)
# 1 Python
# 2 DBMS
# 3 OS
# 4 DSA


# mission 10 : zip() with tuples
# zip(*iterables, strict=False) accepts multiple iterables , stops at the shortest iterable by defaultm with strict =true , raises valueErroe if their lenghts differ


names = ("Aman", "Rahul", "Priya")
marks = (85, 90, 95)

for name, mark in zip(names, marks):
    print(name, mark)
# Aman 851
# Rahul 90
# Priya 95


subjects = ("Python", "DBMS", "OS")
credits = (4, 3, 3)
for subject, credit in zip(subjects,credits):
    print(subject,credit)




numbers = (40, 10, 30, 20)

result = sorted(numbers) #creates new list, for descending reverse = True

print(result, type(result))


# Mission 13: Tuple packing and unpacking — practical application,returning multiple values from a function.
def calculate(a, b):
    return a + b, a * b

result = calculate(5, 3)

print(result)#(8, 15)
print(type(result)) #tuple
a , b = result
print(a,b) # 8 15

#u can also unpack direclty
a , b = calculate(1,6)
print(a,b) #7 6




#tuples can be dictionary keys ,bcz of immutability , provided their elements are hashable
locations = {
    (12, 15): "Library",
    (20, 30): "Hostel",
    (5, 10): "Mess"
}

print(locations[(12, 15)]) 

# a tuple containing a list is also unhashable



#tuple assessment
numbers = (10, 20, 30, 20, 40, 20, 50)
print(len(numbers))
print(numbers.count(20))
l1 = list(numbers[::-1])
print(len(l1) -1 - l1.index(20) )
numbers = tuple(l1)
print(numbers, type(numbers))
print(numbers[2:6])



record = ("Tejas", 19, "CSE", 8.2, "IIT Jodhpur")
a,b,*c = record
print(a,b,c)

subjects = ("Python", "DBMS", "OS", "DSA")
credits = (4, 3, 3, 4)
result = {}
for subject, credit in zip(subjects,credits):
    print(subject,credit)
    result[subject] = credit
print(result)

for index, subject in enumerate(subjects,start = 1):
    print(index,subject)


students = (
    ("Aman", 85, 90, 80),
    ("Rahul", 92, 78, 88),
    ("Priya", 95, 91, 93)
)

result= {}
for data in students:
    name,*marks = data
    print(name, marks)
    result[name] = sum(marks)

print(result)
topper = max(result,key = result.get)
print(topper,result[topper])
# damnnnnnnnn i did it !


import math

print(math.sqrt(25))

coordinates = (
    (12, 15),
    (20, 30),
    (5, 10),
    (40, 25)
)

result = {}
for coordinate in coordinates:
    x,y = coordinate
    result[coordinate] = math.sqrt(x**2 + y **2)
print(result)

farthest = max(result, key = result.get)#coordinate
print(farthest,result[farthest])




# Reinforcement practice
# Q1. Nested dictionary construction

employees = ["Aman", "Rahul", "Priya", "Karan"]

departments = ["Engineering", "Finance", "HR"]

salaries = [
    [50000, 55000, 60000],
    [45000, 48000, 52000],
    [40000, 42000, 46000],
    [58000, 61000, 65000]
]

result = {}
for employee, amount in zip(employees, salaries): #amount is list
    departmentwise_amount = {}
    for department,amount in zip(departments,amount): #amount is individual
        departmentwise_amount [department] = amount
    result[employee] = departmentwise_amount

print(result)


#Q2. Nested tuple traversal

students = (
    ("Aman", (85, 90, 80)),
    ("Rahul", (92, 78, 88)),
    ("Priya", (95, 91, 93)),
    ("Karan", (88, 86, 90))
)

result = {}
for student in students:
    name, mark = student # mark is tuple here, *mark gave error unsupported operand type(s) for +: 'int' and 'tuple'
    print(name,mark)
    result[name] = {"total" : sum(mark), "average" : sum(mark)/len(mark)}
print(result)

topper = max(result, key=lambda name: result[name]["total"])

print(topper, result[topper]["total"])
#m2
highest = max(
    student["total"] for student in result.values()
)

for name, student in result.items():
    if student["total"] == highest:
        print(name, highest)