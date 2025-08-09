fruits=["apple","orange","banana","coconut"]
vegs=["celery","carrots","potatoes"]
meats=["chicken","fish","turkey"]

groceries=[fruits,vegs,meats]

# print(groceries)-->[['apple', 'orange', 'banana', 'coconut'],
#                     ['celery', 'carrots', 'potatoes'], 
#                     ['chicken', 'fish', 'turkey']]
# print(groceries[0])-->['apple', 'orange', 'banana', 'coconut']
# print(groceries[0][0])-->apple
# print(groceries[1][3])-->IndexError


# groceries=[["apple","orange","banana","coconut"],["celery","carrots","potatoes"],["chicken","fish","turkey"]]
# works same

# for collection in groceries:
#     for food in collection:
#         print(food,end=" ")--->apple orange banana coconut 
#                                celery carrots potatoes
#                                chicken fish turkey
#     print()