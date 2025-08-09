# MATCH-CASE (switch) : an alternative to using many elif statement
#          execute some codes if a value matches a 'case'
#          benefits : cleaner and syntax is more readable

# def day_of_week(day):
#     match day:
#         case 1:
#             return "it is MONDAY"
#         case 2:
#             return "it is TUESDAY"
#         case 3:
#             return "it is WEDNESDAY"
#         case 4:
#             return "it is THURSDAY"
#         case 5:
#             return "it is FRIDAY"
#         case 6:
#             return "it is SATURDAY"
#         case 7:
#             return "it is SUNDAY"
#         case _:
#             return "INVALID INPUT"
# print(day_of_week(5))

def is_weekend(day):
    match day:
        case "SUNDAY" | "SATURDAY":
            return True
        case "MONDAY":
            return False
        case "TUESDAY":
            return False
        case "WEDNESDAY":
            return False
        case "THURSDAY":
            return False
        case "FRIDAY":
            return False
        case _:
            return "INVALID INPUT"
print(is_weekend("PIZZA"))