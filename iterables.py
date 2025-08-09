# ITERABLES --> object that can return one at a time allowing it to be iterated over a loop

# nums=[1,2,3,4,5]
# for num in nums:
#     print(num)

# for num in reversed(nums):
#     print(num,end=" ")


# fruits={"apple","banana","coconut","orange"}
# for fruit in fruits:  # --> reversed will not work on set
#     print(fruit)


# name="BRO CODE" -->string
# for nam in name:
#     print(nam)


my_dict={"a":1,"B":2,"C":3,"D":4}  # --> key:value
for key,value in my_dict.items():
    print(key,value)