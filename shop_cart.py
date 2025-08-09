foods=[] # set is not used as it is unordered
prices=[] # tuple is not used beacause it is unchangeable
total=0

while True:
    food = input("enter a food to buy(q to quit):")
    if food.lower() =="q": # .lower() to covert captial Q to q
        break
    else:
        price =float(input(f"enter the price of a {food}:$"))
        foods.append(food)
        prices.append(price)
        
print("-------YOUR CART-------")
for food in foods:
    print(food,end="  ")
for price in prices:
    total+=price

print()
print(f"your total is : ${total}")