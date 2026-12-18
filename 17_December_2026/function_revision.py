# print("function revision started!")

# def about_me():
#     print('''I am learning Python.
#     I am practising consistently.
#     My goal is Data Science.''')

# about_me()

# def calculate_square(number):
#     print(number**2)

# calculate_square(4)
# calculate_square(5)
# calculate_square(6)



# def analyse_numbers (*numbers):#variable length argument
#     print(sum(numbers)) #numbers is a tuple
#     print(max(numbers))
#     print(min(numbers))
#     l2 = [item for item in numbers if item%2==0]
#     print(len(l2))
#     print(len(numbers) - len(l2))

# #method 1 
# analyse_numbers(1,2,4,5,6,7,7,8,3)
# #method 2 unpacking
# l1 = [1,2,4,5,6,7,7,8,3]
# analyse_numbers (*l1) # the * before l1 unpacks the list
# #m1 and m2 are conceptually equivalentt to analyse_numbers(1, 2, 4, 5, 6, 7, 7, 8, 3)#

# #m3 direct passing the list
# def analyse_numbers (numbers):
#     print(sum(numbers)) 
#     print(max(numbers))
#     print(min(numbers))
#     l2 = [item for item in numbers if item%2==0]
#     print(len(l2))
#     print(len(numbers) - len(l2))

# values = [1, 2, 4, 5, 6, 7, 7, 8, 3]

# analyse_numbers(values)

# # Syntax	        What the function receives
# # def func(*args)	Tuple of positional arguments
# # def func(args)	One argument, which can be a list
# # func(*values)	    Unpacks an iterable into positional arguments
# # func(values)	    Passes the entire list as one argument





def word_frequency(sentence):
    data = sentence.lower()
    print(data)
    words = data.split()
    print(words)
    frequency = {}
    for word in words:
        frequency[word] = frequency.get(word,0) + 1
    print(frequency)
    

word_frequency("Python is fun and Python is powerful")


def student_report(records):
    result = {}
    for student, mark in records.items(): # mark is a tuple
        print("result" ,student,sum(mark),sum(mark)/len(mark))
        result [student] = sum(mark)
        if min(mark) < 40 :
            print("Fail")
        else:
            print("pass")
    topper = max(result, key = result.get)
    print(topper, result[topper])


records = {
    "A": (85, 90, 78),
    "B": (70, 88, 92),
    "C": (95, 91, 89)
}
student_report(records)


t1 = (1,2,3,4,5,7,9)
print((8,)>t1)# t
t1 = (9,2,3,4,5,7,9)
print((8,)>t1) #f



def remove_duplicate(items):
    l1 = []
    for item in items :
        if item not in l1 :
            l1.append(item)
    print(l1)


items = [4, 2, 4, 7, 2, 9, 7, 1]
remove_duplicate(items)




def validate_password(password):
    if len(password)>=8:
        has_upper = False
        has_lower = False
        has_digit = False
        for character in password:
            if character.isupper():
                has_upper = True
            elif character.islower():
                has_lower = True
            elif character.isdigit():
                has_digit = True

        if has_digit and has_lower and has_upper:
            print ("valid")
        else:
            print("Invalid")
    else:
        print("Invalid")

password = "Tejas@568"
validate_password(password)






# password = "ABCDEFGH1"
# print(password.islower(),password.isupper(), password.isalpha())