# dictionary = a collection of {key:value} pairs
#             ordered and changeable NO duplicates

capitals={"USA":"washington D.C.",
          "india":"new delhi",
          "china":"beijing",
          "russia":"moscow"}
# print(dir(capitals))
# print(help(capitals))
# print(capitals.get("india"))-->new delhi
# print(capitals.get("japan"))-->None

# if capitals.get("russia"):
#     print("that capital exists")
# else:
#     print("that capital doesnt exist")

# capitals.update({"germany":"berlin"})
# print(capitals)-->{'USA': 'washington D.C.', 
#                    'india': 'new delhi', 'china': 'beijing', 
#                    'russia': 'moscow', 'germany': 'berlin'}  

# capitals.pop("china")
# print(capitals)-->{'USA': 'washington D.C.', 
#                    'india': 'new delhi', 'russia': 'moscow'}  

# capitals.popitem()--->removes latest key value
# print(capitals)-->{'USA': 'washington D.C.', 
#                    'india': 'new delhi', 'china': 'beijing'}    

# capitals.clear()
# print(capitals)-->{}  

# keys=capitals.keys()
# print(keys)-->dict_keys(['USA', 'india', 'china', 'russia'])

# keys=capitals.keys()
# for key in capitals.keys():
#     print(key)-->USA
#                  india
#                  china
#                  russia

# values=capitals.values()
# for value in capitals.values():
#     print(value)-->washington D.C.
#                    new delhi
#                    beijing
#                    moscow

# items=capitals.items()
# print(items)-->dict_items([('USA', 'washington D.C.'), 
#                            ('india', 'new delhi'), ('china', 'beijing'), 
#                            ('russia', 'moscow')])  

# for key,value in capitals.items():
#     print(f"{key}:{value}")-->USA:washington D.C.
#                               india:new delhi
#                               china:beijing
#                               russia:moscow