...
#  What is a module?
# A module is a file containing python definitions and statements. It includes:
# -> Functions
# -> Variables
# -> Classes
# -> imports

# Modules allows you to organize your codes into logical sections, making it reusable and easier to engage.



# Types of Modules
# -> Third-Party Modules (written by other devs to make work easier and they made it available for others to install)
                          # (they are made available for others to install from the python manager https.//pypi.org)
# -> Custom Modules (written by yourself)
# -> Builtin Modules (i.e built into python directly, you do not have to install or write them)
...



# Using Builtin Modules )
# Examples of builtin modules in python are
# -> math
# -> os
# ->
# ->





# To use a Module, you have to import it
# import math

# print(math.sqrt(16))      # will return 4.0

# x = math.ceil(2.4)          # to the next highest whole number
# y = math.floor(2.4)         # to the next highest whole number

# print(x)  # will return 3
# print(y)  # will return 2

# # to use the round function
# print(round(2.8))       # will return 3, rounded up
# print(round(2.2))       # will return 2  rounded down

# # ====== Date and Time ======
# import datetime

# x = datetime.datetime.now()
# print(x)

# y = datetime.datetime(2026, 5, 17)
# print(y)


# # You can also import specific function from a module. for example
# from math import pi
# print(pi)


# # Renaming an import
# import math as mx        # here the builtin module math was renamed mx
# print(mx.sqrt(16))       # will return 4.0


# Lets create a script to import circle.py
import circle

radius = 5
area = circle.area(radius)
shape = circle.shape()
print(f"The area of the {shape} with radius{radius} is {area}")




def testing():
    return True