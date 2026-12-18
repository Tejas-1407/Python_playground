student = {
    "name": "Tejas",
    "age": 21,
    "college": "IIT Jodhpur"
}

student ["branch"] = "AI and Data Science" #add
print(student) 

student ["age"] = 22 #update
print(student)

student.update({"cgpa" : 8.5 }) #add/update 
print(student)



student = {
    "name": "Tejas",
    "age": 22,
    "college": "IIT Jodhpur",
    "cgpa": 8.5
}

print(student["name"])
print(student.get("age"))
print(student.get("branch")) #default None If missing key
print(student.get("branch" , "Not available")) # placeholder
# print(student["branch"]) # KeyError if Missing key
# Tejas
# 22
# None
# Not available




student = {
    "name": "Tejas",
    "age": 22,
    "college": "IIT Jodhpur",
    "cgpa": 8.5,
    "branch": "AI and Data Science"
}

print(student)
result = student.pop("age") #removes using the key
print(result) # popped value, not key-value pair 
print(student)

result = student.popitem() # removes the last element and returns the tuple key value pair
print(result)
print(student)

del student["college"]
print(student)

student.clear()
print(student)
# One important detail: Python dictionaries preserve insertion order, so popitem() removes the last inserted pair.
# {'name': 'Tejas', 'age': 22, 'college': 'IIT Jodhpur', 'cgpa': 8.5, 'branch': 'AI and Data Science'}
# 22
# {'name': 'Tejas', 'college': 'IIT Jodhpur', 'cgpa': 8.5, 'branch': 'AI and Data Science'}
# ('branch', 'AI and Data Science')
# {'name': 'Tejas', 'college': 'IIT Jodhpur', 'cgpa': 8.5}
# {'name': 'Tejas', 'cgpa': 8.5}
# {}



student = {
    "name": "Tejas",
    "age": 22,
    "college": "IIT Jodhpur",
    "cgpa": 8.5
}


print(student.keys()) # returns dictionary view objects dict_key
print(student.values()) # retuns d ictionary view objects dict_values
print(student.items()) #returns dictionary view objects dict_item, of key value pair tuples
print("name" in student)
print("branch" in student)
l1 = list(student.keys()) #list
print(type(l1), l1)
l2 = student.values() # dictionary view object
print(type(l2), l2)
l3 = student.items() # dictinary view object
print(type(l3),l3)


student = {"name": "Tejas", "age": 22}



#iterating over dictionary
for x in student: # one variable -> key, iterates over keys by default
    print(x)
#iterating over dictionary items()
for x, y in student.items(): # two variables -> key value pairs, iterates over key-value pairs
    print(x, ":", y) 


# dict_keys(['name', 'age', 'college', 'cgpa'])
# dict_values(['Tejas', 22, 'IIT Jodhpur', 8.5])
# dict_items([('name', 'Tejas'), ('age', 22), ('college', 'IIT Jodhpur'), ('cgpa', 8.5)])
# True
# False
# <class 'list'> ['name', 'age', 'college', 'cgpa']
# <class 'dict_values'> dict_values(['Tejas', 22, 'IIT Jodhpur', 8.5])
# <class 'dict_items'> dict_items([('name', 'Tejas'), ('age', 22), ('college', 'IIT Jodhpur'), ('cgpa', 8.5)])
# name
# age
# name : Tejas
# age : 22




numbers = [1, 2, 3, 4, 5, 6]

result = { (key , key**2) for key in numbers }
print(result, type(result)) #umm.. this is set of tuples

result = [(key , key**2, key**3) for key in numbers]
print(result, type(result)) # this is list of tuples

# list cannot be dictionary keys

result = {key:key **2 for key in numbers}
print(result, type(result)) # this is dictionary


#Zip

names = ["Tejas", "Rahul", "Aman", "Priya"]
marks = [85, 92, 78, 95]

result = zip(names, marks) #class type zip
print(type(result),list(result))

#zip + Dictionary comprehensions
student_marks = {name: mark for name,mark in zip(names, marks)}
print(student_marks) 
# - zip(names, marks) produces pairs.
# - name, mark unpacks each pair.
# - name: mark creates a dictionary entry.

subjects = ["Python", "DBMS", "OS"]
credits = [4, 3, 3]

result = {subject: credit for subject, credit in zip(subjects,credits)}
print(result)
# {(2, 4), (4, 16), (1, 1), (6, 36), (3, 9), (5, 25)} <class 'set'>
# [(1, 1, 1), (2, 4, 8), (3, 9, 27), (4, 16, 64), (5, 25, 125), (6, 36, 216)] <class 'list'>
# {1: 1, 2: 4, 3: 9, 4: 16, 5: 25, 6: 36} <class 'dict'>
# <class 'zip'> [('Tejas', 85), ('Rahul', 92), ('Aman', 78), ('Priya', 95)]
# {'Tejas': 85, 'Rahul': 92, 'Aman': 78, 'Priya': 95}
# {'Python': 4, 'DBMS': 3, 'OS': 3}

#next mission : Nested dictionaries
students = ["Aman", "Rahul", "Priya"]
marks = [85, 90, 95]
result = {student:{"marks":mark} for student , mark in zip(students, marks)}
print(result)
# {'Aman': {'marks': 85}, 'Rahul': {'marks': 90}, 'Priya': {'marks': 95}}


# Next mission: Frequency counting
words = ["apple", "banana", "apple", "orange", "banana", "apple"]

result = {item : words.count(item) for item in words}
print(result)
 
frequency = {}
for word in words:
    if word in frequency :
        frequency[word] +=1
    else:
        frequency[word] = 1
print(frequency)

# {'apple': 3, 'banana': 2, 'orange': 1}
# {'apple': 3, 'banana': 2, 'orange': 1}

# method 2
frequency = {}

for word in words:
    frequency.setdefault(word, 0)
    frequency[word] += 1

print(frequency) 


# method 3 
frequency = {}
for word in words:
    frequency[word] = frequency.get(word,0) + 1

print(frequency)



# next mission : dictionary merging 

a = {"name": "Tejas", "age": 19}
b = {"age": 20, "branch": "CSE"}

a.update(b)

print(a)#the age becomes 20, update/overwrite


# dictionary unpacking
# ** is called dictionary unpacking.in this context, It takes all key-value pairs from an existing dictionary and places them into another dictionary.


a = {"name" : "tejas" , "age" : 19}
result = {**a} #unpacking , kind of copying

s1 = dict(a) #copy



a = {"x": 10, "y": 20}
b = {"y": 50, "z": 30}

result = {**a, **b} # creates a new dictionary

print(result) # y will be overwritten , python inserts entries form a, then the entries from b

# {'x': 10, 'y': 50, 'z': 30}

result = a | b # creates a new merged dictionary
print(result) #{'x': 10, 'y': 50, 'z': 30}



students = {
    "Tejas": {"Python": 90, "DBMS": 85},
    "Rahul": {"Python": 80, "DBMS": 95},
    "Priya": {"Python": 95, "DBMS": 92}
}


# for key , value in students.items():
#     print(key, value.get("Python"))
# # Tejas 90
# # Rahul 80
# # Priya 95

for key , value in students.items():
    print(key, value.get("Python")+value.get("DBMS"))
# Tejas 175
# Rahul 175
# Priya 187


for key, value in students.items():
    print(key , sum((value.values()))/len(value))# no need to convert into list , sum can direclty consume dictionary values
# Tejas 87.5
# Rahul 87.5
# Priya 93.5
print(type(students["Tejas"].values()))

print(students.values())


#Assessment 

inventory = {
    "apple": 10,
    "banana": 5,
    "orange": 8
}

inventory["grapes"] = 12 
print(inventory)
inventory.update({"banana":15})
print(inventory)
inventory.pop("orange")
print(inventory)


numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

result = {key : key **2 for key in numbers if key % 2 == 0}
print(result)


words = ["python", "java", "python", "cpp", "java", "python"]
frequency = {}
for word in words:
    frequency[word] = frequency.get(word,0) + 1
print(frequency)

frequency = {}
for word in words:
    frequency.setdefault(word,0) 
    frequency[word]+=1
print(frequency)

frequency = {}
for word in words:
    if word in frequency:
        frequency[word] += 1
    else :
        frequency[word] = 1

print(frequency)




students = {
    "Aman": {"Python": 85, "DBMS": 90, "OS": 80},
    "Rahul": {"Python": 92, "DBMS": 78, "OS": 88},
    "Priya": {"Python": 95, "DBMS": 91, "OS": 93}
}

for key, value in students.items():
    print(key,":" , sum(value.values()))

# wrong :-
# result= {}
# for key, value in students.items():
#     result[key] = sum(value.values())
# print(max(result.items())) this checks the key in lexamatical order/alpha


result = {}
for key , value in students.items():
    result[key] = sum(value.values())
print(result)
# {'Aman': 255, 'Rahul': 258, 'Priya': 279}
highest = max(result.values())# 279
for key in result:
    if result[key] == highest:
        print(key, result[key])
# done and dusted


for key, value in result.items():
    if highest == value:
        print(key, value)


topper = max(result, key=result.get) # key is an attribute of max not dictionary,Find the maximum item in prices, but judge each item using its corresponding value.
#compare by values , by get
print(topper, result[topper])





words = ["apple", "watermelon", "kiwi"]

print(max(words, key=len))# compare by length




names = ["Aman", "Rahul", "Priya"]
subjects = ["Python", "DBMS", "OS"]

marks = [
    [85, 90, 80],
    [92, 78, 88],
    [95, 91, 93]
]
 

result = {}
for name,student_marks in zip(names,marks):
    subject_marks = {}
    for subject,mark in zip(subjects,student_marks):
        subject_marks[subject] = mark
    
    result [name] = subject_marks

print(result)

