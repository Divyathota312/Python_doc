# MEMEBERSHIP OPERATORS --> used to test a value is found in a sequence(list,tuple,dict,string,set) or not
#                           1. in
#                           2. not in

#TUPLE
# word="apple"
# letter=input("guess a letter in the word:")
# if letter in word:
#     print("correct guess!!!")
# else:
#     print("wrong guess!!!!")

# if letter not in word:
#     print("wrong guess!!!!")
# else:
#     print("correct guess!!!!")


#SETS
# students={"A","B","C"}
# student =input("enter the name:").upper()
# if student in students:
#     print(f"{student} is a student")
# else:
#     print(f"{student} is not a student")


#DICT
# grades={"sandy":"A",
#         "squid":"B",
#         "sponge":"C"}
# student=input("enter the name of student:")
# if student in grades:
#     print(f"{student} grade is {grades[student]}")
# else:
#     print("student not found")


#STRING
email="lakshmidivyathota@gmail.com"
if "@" in email and "." in email:
    print(f"email is valid!!!")
else:
    print(f"invalid email")