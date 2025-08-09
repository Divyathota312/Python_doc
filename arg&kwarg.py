# *args -->arguments   allow to pass multiple non key argumments
# **kwargs --> keyword arguments   allow to pass multiple keyword arguments
#   1.positional  2.default  3.keyword  4.ARBITARY

# def add(*args):   # tuple   using args we can give as many inputs as we want   it dont need to be only args it can be num or something else
#     total=0
#     for arg in args:
#         total +=arg
#     return total
# print(add(1,2,3,4))
    
# def name(*args):
#     for arg in args:
#         print(arg,end=" ")
# name("spongbob","squarepants")


# def address(**kwargs): --> dict
# #     for value in kwargs.values(): -->1234 street
# #                                      tree street
# #                                      NZ
# #                                      56732
# #     for value in kwargs.keys(): -->street
# #                                    city
# #                                    state
# #                                    zip
#     for key,value in kwargs.items():
# #         print(f"{key}:{value}")  -->street:1234 street
# #                                     city:tree street
# #                                     state:NZ
# #                                     zip:56732
# address(street="1234 street",
#         city="tree street",
#         state="NZ",
#         zip="56732")
    
    
# EXERCISE:

def shipping_label(*args,**kwargs): # keyword follow positional arguments
    for arg in args:
        print(arg,end=" ")
    print()
    
    if "apt" in kwargs:
        print(f"{kwargs.get('street')} {kwargs.get('apt')}")
    else:
        print(f"{kwargs.get('street')}")
        
    print(f"{kwargs.get('city')} {kwargs.get('state')} {kwargs.get('zip')}")

shipping_label("dr","spongebob","squarepant","III",
               street="1234 street",
               city="tree street",
               state="NZ",
               zip="56732")