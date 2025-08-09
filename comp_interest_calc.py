principle=0
rate=0
time=0

while principle <= 0:
    principle=float(input("enter the principle amount:"))
    if principle <= 0:
        print("principle cant be 0")
        
while rate <= 0:
    rate=float(input("enter the rate amount:"))
    if rate <= 0:
        print("rate cant be 0")
        
while time <= 0:
    time=float(input("enter the time amount:"))
    if time <= 0:
        print("time cant be 0")
        
total=principle*pow((1+rate/100),time)
print(f"balance after {time} year/s : ${total:.2f}")