# iinterables = an object/colletion that can return its elements one at s time
#               allowing it to be interate over in a loop

# my_dictionary = {"A":1, "B":2, "C":3}

# for key, value in my_dictionary.items():
#     print(f"{key}:{value}")

# Membership operators = used to test whether a value or variable is found in a squence
#                       (string, list, tupple, or dictionary)
#                       1.in ,and 2.not in

# word = "appel"
# letter = input("guess a letter in the secreat word: ")

# if letter in word:
#     print(f"there is a {letter}")
# else:
#     print("are letter was not found")

# if letter not in word:
#     print("are letter was not found")
# else:
#     print(f"there is a {letter}")

# students = {"spombob", "patrick", "sandy"}

# student = input("enter the name student")

# if student in students:
#     print(f"the student {student}")
# else:
#     print("there is not found the student")

# if student not in students:
#     print("the student not found")
# else:
#     print(f"the student {student}")

# grades = {"sandy":"A",
#           "squidword":"b",
#           "spombob":"c"}

# student = input("enter the name student! ")

# if student in grades:
#     print(f"student {student}'s {grades[student]}")
# else:
#     print(f"student was nor found")

# email = "iqbal@gmail.com"

# if "@" in email and  "." in email:
#     print("Valid email")
# else:
#     print("invalid email") 

# List comprehension = A concise way to creat lists in python
#                      Compact and easir to read than traditional loops
#                      [expression for value in iterable if condition]

# doubles = [x * 2 for x in range(1, 11)]
# triples = [y * 3 for y in range(1, 11)]
# square = [z * z for z in range(1, 11)]

# print(triples)

# fruits = ["appel", "banana", "cococnut"]
# fruits = [fruit[0] for fruit in fruits]
# print(fruits)

# numbers = [1,-2,-3,-4,-5,-6]
# more_than = [num for num in numbers if num >= 0]
# less_than = [num for num in numbers if num <= 0]
# modulus = [num for num in numbers if num % 2 == 1]
# print(modulus)

# grades = [85, 42, 75, 90, 61, 30]
# passing_gradues = [grade for grade in grades if grade >= 76]

# print(passing_gradues)

# Match case statement (switch): An alternative to using many 'elif' statement
#                                excute some code if a value mathes a 'case'
#                                benefit :cleaner and syntax is more readable

#NB : | = or

# def is_weekend(day):

#     match day:

#         case "sunday" | "monday":
#             print("ALHAMDULILAH")
#         case "Trustday" | "Wednessday" | "Friday" | "Saturday":
#             print("MASYAALLAH")
# is_weekend("sunday")

# Module = a file containing code you want to include in your program
#          use "import" to include a module (built-in or your own)
#          usefull to break up a large program reusable separate files

# print(help("modules"))

# import math
# # import math as m
# # from math import e

# a, b ,c ,d = 1, 2, 3, 4

# print(math.e ** a)
# print(math.e ** b)
# print(math.e ** c)
# print(math.e ** d)

# import example

# result = example.pi
# result = example.square(3)
# result = example.cube(3)
# result = example.circumtance(3)
# result = example.area(3)

# print(result)

# variable scope = where a variable is visible and accesible
# scope resolution = (LEGB) local -> Enclosed ->Global ->Built-it

# def func1():
#     print(x)

# def func2():
#     print(x)

# x = 3

# func1()
# func2()

# from math import e

# def func1():
#     print(e)

# e = 3

# func1()

# python banking program

# def show_balance(balance):
#     print("************************")
#     print(f"Your balance is ${balance:.2f}")
#     print("************************")


# def deposite():
#     print("************************")
#     amount = float(input("Enter an amount to be deposite: "))
#     print("************************")

#     if amount < 0 :
#         print("************************")
#         print("that is not valid amount")
#         print("************************")
#         return 0
#     else:
#         return amount

# def withdraw(balance):
#     print("************************")
#     amount = float(input("Enter amount to be withdrwa: "))
#     print("************************")
    
#     if amount > balance:
#         print("************************")
#         print("Insufficient funds")
#         print("************************")
#         return 0
#     elif amount < 0:
#         print("************************")
#         print("Amount must be greathes than zero")
#         print("************************")
#         return 0
#     else:
#         return amount
#     print("************************")
    

# def main():
#     balance= 0 
#     is_running = True

#     while is_running:
#         print("Banking Progaram")
#         print("1. Show balance")
#         print("2. Deposite")
#         print("3. Withdraw")
#         print("4.Exit")

#         choice = input("Enter Your choice (1-4): ")

#         if choice == "1":
#             show_balance(balance)
#         elif choice == "2":
#             balance += deposite()
#         elif choice == "3":
#             balance -= withdraw(balance)
#         elif choice == "4":
#             is_running = False
#         else:
#             print("Thats its invalid choice")

#     print("Thanks You Have A Nice Day! ")

# if __name__ == '__main__':
#     main()

# python slot machine

import random

def spin_row():
    symbols = ['🍒', '🍉', '🍋', '🛎️', '🌟']

    return [random.choice(symbols) for _ in range(3)]


def print_row(row):
    print("*************")
    print(" | ".join(row))
    print("*************")

def get_payout(row, bet):
    if row[0] == row[1] == row[2]:
        if row[0] == '🍒':
            return bet * 3
        elif row [0] == '🍉':
            return bet * 4
        elif row [0] == '🍋':
            return bet * 5
        elif row [0] == '🛎️':
            return bet * 10
        elif row [0] == '🌟':
            return bet * 20
    
    return 0 

def main():
    balance = 100
    print("**********************")
    print("Welcome to pyhton slot")
    print("Symbols:🍒 🍉 🍋 🛎️ 🌟" )
    print("**********************")

    while balance > 0:
        print(f"current balance ${balance}")

        bet = input("Place your bet amount: ")

        if not bet.isdigit():
            print("please enter a valid number")
            continue
        bet = int(bet)

        if bet > balance:
            print("insufficient funds")
            continue

        if bet <= 0:
            print("bet must be greater than 0")

        balance -= bet

        row = spin_row()
        print("spining... \n")
        print_row(row)

        payout = get_payout(row, bet)

        if payout > 0:
            print(f"You won ${payout}")
        else:
            print("sorry you lost this round")

        balance += payout

        play_again = input("Do You Want Play Again? (y/n): ").upper()

        if play_again != "Y":
            break
    
    print("********************************************")
    print(f"Game over! your final balance is ${balance}")
    print("********************************************")


if __name__ == '__main__':
    main()