#x = "Hello, World!"

# print(x[0])       # H
# print(x[ :5])     # Hello (meaning it printed from (0-4) indexing)
# print(x[2:5])     # llo
# print(x[ :6])     # Hello,
# print(x[7: ])     # Africa! (printed from index 7, i.e. A till the end)


#print(x[-5:-2])     # orl (negative value is counted from the end of the value backwards (i.e. !=-1, d=-2, l=-3... the value of o remains constant))
#print(x[-6:-1])      # World (I also discovered that you can only print from left to right here, and not right to left)


# y = "Hello there"   # string

# print(y.upper())          # HELLO THERE
# print(y.lower())          # hello there
# print(y.capitalize())     # Hello there
# print(y.title())          # Hello There

# # Check Boolean
# print(y.startswith("H"))   #True
# print(y.startswith("T"))   #False


# STRIPPING, REPLACE & SPLIT
# z = " Hello there "
# print(z.strip())            #helps remove leading(front) and trailing(back) whitespaces
# print(z) #whitespaces not removed


u = "Hello Ghere"
# print(u.replace("G", "T"))  # for replacing character

# v = "Jane, Doe, John"
# print(v.split(", "))        # returns ['Jane', 'Doe' 'John']


#CONCATENATION
# a = "Hello"
# b = "There"
# c = " "
# d = a + b
# e = a + " " + b
# f = a + c + b
# print(d)          #return is HelloThere
# print(e)          #return is Hello There
# print(f)          #return is Hello There


# using FORMARTING f
# name = "Sam Ninie"
# age = "35"
# info = f"My name is {name}. I am {age} years old."
# print(info)

#CALCULATIONS can also be done in FORMATTING
# cells = f"There are {4 * 5} cells in the police station"
# print(cells)


# #Escaping Characters
# escaped = 'You are a \"beginner\" in web development'
# print(escaped)

#USING \n, \r, \t functions
weFormat = '''I am trying my best. \n\tHowever, I need to practice everyday. \n\rOkay, we are good.'''
print(weFormat)

#  Note that:
# \n is for New line 
# \t is for tab 
# \r is for Return(Enter Key)


# USING (len)
print (len(u))
