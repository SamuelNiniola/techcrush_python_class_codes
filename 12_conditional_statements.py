# LOGIC OPERATORS (Example)
# age = int(input("Enter your age: "))

# if age < 18:
#   print("You are a minor.")
# elif 18 <= age <= 65:               # can also be written:  elif age >= 18 and age <= 65:
#   print("You are an adult.")
# else:
#   print("You are a senior citizen.")


#Combining multiple conditions with and, or, and not
# x = 4

# if age > 18 and age < 30:
#   print("Young adult")

# if age == 25 or age == 50:
#   print("Jubilee Celebration")

# print("\n=======================================")
# gender = str(input("Enter your gender: "))

# if age == 25:
#   if gender == "male":
#     print("You should be married and be a Dad by now")
#     if x == 4:
#       print("You should have four kids already")
#   elif gender == "female":
#     print("You should be married and be a M0m by now")
#     # if x == 4:
#     #   print("You should have four kids already")
# else:
#   print("You should be happy with yourself and enjoy your singlehood while it last.")




#MATCH CASE
r = 9

match r:
    case 5:
        print("ok")
        pass
    
    case 6:
        print("not ok")
        print ("it is a six")
        pass