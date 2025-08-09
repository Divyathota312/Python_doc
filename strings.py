# name =input("enter your name:")
# phone=input("enter your phone no:")

# result=len(name)
# result = name.find(" ")
# result = name.find("B") ----> no result= -1
# result=name.capitalize() ----> 1st letter is capitalized
# result=name.upper()
# result=name.lower()
# result=name.isdigit() ---->123=true divya3=false
# result=name.isalpha() ---->divyathota=true   divya thota=false
# result=phone.count("-")
# result=phone.replace("-"," ")

# print(help(str))

# print(result)



user=input("enter your name:")

if len(user)>12:
    print("username should be less than 12 characters")
elif not user.find(" ")== -1:
    print("username cant contain spaces")
elif not user.isalpha():
    print("username cant contain numbers")
else:
    print(f"welcome{user}")
    