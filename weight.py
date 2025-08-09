weight=float(input("enter your weight :"))
unit=input("kg or pounds? :")

if unit=="kg":
    weight=weight*2.205
    unit="lbs"
    print(f"your weight is :{round(weight,1)}{unit}")
elif unit=="pounds":
    weight=weight/2.205
    unit="kgs"
    print(f"your weight is :{round(weight,1)}{unit}")
else:
    print(f"{unit}is not valid")
    
