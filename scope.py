# VARIABLE SCOPE --> where a variable is visible and accessible
# scope resolution --> local < enclosed < global < built-in
# priority LEGB

#LOCAL

# def fun1():
#     a=1
#     print(a)
# def fun2():
#     b=2
#     print(b)  
# fun1() --> 1
# fun2() --> 2


#LOCAL

# def fun1():
#     a=1 --> local
#     print(b)
# def fun2():
#     b=2
#     print(a)  
# fun1()
# fun2() --> error


# ENCLOSED

# def fun1():
#     a=1
#     def fun2():
#         print(a)  
#     fun2()
# fun1()


# GLOBAL

# x=4
# def fun1():
#     print(x)
# def fun2():
#     print(x)
# fun1()
# fun2()


#BUILT-IN

from math import e 
def fun1():
    print(e)
e=3
fun1()
