# MODULES -->  a file containing code you want to inclue in your program
#              use 'import' to include a module (in-build)
#              useful to break up a large program into separate files

# import math
# import math as m
# from math import pi --> not that preferable as this may cause confusion
# print(m.pi)

pi = 3.14159
def square(x):
    return x**2
def cube(x):
    return x**3
def circumference(radius):
    return 2*pi*radius
def area(radius):
    return pi*radius**2