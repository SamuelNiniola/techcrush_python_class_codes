############################333
# def greetBasic():      
#     return "Hello!"

# greet = greetBasic()      # the function has been called here

# print (greet)              # will Output "Hello!"



# def greet(name, age):
#     return f"Hello, {name} ({age})!"

# greetings = greet("John", 36)

# print (greetings)                       # will Output "Hello, John (36!)"


#can be used to calculate too
# def calculate(number1, number2):
#     return number1 * number2

# nowCalculate = calculate(6, 8)

# print (nowCalculate)                       # will Output "14"



# def greetWithArgs(name="Guest"):
#     print(f"Hello, {name}!")

# greetWithArgs()

# def greetWithArgs(name, age = 30):
#     print(f"Hello, {name} {age}!")

# greetWithArgs("John")
# greetWithArgs(name = "John")


# def add(a, b):
#     return a + b

# result = add(3, 4)
# print(result)                             # will Output "14"



# #lambda function - argument: expression
# #Sample
# add = lambda x, y: x * y
# print(add(3, 5 ))                           # will Output "15"




#I need more explanation on *args and *kwargs






#Function Documentation

def add(a, b):
    """
    Add two numbers.

    Parameters:
    a (int or float): The first number.
    b (int or float): The second number.

    Returns:
    int or float: The sum of a and b.
    """
    return a + b



# Higher Order function
def apply_function(func, x, y):
    return func(x, y)

result = apply_function(add, 3, 6)
print(result)
