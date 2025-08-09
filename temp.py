unit=input("is temp in c or f:")
temp=float(input("enter the temp:"))

if unit=="c":
    temp=round((9*temp)/5+32,1)
    print(f"the temp in F : {temp}F")
    
elif unit=="f":
    temp=round((temp-32)*5/9,1)
    print(f"the temp in C : {temp}C")
    
else:
    print(f"{unit}is not valid")