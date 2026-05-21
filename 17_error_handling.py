# Error Handling

"""
Error handling allows you to manage runtime errore (exceptions) in a clean and controlled way.
Instead of allowing your program to crash, you can catch the error, display a helpful message
or take corrective actions.
Using try, except, else and finally
"""

# try: Code that might raise an error is placed inside the try block.
# except: If an error occurs in the try block, it is caught by the except block.
# else: Code inside the else block is executed if no error occurs in the try block.
# finally: Code inside the finally block is always executed, regardless of whether an error occurred or not.


# # Basic Example:
# try: 
#     x = 10 / 0                              # Division by zero
# except ZeroDivisionError:
#     print("Cannot divide by zero.")
# else:
#     print("Division successful.")
# finally:
#     print("Execution completed.")

# # This is going to throw error as 10 annot be divided by 0, hence the output for except and finally would be executed.

# try: 
#     x = 10 / 2                              # Division by zero
# except ZeroDivisionError:
#     print("Cannot divide by zero.")
# else:
#     print("Division successful.")
# finally:
#     print("Execution completed.")

# # In this case, 10 is divisible by 2, so else and finally would be executed, there is no division error here.





#CUSTOM Exception Errors. 
# Note the word "raise"

def check_age(age):
    if age < 0:
        raise ValueError("Age cannot be negative")
    return age

try:
    check_age(-5)
except ValueError as e:
    print(f"Error:{e}")
