

price1=1233.1456
price2=-1523.45
price3=15672.34

print(f"price 1={price1:.2f}")
print(f"price 2= ${price2}")
print(f"price 3={price3:.3f}")

print(f"price 2= ${price2:10}") #---->10 spaces
# print(f"price 2= ${price2:010}") ---> 0 padded price 2= $-000123.45
# print(f"price 2= ${price2:<10}") ---->left justified
# print(f"price 2= ${price2:>10}") --->right justified
# print(f"price 2= ${price2:^10}") --->center justified
print(f"price 2= ${price2:+}") #--->positive or give space 
# print(f"price 2= ${price2:,}") --->price 2= $-1,523.45
# print(f"price 2 = ${price2:+,.2f}") --->price 2 = $-1,523.45