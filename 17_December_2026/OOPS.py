# class programmer:
#     company = "Microsoft" # class Attribute
#     @staticmethod #no need of self , no objects in envolved in this method
#     def greet():
#         print("Hello !")
#     def __init__(self,name,salary,age):#constructor
#         self.name = name
#         self.salary = salary
#         self.age = age

# person1 = programmer("Tejas",1200000,20)
# #Tejas , 20 and 120000 are object/instance attribute
# person1.greet()
# print(person1.name, person1.salary,person1.age, person1.company)



# class calculator:
#     def __init__(self,number):
#         self.number = number
#     def square(self):
#         print(self.number**2)
#     def sqrt(self):
#         print(self.number**0.5)


# number = calculator(5)
# number.square()
# number.sqrt()


# class Demo :
#     a = 4

# obj = Demo()
# print(obj.a)  #4, prints class attributes because instance attribute is not present
# obj.a = 0 # now instance attribute is set
# print(obj.a)  #0
# print(Demo.a) #4
# # class attribute value of a has not change, only instance attribute changes


# from random import randint
# class train :
#     def book(self,trainNo,fro, to):
#         print(f"Ticket is booked in train no: {trainNo} from {fro} to {to}")
#     def getStatus(self, trainNo):
#         print(f"Train no: {trainNo} is running on time")
#     def getFare(self,trainNo,fro, to):
#         print(f"Ticket fare in train no: {trainNo} from {fro} to {to} is {randit(222,555)}")
# cognitive load




