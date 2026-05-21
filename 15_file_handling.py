# Opening Files
# Use the open() function to open a file.
# Always close files to free resources

# file = open("example.txt", "r")                 # Opens in read mode
# content = file.read()
# print(content)
# file.close()

# Reading Files
# Methods: read(), readline(), readlines().
# with open("example.txt", "r") as file:
#     print(file.read())                          # This reads the entire file

# with open("example.txt", "r") as file:
#     print(file.readline())                      # This reads the first line

# with open("example.txt", "r") as file:
#     print(file.readlines())                      # This reads all the lines as a list



# Writing Files
# Methods: write(), writelines().
# with open("example.txt", "w") as file:
#     file.write("Hello World!\n")                                        # This overwrites the entire file, write() writes only the first line

# with open("example.txt", "w") as file:
#     file.writelines(["Hello World!\n", "How are you today?\n"])         # This overwrites the entire file, writelines() writes multiple lines and [] put it as list



# Appending Files
# with open("example.txt", "a") as file:                                      # The only difference here was the Mode "a" which make the entire difference of not overwriting but appends or add new lines
#     file.write("Hello World!\n") 
#     file.writelines(["Hope you slept well\n", "How are you today?\n"]) 



#Deleting Files
import os                                                         # This relies on a special package built into python called os
if os.path.exists("example.txt"):
    os.remove("example.txt")





#FILE MODES
# Mode -  Description
# r - Read (default). File must exist for read to happen
# w - Write. Creates a new file or truncates an existing one.
# a - Append. Adds content to the end of the file.
# r+ -  Read and Write. File must exist
# x - Create a new file