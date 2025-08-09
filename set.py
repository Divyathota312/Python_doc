# set = {}--->unordered & immutable(cannot alter the values) but add/remove is OK & NO DUPLICATES
# fruits={"apple","banana","coconut","orange"}

# print(dir(fruits))
# print(help(fruits))
# print(len(fruits))
# print(fruits)--->{'banana', 'apple', 'orange', 'coconut'}
# print("pineapple" in fruits)--->false
# print(fruits[0])--->TypeError(unordered)

# fruits.add("pineapple")
# fruits.remove("apple")
# fruits.pop()-->remove what value is at first(but here it is random)
# fruits.clear()

fruits={"apple","banana","coconut","orange","coconut"}
fruits.add("pineapple")
print(fruits)#--->{'apple', 'banana', 'coconut', 'orange'}

