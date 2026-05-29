# Inheritance

# # Example
# class Parent:
#       def greet(self):
#           print("Hello Friends, This is from the parent class!")


# # Inheritance
# class Child(Parent):
#      pass

# # Sub-inheritance (Multilevel Inheritance)
# class SpecificChild(Child):
#      pass


# # child_obj = Child()
# # child_obj.greet()

# child_obj = SpecificChild()
# child_obj.greet()



# Using the super() function in inheritance

# # Example:
# class Animal:
#   def __init__(self, name):
#     self.name = name


#     def sound(self):
#         print("Animals make sounds!")

# class Cat(Animal):
#   def __init__(self, name, breed):
#       super().__init__(name)              #This is accessing the parent class constructor
#       self.breed = breed

#   def sound(self):
#           print(f"{self.name} meow!")

#   def height(self):
#         return "2 feet"

# cat = Cat("Brandy", "British Shorthair")
# cat.sound()
# print(cat.height())




# # Assignment

# # Define a class vehicle attributes brand and model. 
# # create a subclass Car that adds an attribute seat and methodcar_details to display all details.


# class Vehicle:
#     def __init__(self, brand, model):
#         self.brand = brand
#         self.model = model

# class Car(Vehicle):
#     def __init__(self, brand, model, seat):
#         # Initialize attributes from the parent (Vehicle) class
#         super().__init__(brand, model)
#         # Add the new attribute specific to Car
#         self.seat = seat

#     def car_details(self):
#         # Display all the details of the car
#         print(f"Car Brand: {self.brand}")
#         print(f"Car Model: {self.model}")
#         print(f"Car No. of Seats: {self.seat}")

# # Example Usage:
# my_car = Car("Peugeot", "406", 5)
# my_car.car_details()


## Assignment 2
# Define a class vehicle attributes brand and model. 
# create a subclass Car that adds an attribute seat and methodcar_details to display all details.


class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

class Employee(Person):
    def __init__(self, name, age, salary):
        # Initialize attributes from the parent (Person) class
        super().__init__(name, age)
        # Add the new attribute specific to employee
        self.salary = salary

    def show_details(self):
        # Display all the details of the employee
        print(f"Employee Name: {self.name}")
        print(f"Age: {self.age}")
        print(f"Salary: {self.salary}")

# Example Usage:
my_employee = Employee("Sandra", "24 Years", "$1500")
my_employee.show_details()