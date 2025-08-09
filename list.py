# list = [] ordered & changeable & duplicates-->OK

fruits =["apple","orange","banana","coconut"]

# print(dir(fruits))--->insert,pop,copy,append,sort,len....
# print(help(fruits))
# print(fruits[1])
# print(fruits[4])--->IndexError

# print(fruits[1:3])--->['orange', 'banana']
# print(fruits[::2])-->['apple', 'banana']
# print(fruits[::-1])--->['coconut', 'banana', 'orange', 'apple']  

# for fruit in fruits:
#     print(fruit)--->apple
#                     orange
#                     banana
#                     coconut

# print("pineapple" in fruits)--->False
# fruits[0]="pineapple"
# for fruit in fruits:
#     print(fruit)--->pineapple
#orange
#banana
#coconut
# fruits.append("pineapple")--->to add at the end 
# fruits.remove("apple")
# fruits.insert(0,"pineapple")
# fruits.sort()
# fruits.reverse()
# fruits.clear()
# fruits.index("apple")
# fruits.index("pineapple")-->valueError(value not found)
# fruits.count("banana")