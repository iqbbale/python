# import random
# import string

# chars = " " + string.punctuation + string.digits + string.ascii_letters
# chars = list(chars)
# key = chars.copy()

# random.shuffle(chars)

# print(f"chars : {chars}")
# print(f"key   : {key}")

# # encrypt

# plain_text = input("Put Your Text To Encrpyt")
# text_encrypt = " "

# for i in plain_text:
#     ind = chars.index(i)
#     text_encrypt += key[ind]

# print(f"The originaly text : {plain_text}")
# print(f"The encrypt text   : {text_encrypt}")

# # Decrypt
# encrypt = input("Put Your Encrypt")
# plain_text = " "

# for i in encrypt:
#     idx = key.index(i)
#     plain_text += chars[idx]

# print(f"Encrypt text    : {encrypt}")
# print(f"Originally text : {plain_text}")

# hangman in python

# from wordlist import words
# import random

# # dictionary of key : ()
# hnagman_art = {0: ("   ",
#                    "   ",
#                    "   "),
#                1: (" o ",
#                    "   ",
#                    "   "),
#                2: (" o ",
#                    " | ",
#                    "   "),
#                3: (" o ",
#                    "/| ",
#                    "   "),
#                4: (" o ",
#                    "/|\\",
#                    "   "),
#                5: (" o ",
#                    "/|\\",
#                    "/  "),
#                6: (" o ",
#                    "/|\\",
#                    "/ \\"),}
    
# def display_man(wrong_guesses):
#     print("************")
#     for line in hnagman_art[wrong_guesses]:
#         print(line)
#     print("************")

# def display_hint(hint):
#     print(" ".join(hint))

# def display_answer(answer):
#     print(" ".join(answer))
    

# def main():
#     answer = random.choice(words)
#     hint = ["_"] * len(answer)
#     wrong_guesses = 0
#     guessed_letters = set()
#     is_running = True

#     while is_running:
#         display_man(wrong_guesses)
#         display_hint(hint)
#         guess = input("Enter A letter: ").lower()

#         if len(guess) != 1 or not guess.isalpha():
#             print("INVALID INPUT")
#             continue

#         if guess in guessed_letters:
#             print(f"{guess} is alredy guessed")
#             continue
        
#         guessed_letters.add(guess)
        
#         if guess in answer:
#             for i in range(len(answer)):
#                 if answer[i] == guess:
#                     hint[i] = guess
#         else:
#             wrong_guesses += 1

#         if "_" not in hint:
#             display_man(wrong_guesses)
#             display_answer(answer)
#             print("YOU WIN")
#             is_running = False

#         elif wrong_guesses >= len(hnagman_art) -1:
#             display_man(wrong_guesses)
#             display_answer(answer)
#             print("YOU LOSE!")
#             is_running = False

# if __name__ == "__main__":
#     main()

# object = A "bundel" of related artributed (variabel) and metods (functions)
#          Ex. phone, cup, book
#          You need a "class" to create many objects
# class = (blueprint) used to design the structure and layout of an object 

# from wordlist import Car

# car1 = Car("Lamborgini", 2029, "red", "2milion dollar")
# print(f"This Is {car1.name}, and will launcing on {car1.launcing}, the color is {car1.color}, and the cost {car1.charge}")

# from wordlist import Car

# car1 = Car("Mustang", 2004, "red", False)
# print(car1.for_sale)

# car2 =Car("COREVERD", 2007, "BLUE", True)
# print(car2.model)
# print(car2.year)
# print(car2.color)
# print(car2.for_sale)

# car1.drive()
# car2.stop()
# car1.descrip()

# class variable = shared among all instance of a class
#                  defined outside the constructor
#                  Allow you to share data among all objects created from that class

# class Student:

#     class__year = 2024
#     num_students = 0 

#     def  __init__(self, name, age):
#         self.name = name
#         self.age = age
#         Student.num_students += 1

# Student1 = Student("iqbal", 17)
# Student2 = Student("rich", 17)
# Student3 = Student("loyal", 17)
# Student4 = Student("best", 17)

# print(Student1.name)
# print(Student1.age)
# print(Student1.class__year)
# print(Student.num_students)

# print(f"graduating class of {Student.class__year} has {Student.num_students} students")
# print(Student1.name)
# print(Student2.name)
# print(Student3.name)
# print(Student4.name)

# inheritance = Allows a class to inherit attribute and methods from another class
#               Help with code reusability and extensibility 
#               Class Cild(parent)

# class Animal:
#     def __init__(self, name):
#         self.name = name
#         self.is_alive = True
    
#     def eat(self):
#         print(f"{self.name} is eating ")

#     def sleep(self):
#         print(f"{self.name} is sleeping")

# class Dog(Animal):
#     def speak(self):
#         print("DGUKGUK")

# class Cat(Animal):
#     def speak(self):
#         print("MIAWW")

# class Mouse(Animal):
#     def speak(self):
#         print("cicicit")

# dog = Dog("scooby")
# cat = Cat("bukbul")
# mouse = Mouse("KUNTOL")

# print(dog.name)
# print(dog.is_alive)
# dog.()
# dog.sleep()

# dog.speak()

# # multiple inheritance = inherent from more than one parent class
# #                        C(A, B)

# # multilevel intertance = inherent from a parent which inherent from another parents 
# #                         C(B) <- B(A) <- A

# class Animal:

#     def __init__(self, name):
#         self.name = name
#     def eat(self):
#         print(f"{self.name} is eating")

#     def sleep(self):
#         print(f"{self.name} is sleeping")

# class Prey(Animal):
#     def flee(self):
#         print(f"{self.name} is fleeing")

# class Predator(Animal):
#     def hunt(self):
#         print(f"{self.name} is hunting")

# class Rabbit(Prey):
#     pass

# class Hwak(Predator):
#     pass

# class Fish(Prey, Predator):
#     pass

# rabbit = Rabbit("Bugs")
# hwak = Hwak("Tony")
# fish = Fish("Nemo")
# print(rabbit.name)
# fish.hunt()

# super() = Function used in a child class to call methods from a parent class (superclass)
#           Allows you to extend the functionality of the inherited methods

# class Shape:
#     def __init__(self, color, is_filled):
#         self.color = color
#         self.is_filled = is_filled

#     def describe(self):
#         print(f"it's {self.color} and {'filled' if self.is_filled else 'not filled'}")

# class Circle(Shape):
#     def __init__(self, color, is_filled, radius):
#         super().__init__(color, is_filled)
#         self.radius = radius

#     def describe(self):
#         super().describe()
#         print(f"it is a circle with an area of {3.14 * self.radius * self.radius}cm")

# class Square(Shape):
#     def __init__(self, color, is_filled, width):
#         super().__init__(color, is_filled)
#         self.width = width

#     def describe(self):
#         super().describe()
#         print(f"it is a Square with an area of {self.width * self.width}cm")

# class Triangle(Shape):
#     def __init__(self, color, is_filled, width, height):
#         super().__init__(color, is_filled)
#         self.width = width
#         self.height = height

#     def describe(self):
#         super().describe()
#         print(f"it is a Triangle with an area of {self.width * self.height / 2}cm")

# circle = Circle(color="red",is_filled=True, radius=5)
# square = Square(color="blue",is_filled=False, width=6)
# triangle = Triangle(color="yellow",is_filled=False, width=10, height=90)
# triangle.describe()
# print(circle.color)
# print(circle.is_filled)
# print(f"{circle.radius}cm")
# print(square.color)
# print(square.is_filled)
# print(f"{square.radius}cm")
# print(triangle.color)
# print(triangle.is_filled)
# print(f"{triangle.width}cm")
# print(f"{triangle.height}cm")


