# while loop--->execute code while condition remains true


# name=input("enter your name:")
# if name=="":
#    print("you did not enter your name")
# else:
#     print(f"welcome {name}")
    
    
# name=input("enter your name:")   
# while name =="":
#     print("you did not enter your name") ---->infinity loop
# print(f"welcome {name}")


# age=int(input("enter your age:"))
# while age<0:
#     print("age cant be negative")
# print(f"you are {age} years old")
    
  
# food=input("enter a food you like(q to quit):")
# while not food == "q":
#     print(f"you like {food}")
#     food = input("enter another food you like ( q to quit):")
# print("bye")

num=int(input("enter a number between 1 to 10:"))
while num < 1 or num > 10:
    print(f"{num} is not valid")
    num=int(input("enter another number:"))
print(f"your number is {num}")