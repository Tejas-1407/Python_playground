# text  = "  Python Programming Is FUN  "
# print (text.lower())
# print (text.upper())
# print (text.capitalize())
# print (text.title())
# print (text.strip())
# print (text.replace("FUN" , "AWESOME"))
# print (text.count("m"))
# print (text.index("Programming"))
# print (text.find("Programming"))



# email = "tejas@gmail.com"
# filename = "assignment.pdf"
# website = "https://www.google.com"

# print("gmail" in email)
# print("yahoo" in email )
# print(email.startswith("tejas"))
# print(email.endswith(".com"))
# print(filename.endswith(".pdf"))
# print(website.startswith("http"))
# print("python" not in email)



# sentence  = "Python is powerful and Python is fun"
# words = "apple,banana, mango,orange"
# user = "Tejas:21:IIT Jodhpur"

# print(sentence.split(" "))
# print(words.split(","))
# print(user.split(":"))

# words = ["Python" ,"is" ,"powerful"]
# result = " ".join(words)
# print(result)
# print(words) #string is replaced by list in words see bcz variables stores the object not governance 🤧 
# words = ["2026", "12", "05"]
# result = "-".join(words)
# print(result)
# words = ["apple", "banana", "mango"]
# result = "|".join(words) # result = print("|".join(["apple", "banana", "mango"])
# print(result)
# print(sentence.partition("and"))
# print(user.partition(":"))



# words = ["Python", "is", "interesting"]
# user = "Tejas:21:IIT Jodhpur"

# print(" ".join(words))
# result = " ".join(words)
# print (result)
# result = "-".join(words)
# print(result)
# print ("|".join(["apple", "banana" ,"mango"])) #its a list
# print (user.partition(":"))
# print (user.partition("21"))


# name = "Tejas"
# age = 21
# college = "IIT Jodhpur"
# cgpa = 8.5

# print(f"{name} {age} {college} {cgpa}")
# print(f"{name}\n{college}")
# print(f"age after 5 years: {age + 5}")
# print(f"cgpa: {cgpa:.2f}")
# print(f"{name} studies at {college} and has a CGPA of {cgpa:.2f}")



# raw = "   tejas Batav,21,iit jodhpur   "

# data = raw.strip().split(",")
# print(data)
# print(f"Name: {data[0].title()}\nAge: {data[1]}\nCollege: {data[2]}") remaining iit jodhpur part



# username = "   tEjAs BaTaV   "
# data = username.strip().lower()
# print(data.upper())
# print(data)
# print(data.title())


# email = "tejas.batav21@gmail.com"
# data = email.partition("@") #gives tuple of 3 elements , size = 3
# print (data)
# #usename menas tejas.batav21 = data[0]
# print(f"1.Username: {data[0]}\n2.Domain: {data[2]}\n3.Usename Length: {len(data[0])}\n4.Ends with .com: {email.endswith(".com")}")
# print("\n".join([f"1.Username: {data[0]}", f"2.Domain: {data[2]}" , f"3.Usename Length: {len(data[0])}",  f"4.Ends with .com: {email.endswith(".com")}"]))

# split(list) and partition(tuple of 3 elements) returns data , strip lower upper title etc for raw cleaning, join or f string for data representation
# - strip(), lower(), upper(), title() → cleaning.
# - split(), partition() → extracting.
# - join(), f-strings → combining and presenting.
# - count(), find(), replace() → searching and modifying.



# sentence = "Python is easy. Python is powerful. Python is useful."
# print(sentence.count("Python"))
# print(sentence.replace("Python" , "C++"))
# print(sentence.find("powerful"))
# data = sentence.split(" ")
# print(len(data))



word = "programming"
print(word[::-1])
print(word[::2])
print(word[:4])
print(word[-4:])
print(word.rstrip("g").lstrip("p")) # more clear way word[1:-1] rogrammin
print(word[1:len(word)-1]) #rogrammin
print(word[-(len(word))+1:-1]) #rogrammin


# for the end striclty [x:] always , dont do [x:len(word)] or [-len(word) + x:0] not possible
# [:-1] is second last bcz -1 excludes, [:] is last & [len(word)] is second last ,[:] is last 





# full_name = "  tejas batav  "
# data = full_name.strip().lower().split()
# print(f"Original: {full_name}\nUsername: {"_".join(data)}\nUppercase: {" ".join([data[0].upper(),data[1].upper()])}\nInitials: {"".join([data[0][:1].upper(), data[1][:1].upper()])}")


#" ".join([data[0].upper(), data[1].upper()]->full_name.strip().upper()



# log = "ERROR: Database connection failed"

# print(f"Error: {log.startswith("ERROR")}")
# data = log.partition(" ")
# print(data[2])
# print(f"number of char: {len(data[2])}")
# print(data[2].replace("failed" , "resolved"))
# #string immutable




# students = " tejas, RAHUL, aman, PRIYA, "
# data = students.strip().rstrip(",").title().split(", ")
# print(data)
# print(" | ".join(data))

# -> much better version: list comprehession
# students = " tejas, RAHUL, aman, PRIYA, "

# data = [name.strip().title() for name in students.split(",") if name.strip()]
# print(data)


# password = "Python@2026"
# print(f"{password[:2]}{"*"*8}{password[-1:]}")



# # Mission 8 — Timed assessment
# text = "  Python Programming is AMAZING and Python is powerful.  "

# data = text.strip()
# print(data)
# print(len(data))
# print(data.count("Python"))
# print(data.find("AMAZING"))
# print(data.lower())
# print(data[::-1])



# email = "  Tejas.Batav@GMAIL.COM  "
# data = email.strip().partition("@") #tuple data
# print(f"Username: {data[0].lower()}\nDomain: {data[2].lower()}\nValid domain: {email.strip().endswith(".COM")}\nUsername Length: {len(data[0])}")

# # This works for this particular input, but your validation is case-sensitive.
# # Better:
# # email.strip().lower().endswith(".com")


# sentence = "python is interesting and python is useful"
# print(sentence.title())
# data = sentence.split(" ")#list
# print("-".join(data))
# print(data)


# word = "COMPUTER"
# print(word[:3])
# print(word[-3:])
# print(word[::-1])
# print(word[::2])
# print(word[1:-1])
# print(word.replace("PUT" , "CAT"))


# data = "  apple::banana::mango::orange::  "
# # result = [item.strip() for item in data.split("::") if not item.isspace()] worked for this case
# # better :-
# result = [item.strip() for item in data.split("::") if item.strip()]
# print(result)
# # # print(result[:-1])

# # Input	 |isspace()	|if not item.isspace()
# # "  "	 |True	    |Filtered
# # ""	     |False	    |Retained
# # "apple"  |False	    |Retained


# # Remember the distinction
# # Expression	  ->Empty string ""
# # item.isspace()  ->False
# # bool(item)	  ->False
# # if item.strip() ->False