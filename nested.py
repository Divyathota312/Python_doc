# nested loop ---> loop inside another Loop 
# outer loop:
#     inner loop:


# for x in range(1,10):
#     print(x,end="") --->123456789


# for x in range(3):
#     for x in range(1,10):
#         print(x,end=" ") --->1 2 3 4 5 6 7 8 9 1 2 3 4 5 6 7 8 9 1 2 3 4 5 6 7 8 9


# for x in range(3):
#     for y in range(1,10):
#         print(y,end=" ")
#     print() --->1 2 3 4 5 6 7 8 9 
#                 1 2 3 4 5 6 7 8 9
#                 1 2 3 4 5 6 7 8 9

rows=int(input("enter the num of rows:"))
cols=int(input("enter the num of cols:"))
symbol=input("enter a symbol to use:")
for x in range(rows):
    for y in range(cols):
        print(symbol,end="")
    print()