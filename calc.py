operator=input("enter an opperator(+ - * /): ")
num1=float(input("enter num1:"))
num2=float(input("enter num2:"))

if operator =="+":
    result=num1+num2
    print(round(result,3))
elif operator =="-":
    result=num1-num2
    print(round(result,3))
elif operator =="*":
    result=num1*num2
    print(round(result,3))
elif operator =="/":
    result=num1/num2
    print(round(result,3))
else:
    print(f"{operator} is not valid")
