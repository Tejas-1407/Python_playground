# print("List revision started!")
# numbers = [10,20,30,40,50]
# print(numbers[:1]) # or [1:2] this prints list not individual interger pay attention to that , for that print(numbers[0]) print (numbers[-1])
# print(numbers[-1:]) # or ? 
# print(len(numbers))
# print(numbers[::-1])



# #list is mutable
# numbers = [10, 20, 30, 40, 50]
# numbers[2] = 300
# numbers[0] = 100
# numbers[4] = 500
# print(numbers)


# a= [10, 20 , 30]
# b = a
# b[0] = 999
# print(a)
# print(b)
# # [999, 20, 30]
# # [999, 20, 30]
# # both prints the same result because both shares the same list , both pointing at the same list thats crazy !! i didnt knew!! same referenced


# #solution : use copy()
# a = [10, 20, 30]
# b = a.copy()
# b[0] = 999
# print("a:", a)
# print("b:", b)
# # a: [10, 20, 30]
# # b: [999, 20, 30]


# a = [10, 20, 30]
# b = a[:] # this is similiar to copy
# print(b)
# b[0]= 999
# print("a :", a)
# print("b :", b)
# a : [10, 20, 30]
# b : [999, 20, 30]

# a = [10, 20, 30]
# b = list(a) # this is a copy too
# b[0] = 999
# print("a :", a)
# print("b :" ,b)
# a : [10, 20, 30]
# b : [999, 20, 30]

# One concept to remember:
# - b = a → same object.
# - b = a.copy() → new, shallow-copied list.
# - b = a[:] → new, shallow-copied list.
# - b = list(a) -> new, shallow-copied list.

# a = [10, 20 , 30]
# b = a.copy()
# print(id(a))
# print(id(b))
# print(a is b) 
# # 140532287857664
# # 140532290145600
# # False


# a = [10, 20, 30]
# b = a
# print(id(a))
# print(id(b))
# print(a is b)
# # 139862253808128
# # 139862253808128
# # True



# fruits = ["apple", "banana" ,"mango"]
# fruits.append("orange")
# print(fruits)
# fruits.insert(1,"grapes")
# print(fruits)
# data = ["kiwi","papaya"]
# fruits.extend(data)
# print(fruits)
# print(len(fruits))

# a = [1, 2, 3]
# result = a.append(4)
# #append returns None
# print(a)
# print(result) 



# numbers = [10, 20 , 30 , 40 , 50 , 30]
# numbers.remove(30)#using value,removes the first occurance
# print(numbers)
# numbers.pop() #default last element
# print(numbers)
# numbers.pop(1) #returns the popped element
# print(numbers)
# del numbers[:2] #delete the first two element using slice, m2 is indexing
# print(numbers)
# print(numbers.clear())
# print (numbers) #[]

# numbers = [45, 12, 89, 3, 56, 21]
# # print(numbers.sort()) #mistake
# numbers.sort()#[3, 12, 21, 45, 56, 89]
# print(numbers)
# numbers.sort(reverse=True)#[89, 56, 45, 21, 12, 3]
# print(numbers)
# numbers.reverse()#[3, 12, 21, 45, 56, 89]
# print(numbers)
# #problem : we loose the track on the origianl list 
# #solution: Use sorted(List)



# numbers = [45, 12, 89, 3, 56, 21]
# print(sorted(numbers))
# print(numbers)
# print(sorted(numbers,reverse=True))
# print(numbers)
# sorted_copy = sorted(numbers)
# print(sorted_copy)
# print(max(numbers))
# print(min(numbers))
# sum = 0
# for i in numbers:
#     sum = sum + i
# print (sum)
# Caution! Aviod naming your variable sum it is build in function

# print(sum(numbers))
# [3, 12, 21, 45, 56, 89]
# [45, 12, 89, 3, 56, 21]
# [89, 56, 45, 21, 12, 3]
# [45, 12, 89, 3, 56, 21]
# [3, 12, 21, 45, 56, 89]
# 89
# 3
# 226




# numbers = [10, 20, 30, 40, 20, 50, 20]
# # print(numbers.find(30)) list has no attribute find
# print (numbers.index(30))
# print(numbers.count(20))
# print(40 and 100 in numbers)
# print(40 in numbers)
# #last occurnace..?
# temp = numbers.copy()
# temp.reverse()
# print(f"last occurance of 20: {len(numbers)-1-temp.index(20)}")

# print(numbers[:3])
# print(numbers[-3:])


# numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# #list of even numbers , best method is list comprehession

# list1 = [item for item in numbers if item%2==0]
# print(list1)
# list2  = [item for item in numbers if item%2 != 0]
# print (list2)
# list3 = [item**2 for item in numbers ]
# print (list3)
# list4 = [item for item in numbers if item > 5]
# print(list4)
# list5 = [item**2 for item in numbers if item %2 ==0]
# print(list5)
# [2, 4, 6, 8, 10]
# [1, 3, 5, 7, 9]
# [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]
# [6, 7, 8, 9, 10]
# [4, 16, 36, 64, 100]




# students = [
#     "tejas",
#     "RAHUL",
#     "aman",
#     "PRIYA",
#     "rohan",
#     "  neha  "
# ]

# students = [item.strip().title() for item in students if item.strip()]
# print(students)
# list1 = [item for item in students if len(item) > 4]
# print(list1)
# list2 = [item for item in students if item.startswith("A") ] #no need for "a" all titled
# print(list2)
# uppercase = [item.upper() for item in students if item != "Rohan"] #why [if is not "Rohan"] not working ?
# print(uppercase)
# #['TEJAS', 'RAHUL', 'AMAN', 'PRIYA', 'NEHA']

# #conditional expression:
# list3 = [item if item=="Rohan" else item.upper() for item in students]
# print(list3)#only rohan is titled
# #['TEJAS', 'RAHUL', 'AMAN', 'PRIYA', 'Rohan', 'NEHA']

# length = [len(item) for item in students ]
# print (length)

# There are two different operators:
# Operator	    Meaning
# !=	        Value is not equal to
# is not	    Two references are not the same object
# For comparing string values in list comprehession, use != , because it doesn't provides the same reference , its a pass by value not pass mt reference , so item "is not "Rohan" " in case of this is true not false...we dont use "is not" here it has different uses in reference level checking


# list5 = [item if item =="Tejas" else item.lower() if item =="Rohan" else item.upper() for item in students ]
# print(list5)
#['Tejas', 'RAHUL', 'AMAN', 'PRIYA', 'rohan', 'NEHA']
# Python interprets it as:
# for item in students:

#     if item == "Tejas":
#         result = item

#     elif item == "Rohan":
#         result = item.lower()

#     else:
#         result = item.upper()




# marks = [95, 72, 35, 88, 42, 20]

# # 90 and above: Excellent
# # 60 and above: Pass
# # Below 60: Fail
# result = ["Excellent" if mark >=90 else "Pass" if mark >=60 else "Fail" for mark in marks ]
# print(result)


# matrix = [
#     [1, 2, 3],
#     [4, 5, 6],
#     [7, 8, 9]
# ]

# print (matrix[0])
# print (matrix[1][1])
# print (matrix[2][2])
# list2 = []
# for lists in matrix:
#     list2.extend(lists)

# print(list2)

#using list comprehession: Double Loop
# flattened = [element for row in matrix for element in row]
# #element is the final expression to be added
# print (flattened)
# even_numbers = [element for row in matrix for element in row if element %2 ==0]
# print (even_numbers)
# print(f"sum: {sum(flattened)}")

#key learning
#[expression for outer_loop in data for inner_loop in outer_loop if condition]



# #assesment

# numbers = [12, 45, 23, 67, 12, 89, 34, 45, 90]
# numbers.remove(12)# removes first occurance
# # but to remove the duplicates use set
# unique_numbers = list(set(numbers))#list->set->list
# print(unique_numbers)
# unique_numbers.sort()
# print(unique_numbers)

# list1 = [elements for elements in numbers if elements > 40]
# print (list1)
# print(sum(list1))


# students = ["tejas", "RAHUL", "aman", "PRIYA", "rohan"]
# list1 = [elements.title() for elements in students ]
# print(list1)
# list2 = [element for element in list1 if len(element)>4]
# print(list2)
# list3 = [element if element =="Rohan" else element.upper() for element in list2 ]
# print(list3)


# marks = [
#     [85, 90, 76],
#     [45, 67, 89],
#     [92, 95, 88]
# ]

# flattened = [element for row in marks for element in row]
# print(flattened)
# list1 = [element for element in flattened if element>80]
# print(list1)
# print(sum(list1)/len(list1))
# print(max(flattened))


# a = [10, 20, 30]
# b = a
# c = a.copy()

# print(id(a))
# print(id(b))
# print(f"a and b are referenced: {a is b}")
# print(id(c))
# print(f"a and c are referenced: {a is c}\na and c are equal by value: {a==c}")



numbers = [12, 45, 23, 12, 67, 45, 89, 23, 90]
#deduplication without losing order
unique = []

for item in numbers:
    if item not in unique:
        unique.append(item)
print(unique)

     


