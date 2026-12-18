# print("Set revision started!")

# numbers = {10 , 20 , 30 , 20 , 10 , 40 , 30 }

# print(numbers)
# print(len(numbers))
# print(type(numbers))


# a = {}
# b = set()
# print(type(a))
# print(type(b))


# fruits = {"apple", "banana", "mango"}
# fruits.add("orange")#adds one element
# print(fruits)
# fruits.add("grapes")
# fruits.update(["kiwi" , "papaya"])#adds multiple elements
# print(fruits)
# fruits.remove("banana") #raises a keyvalue error if absent
# print(fruits)
# fruits.discard("mango") #smooth 
# print(fruits)
# random = fruits.pop()# removes and returns an arbitrary element from set
# print(random)
# fruits.clear()#truncates
# print(fruits)


# fruits = {"apple", "banana", "mango"}

# fruits.discard("orange") #Nothing
# fruits.remove("orange") #KeyError


# A = {1, 2, 3, 4, 5}
# B = {4, 5, 6, 7, 8}

# union = A.union(B)
# print(union)
# print(f"A union B: {A|B}")
# intersection = A.intersection(B)
# print(intersection)
# print(f"A intersection B: {A&B}")
# Difference = A.difference(B)#remove elements of B from A
# print(Difference)
# print(f"A difference B: {A-B}")
# print(f"B difference A: {B-A}")
# Symmetric_difference = A.symmetric_difference(B)
# print(Symmetric_difference)
# print(f"Symmetric Difference: {A^B}")#elements belonging to either set but not their intersection.



# A = {1, 2, 3}
# B = {1, 2, 3, 4, 5}
# C = {7, 8, 9}

# print(A.issubset(B))
# print(B.issuperset(A))
# print(A.isdisjoint(B))# No comman element ?
# print(B.issubset(C))
# print(A is B)
# print(A in B)#False ,But A was a subset of B.....i m hurt he betrayed, Coping: 
# # - A in B asks: Is the entire set A an element inside B?
# # - A.issubset(B) asks: Are all elements of A present inside B?

# print(A<=B)
# print(B>=A)
# # <= checks whether A is a subset of B.
# # A < B → proper subset (subset but not equal).
# # A >= B → superset.
# # A > B → proper superset.


# x = {1, 2, 3}
# y = {1, 2, 3}

# print(x == y) #true , same values
# print(x is y) # not reference



# students_python = {"Tejas", "Rahul", "Aman", "Priya", "Rohan"}
# students_ml = {"Tejas", "Aman", "Neha", "Karan", "Priya"}

# a = students_python
# b = students_ml
# intersection = a & b
# print(intersection)

# print(a-b) #very simple one
# only_python = (a^b)&a
# print(only_python)
# only_python = a- (a&b)
# print(only_python)
# print((a^b)- b)

# print(f"{b-a}\n{(a^b)&b}\n{(a^b)-a}\n{b-(a&b)}")

# print(a|b)#Union means unique across all

# print(a^b)
# print(len(a|b))


# #set comprehension 
# numbers = [1, 2, 2, 3, 4, 4, 5, 6, 6, 7, 8, 9, 10]

# result = {element for element in numbers if element % 2 == 0 }
# print(result)
# result = {element**2 for element in numbers}
# print(result)
# result = {element**3 for element in numbers if element % 2 != 0}
# print(result)
# result = {element for element in numbers if element > 5}
# print (result)
# result = {element**2 for element in numbers if element > 4 and element % 2 == 0}
# print(result)


# numbers = [2, 2, 3, 3, 4, 4]
# result = {x for x in numbers}
# print(result)


# numbers = [2, 4, 5, 7, 8, 10, 11, 12]
# result = {item for item in numbers if item > 5 and item < 12 and item % 2 == 0}
# print(result)
# words = ["apple", "banana", "apple", "mango", "banana"]
# result = {len(item) for item in words }
# print(result)

# numbers = [1, 2, 3, 4, 5, 6]
# #conditional expression comprehesion
# result = {item**2 if item % 2 == 0 else item**3 for item in numbers }
# print(result)


# #set_assesment 

# numbers = [12, 45, 23, 12, 67, 45, 89, 23, 90]
# result = set(numbers)
# print(type(result))
# print(len(result))
# even =  {item for item in result if item % 2==0}
# print (even)
# print(max(result),min(result))


# python = {"Tejas", "Rahul", "Aman", "Priya", "Rohan"}
# ml = {"Tejas", "Aman", "Neha", "Karan", "Priya"}
# print(python&ml)
# print(python-ml)
# print(ml-python)
# print(python^ml)
# all_students = {"Tejas", "Rahul", "Aman", "Priya", "Rohan", "Neha", "Karan", "Vikram"}
# print(all_students-(python|ml))


# A = {1, 2, 3}
# B = {1, 2, 3, 4, 5}
# C = {7, 8, 9}
# print(A<B) #true
# print(A>B) #False
# print(A.isdisjoint(B)) #false
# print(A==B) #false
# #........

 
# numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# result = {item**2 for item in numbers if item %2 ==0}
# print(result)
# result = {item**3 for item in numbers if item % 2 != 0}
# print(result)
# result = {item for item in numbers if item % 2 == 0 and item % 3 ==0 }
# print(result)
# result = {item**2 if item % 2 == 0 else item ** 3 for item in numbers}

# print (result)




