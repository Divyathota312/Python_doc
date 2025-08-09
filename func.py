# FUNCTION --> it is a reusable code
#              () after function to invoke it

# def happy_birthday(name,age):
#     print(f"happy birthday to {name} !!!")
#     print(f"you are {age} old")
#     print(f"happy birthday to {name} !!!")
#     print()
    
# happy_birthday("bro",30)
# happy_birthday("steve",23)
# happy_birthday("gat",22)


# def display_invoice(username,amount,due_date):
#     print(f"Hello {username}!!!")
#     print(f"your bill of ${amount:.2f} is due:{due_date}")
    
# display_invoice("bro",199.23,"10/26")


# def add(x,y):
#     z=x+y
#     return z

# def sub(x,y):
#     z=x-y
#     return z

# def mul(x,y):
#     z=x*y
#     return z

# def div(x,y):
#     z=x/y
#     return z

# print(add(1,2))
# print(sub(1,2))
# print(mul(1,2))
# print(div(1,2))


def create_name(first,last):
    first=first.capitalize()
    last=last.capitalize()
    return first + " " + last

full_name=create_name("spongebob","squarepants")
print(full_name)
