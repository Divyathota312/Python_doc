import random

# print(help(random))-->since it has the same name as the standard library module named 'random' and prevents importing that standard library module) 

# number = random.randint(1,6)
# print(number)-->a random number will be displayed

# low=1
# high=100
# options=("rock","paper","scissors")
# cards=["2","3","4","5","6","7","8","9","10","J","K","Q","A"]

# number=random.randint(low,high)

# number = random.random()--> random floating number is displayed
# print(number)

# option=random.choice(options)
# print(option)

# random.shuffle(cards)
# print(cards)-->['K', '2', '4', '6', 'A', '7', 
#                 'J', '8', '10', 'Q', '3', '5', '9']

# .................................EXERCISE.........................................

low=1
high=100
guesses=0
number=random.randint(low,high)
while True:
    guess=int(input(f"enter a number between {low}-{high}:"))
    guesses+=1
    
    if guess<number:
        print(f"{guess} is too low")
    elif guess>number:
        print(f"{guess} is too high")
    else:
        print(f"{guess} is correct!!")
        break
    
print(f"this round took you {guesses} guesses")