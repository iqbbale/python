# bismillah allah always with me!
# pholimorphism = Greek word that means to "have many forms or faces"
#                 Poly = Many , Mophe = Form 

#                 TWO WAYS TO ACHIEVE POLYMORPHISM
#                 1. Inheritance = An  object could be treated of the same type as a parent class
#                 2. "Ducl typing" =  Object must have necessary attributes/methods

# from abc import ABC, abstractmethod

# class Shape:
    
#     @abstractmethod
#     def area(self):
#         pass

# class Circle(Shape):
#     def __init__(self, radius):
#         self.radius = radius

#     def area(self):
#         return 3.14 * self.radius ** 2

# class Square(Shape):
#     def __init__(self, side):
#         self.side = side

#     def area(self):
#         return self.side ** 2

# class Triangle(Shape):
#     def __init__(self, base, height):
#         self.base = base
#         self.height = height

#     def area(self):
#         return self.base * self.height * 0.5

# class Pizza(Circle):
#     def __init__(self, topping, radius):
#         super().__init__(radius)
#         self.topping = topping

# shapes = [Circle(4), Square(5), Triangle(6,7), Pizza("Pancake", 15)]

# for shape in shapes:
#     print(f"{shape.area()}cm^2") 

# Duck typing = Another way to achive polymorphism beside Inheritance
#               Object must have the minimum necessary attributes/metods 
#               "if it looks like a duck and quacks like a duck, it must be a duck"

# class Animal:
#     alive = True

# class Duck(Animal):
#     def speak(self):
#         print("QUAK")

# class Dog(Animal):
#     def speak(self):
#         print("GUKGUK")

# class Bird(Animal):
#     def speak(self):
#         print("KIKIKIK")

# animals = [Duck(), Dog(), Bird()]

# for animal in animals:
#     animal.speak()
#     print(animal.alive)

# Static methods = A method that belong to a class rather than any object from that class (instance)
#                  usually used for general utility functions

# Inheritance methods = Best for operations on instance of the class (objects)
# Stastic methods = Best for utility functions that do not need access to class data 

# class Employe:
#     def __init__(self, name, position):
#         self.name = name
#         self.position = position

#     def get_info(self):
#         return f"{self.name} = {self.position}"

#     @staticmethod
#     def is_valid_position(position):
#         valid_position = ["Manager", "Chaser", "Cook", "Janitor"]
#         return position in valid_position


# em = Employe("Timothy", "Founder Flooq")
# em2 = Employe("Kalimasada", "Trader AC")

# print(em.get_info())
# print(Employe.is_valid_position("Manager"))

# Class methods = Allow operations related to the class itself
#                 Take (cls) as the first parameter, which represents the class itself

# class Student:

#     count = 0
#     total_gpa = 0

#     def __init__(self, name, gpa):
#         self.name = name
#         self.gpa =  gpa
#         Student.count += 1
#         Student.total_gpa += gpa

#     def get_info(self):
#         return f"{self.name} = {self.gpa}"

#     @classmethod
#     def get_count(cls):
#         return f"TOTAL STUDENT IN THE CLASS IS {cls.count}"

#     @classmethod
#     def get_average_gpa(cls):
#         if cls.count == 0:
#             return 0
#         else:
#             return f"AVERAGE GPA THE STUDENT IN THE CLASS IS {cls.total_gpa / cls.count:.2f}"

# student1 = Student("IQBAL", 4.00)
# student2 = Student("DWI", 3.90)
# student3 = Student("BUNGGA", 3.90)
# print(Student.get_count())
# print(Student.get_average_gpa())

# Magic methods = Dunder methods (double underscore) __init__, __str__, __eq__
#                 They are automatically called by many of pyhton's built-in operations 
#                 They allow defelopers to define or costumize the behavior of objects

# class Book:

#     def __init__(self, title, author, num_pages):
#         self.title = title
#         self.author = author
#         self.num_pages = num_pages

#     def __str__(self):
#         return f"{self.title} by {self.author}"

#     def __eq__(self, other):
#         return self.title == other.title and self.author == other.author

#     def __lt__(self, other):
#         return self.num_pages < other.num_pages

#     def __gt__(self, other):
#         return self.num_pages > other.num_pages

#     def __add__(self, other):
#         return f"{self.num_pages + other.num_pages} pages" 

#     def __contains__(self, keyword):
#         return keyword in self.title or keyword in self.author

#     def __getitem__(self, key):
#         if key == "title":
#             return self.title
#         if key == "author":
#             return self.author
#         if key == "num_pages":
#             return self.num_pages
#         else:
#             return f"key {key} was not found"

# book1 = Book("The Hobbit", "J.R.R Tolkien", 310)
# book2 = Book("Haryy Potter and The Philosopher's Stone","J.k Rowling", 223)
# book3 = Book("The Lion, the witch and the wardrobe", "C.S Lewis", 173)

# print(book3)
# print(book1 == book2)
# print(book2 + book3)
# print("Lion" in book3)
# print(book1['num_pages'])
# print(book1['audio'])

# @property = decorator used to define a method as a property (it can be accessed like an artribute)
#             benefit : add additional logic when read, write or delete attributes
#             Given your getter, setter, and deleter method

# class Rectangle:
#     def __init__(self, height, width):
#         self._height = height
#         self._width = width

#     @property
#     def width(self):
#         return f"{self._width:.1f}cm"

#     @property
#     def height(self):
#         return f"{self._height:.1f}cm"

#     @height.setter
#     def height(self, new_height):
#         if new_height > 0:
#             self._height = new_height
#         else:
#             return 0
            
#     @width.setter
#     def width(self, new_width):
#         if new_width > 0:
#             self._width = new_width
#         else:
#             return 0 

#     @height.deleter
#     def height(self):
#         print( "HAVE BEEN DELET")
#         del self._height

#     @width.deleter
#     def width(self):
#         print("HAVE BEEN DELET")
#         del self._width


# rectangle = Rectangle(3,4)
# rectangle.width = 7

# print(rectangle.width)
# del rectangle.width


# Decorate = A funtion that extends the behavior of another function
#            without modifying the base function
#            pass the base function as an argument to the decorator

# def food(func):
#     def wrapper(*args, **kwargs):
#         print("This is you food 🍔")
#         func(*args, **kwargs)
#     return wrapper

# def ice_cream(func):
#     def wrapper(*args,**kwargs):
#         print("This is your ice cream 🍨")
#         func(*args,**kwargs)
#     return wrapper

# @food
# @ice_cream
# def drink(func):
#     print(f"This is your drink {func}")

# drink("ice teah")

# Exception = An event that interrupts the flow of a program 
#             (ZeroDivisionError, TypeError, ValueError)
#             1.try, 2.except, 3.finally

# try:
#     number = int(input("Put Your Number"))
#     result = 10 / number
# except ZeroDivisionError:
#     print("You Can't To Put Less Than Zero")
# except ValueError:
#     print("You Can't Input Value")
# else:
#     print(f"Program have been done {result}")
# finally:
#     print("conratulation")

# Python file detection

# import os 

# file_path = "test.txt"
# file_path = "test.pdf" (this is will be going to else)
# file_path = "stuff/test.txt"
# file_path = "C:\\Users\\iqbal\\Desktop\\test.txt"
# file_path = "C:/Users/iqbal/Desktop/test.txt"
# file_path = "C:/Users/iqbal/Desktop/pythin"

# if os.path.exists(file_path):
#     print(f"The location {file_path} exists ")

#     if os.path.isfile(file_path):
#         print("That is a file")
#     elif os.path.isdir(file_path):
#         print("That is a directory")
# else:
#     print("That location dosen't exist")

# os.path.exists() check wheter it exsist or not
# os.path.isfile () check wheter it file or no
# os.path.isdir see the file  melihat isi direktori 