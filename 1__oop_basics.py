

# class Dog:
#     # Attributes
#     species = "Canine"

#     # Method
#     def bark(self):
#         return "Woof Woof!"
    

# my_dog = Dog()
# print(my_dog.species)
# print(my_dog.bark())


# Attributes in Classes
# Instance Attributes: these are attributes that belongs to a specific object. They are only available when initialized. For example:
class Dog:
  def __init__(self, name, age):        #the parameter here "self" refers to the 'class Dog' itself. python will ignore it and move to the second parameter
      self.name = name            #instance attribute
      self.age = age              #instance attribute


my_dog = Dog("Buddy", 4)
print(my_dog.name)
print(my_dog.age)



# Attributes in Classes
# Instance Attributes: these are shared across all instances of class. For example:
class Dog:
      species = "Canine"


dog1 = Dog()
dog2 = Dog()
print(dog1.species)
print(dog2.species)



# # Methods in Classes
# # Methods are functions defined inside a class. They operate on instance or class attribute
# # For Example:
# class Dog:
#       def __init__(self, name, age):
#           self.name = name
#           self.age = age

#       def bark(self):
#           print(f"{self.name} says Woof!")          # returns: Buddy says Woof!


# my_dog = Dog("Buddy", 3)
# my_dog.bark()




# # Assignment 1
# class Car:
#       def __init__(self, brand, color):
#         self.brand = brand
#         self.color = color

#       def start_engine(self):
#         print("Engine Started!")

#       # def start_engine(self):
#       #    print(f"{self.color} {self.brand} Engine Started!")



# # Creating an instance of the class
# my_car = Car("Toyota", "Red")

# # Calling the method
# my_car.start_engine()  # Outputs: Engine Started        
          
          

# # Assignment 2
# class Student:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age

#     # Renamed to match the prompt's instructions
#     def introduce(self):
#         print(f"Hello, my name is {self.name} and I am {self.age} years old.")

# # Creating an instance of the class (stored in a clear variable)
# student1 = Student("Dayo", 16)

# # Calling the method on the instance using dot notation
# student1.introduce()

# create a python class student with attributes for name and age, ans a method introduce that prints the student's details