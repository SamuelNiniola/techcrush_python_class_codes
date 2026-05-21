#FOR LOOPS
# for i in range(5):
#     print(i)            #Output = 01234


#continue (To skip value 0)
# for i in range(5):
#     if i == 0:
#         continue
#     print(i)               #Output = 1234


# #break (to top the running at 3)
# for i in range(5):
#     if i == 3:
#         break
#     print(i)               #Output = 012 (will run the values before 3)


# #to include 3 in the break, the positioning matters. just place the break command after print (to top the running at 3)
# for i in range(5):
#     print(i)   
#     if i == 3:
#         break                  #Output = 0123 (will include 3 and break there)
    


# #Using List
# listOfThings = ["apple", "Eba", "Mango", "Pupuru"]
# for food in listOfThings:
#     print(food)


# listOfNumbers = [3, 2, 6, 68, 56, 100]
# for numbers in listOfNumbers:
#     print(numbers)


#WHILE LOOPS
# count = 0
# while count < 5:
#   print(count)
#   count += 1        #never forget this increament part else the output will run forever



# count = 0
# while count < 5:
#     count += 1
#     if (count == 3):      
#       continue            #this will make the count skip 3 and continue to the next count
#     print(count)


count = 0
while count < 5:
    count += 1
    if (count == 3):      
      break           #this will break the count at 3 
    print(count)