print("string revision started")
name = "Tejas Batav"
########012345678910

print(name)
#
print(name[0]) # T
print(name[:1]) # T
print(name[0:1])# T
print(name[-len(name):-len(name)+1]) # T
#
print(len(name))# 11
print(name[-1:]) # v
print(name[len(name)-1:]) # v
print(name[len(name)-1:len(name)]) # v
#
print(name[:5])# first five
print(name[-len(name):-len(name)+6]) #first five , add 6 not 5 since 6th is excluded
#
print(name[len(name)-5:]) #last five , substract 5 not 6 , subract least as possible
print(name[6:])#last five
print(name[-5:])# last five , easy way , if asked last do using negative index
#
print(name[::-1]) #reverse the string
#
print(name[::2])#every second character


# mission 
text = "  Python Programming Is FUN  "
data = text.strip().lower()
print(data)
print(data.upper())
print(data.capitalize())
print(data.title())
print(text.strip())
print(text.replace("FUN" ,"AWESOME" ).strip())
print(data.count("m"))
print(text.find("Programming"))# if absent returns -1
print(text.index("Programming"))# if absent raises ValueError


# Mission 3

email = "tejas@gmail.com"
filename = "assignment.pdf"
website = "https://www.google.com"

print("gmail" in email)# remember to put ""
print("yahoo" in email)
print(email.startswith("tejas"))
print(email.endswith(".com"))
print(filename.endswith(".pdf"))
print(website.startswith("https"))
print("python" not in email)



#Mission 4

sentence = "Python is powerful and Python is fun"
words = "apple,banana,mango,orange"
user = "Tejas:21:IIT Jodhpur"
sentence_data = sentence.split(" ") #list
print(sentence_data)
words_data = words.split(",")#list
print(words_data)
user_data = user.split(":")#list
print(user_data)

print(" ".join(["Python", "is","interesting"]))
print("-".join(["2026", "12" ,"05"]))
print("|".join(["apple", "banana","mango"]))

user_partition = user.partition(":")# tuple
print(user_partition)
sentence_partition = sentence.partition("and")#tuple
print(sentence_partition)


words = ["Python", "is", "interesting"]
user = "Tejas:21:IIT Jodhpur"
print(" ".join(words))
print("-".join(words))
print("|".join(["apple","banana", "mango"]))
print(user.partition(":"))
print(user.partition("21"))


# mission 5
name = "Tejas"
age = 21
college = "IIT Jodhpur"
cgpa = 8.5
#f-string
print(f"{name} {age} {college} {cgpa}")
print(f"name: {name}\ncollege{college}")
print(f"age after 5 years: {age+5}")
print(f"cgpa: {cgpa:.2f}")
print(f"{name} studies at {college} and has a CGPA of {cgpa:.2f}")

# mission6
raw = "   tejas kumar,21,iit jodhpur   "
data = raw.strip().title().split(",")
print(f"Name: {data[0]}\nage: {data[1]}\nCollege: {data[2][:3].upper()+data[2][3:]}")


username = "   tEjAs BaTaV   "
data = username.strip().lower()
print(data.upper())
print(data)
print(data.title())
print(data.capitalize())

#
email = "tejas.batav21@gmail.com"
data = email.partition("@")
print(f"Username: {data[0]}\nDomain: {data[2]}\nUsername Length: {len(data[0])}\nValid Domain: {email.endswith(".com")}")

#
sentence = "Python is easy. Python is powerful. Python is useful."
print(sentence.count("Python"))
print(sentence.replace("Python" ,"C++"))
print(sentence.find("powerful"))
data = sentence.strip().split()
print(len(data))

#
word = "programming"
print(word[::-1])
print(word[::2])
print(word[:4])# first four
print(word[-4:])# last four , simple dont make it complicated
print(word[1:-1])#start from 2nd , excluding last


# mision7
full_name = "  tejas batav  "
data = full_name.strip().lower().split()
print(f"Original: {full_name}\nUsername: {"_".join(data)}\nUppercase: {" ".join(data) }\nInitials: {(data[0][:1]+data[1][:1]).upper()}")


log = "ERROR: Database connection failed"
print(f"ERROR ?: {"ERROR" in log}")
message = log.lstrip("ERROR: ")
print (f"message :{message}")
print(len(message))
new_message = message.replace("failed" , "resolved")
print(new_message)
print(new_message.endswith("resolved"))


#best method: list comprehession , key concept is the condition if item.strip() and the expression(final addition changes) item.strip and title()
students = " tejas, RAHUL, aman, PRIYA, "
data = [item.title().strip() for item in students.split(",") if item.strip()]
print(data)
print("|".join(data))


# key concept is the string multiplication and the last element is easilu accessed by [-1:]
password = "Python@2026"
print(f"{password[:2]}{"*"*8}{password[-1:]}")



# mission8
text = "  Python Programming is AMAZING and Python is powerful.  "

data = text.strip()
print(data)
print(len(data))
print(data.count("Python()"))
print(data.find("AMAZING"))
print(data.lower())
print(data[::-1])



email = "  Tejas.Batav@GMAIL.COM  "

data = email.lower().strip().partition("@")
print(f"Username: {data[0]}\nDomain: {data[2]}\nValid Domain: {data[2].endswith(".com")}\nUsername Length: {len(data[0])}")



sentence = "python is interesting and python is useful"

print(sentence.title())
data = sentence.split() #list
print("-".join(data))
print(data)



word = "COMPUTER"
print(word[:3])
print(word[-3:])
print(word[::-1])
print(word[::2])
print(word[1:-1])
print(word.replace("PUT","CAT"))




data = "  apple::banana::mango::orange::  "

list1 = [item.strip() for item in data.split("::") if item.strip()]

print(list1)
print(" | ".join(list1))