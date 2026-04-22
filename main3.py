# import random

# low = 1
# heigh = 100
# options = ("rock", "paper", "scrissors")
# cards = ["1", "2","3","4","5","6","7","8","9","J","Q","K","A"]

# number = random.randint(low, heigh)  nb:to int
# number = random.random()
# option = random.choice(options)  nb: to string tupple list
# random.shuffle(cards)
# print(cards)


# # python number guessing game
# import random

# lowest_num = 1
# highest_num = 100
# answer = random.randint(lowest_num, highest_num)
# guesses = 0
# is_running = True

# print("Welcome In This Game!")
# print(f"Please Select num around {lowest_num} and {highest_num} ")
# while is_running:

#     guess = input("Please Input The Number! ")

#     if guess.isdigit():
#         guess = int(guess)
#         guesses += 1
        
#         if guess < lowest_num or guess > highest_num :
#             print("number out side")
#             print(f"Please Select num around {lowest_num} and {highest_num} ")
#         elif guess > answer:
#             print("Number So Heigh")
#         elif guess < answer:
#             print("Number So Low")
#         else:
#             print("Congratss You Can Guess This")
#             print(f"You have mencet {guesses}")
#             print(f"The Answer Is {answer}")
#             is_running = False
        
#     else:
#         print("Invalid Number")
#         print(f"Please Input In {lowest_num} and {highest_num}")

# import random

# options = ("iqbal", "addar", "fathur")
# running = True

# while running:

#     player = None
#     computer = random.choice(options)

#     while player not in options:
#         print("Choice Your Partner")
#         player = input("put on of the name player (iqbal, adar, fathur)! ")
#         print(f"Player:{player}")
#         print(f"computer:{computer}")

#         if player == computer:
#             print("hmm the player same with computer")
#         elif player == "iqbal" and computer == "addar":
#             print("The best partner")
#         elif player == "addar" and computer == "fathur":
#             print("The balck hourse")
#         elif player == "fathur" and computer == "iqbal":
#             print("The bilionarie")
#         else:
#             print("Try Again")

#         if not input("will to continue? (y/n)").lower() == "y":
#             running = False

# import random

# print("\u25CF \u250C \u2500 \u2510 \u2502 \u2514 \u2518")
# ● ┌ ─ ┐ │ └ ┘

# "┌───────────┐"
# "│           │"
# "│           │"
# "│           │"
# "└───────────┘"

# dice_art = {
#     1: ("┌───────────┐",
#         "│           │",
#         "│     ●     │",
#         "│           │",
#         "└───────────┘"),
    
#     2: ("┌───────────┐",
#         "│         ● │",
#         "│           │",
#         "│  ●        │",
#         "└───────────┘"),

#     3: ("┌───────────┐",
#         "│  ●        │",
#         "│     ●     │",
#         "│        ●  │",
#         "└───────────┘"),

#     4: ("┌───────────┐",
#         "│  ●     ●  │",
#         "│           │",
#         "│  ●     ●  │",
#         "└───────────┘"),

#     5: ("┌───────────┐",
#         "│  ●     ●  │",
#         "│     ●     │",
#         "│  ●     ●  │",
#         "└───────────┘"),

#     6: ("┌───────────┐",
#         "│  ●     ●  │",
#         "│  ●     ●  │",
#         "│  ●     ●  │",
#         "└───────────┘")

# }

# dice = []
# total = 0
# num_of_dice = int(input("CEK! DICE "))

# for die in range(num_of_dice):
#     dice.append(random.randint(1,6))

# for x in range(num_of_dice):
#     for line in dice_art.get(dice[x]):
#         print(line)

# for line in range(5):
#     for die in dice:
#         print(dice_art.get(die)[line], end="")
#     print()

# for die in dice:
#     total += die
# print(total)

# # Function = A block of reusable code
# #            place () after the function name to invoke it

# def happy_birthday(name, age):
#     print(f"Happy brithday to {name}")
#     print(f"You are {age} old!")
#     print("Happy birthday to you!")
#     print()

# happy_birthday("Bro",20)
# happy_birthday("Steve",30)
# happy_birthday("Joe",25)

# same but differnt

# def display_invoice(username, amount, due_date):
#     print(f"Hello {username}")
#     print(f"Your bill of ${amount:.2f} is due: {due_date}")

# display_invoice("Iqbal", 60.00, "10/07")

# return = statement used to end a function
#          and send a result back to the caller

# def sum(x, y):
#     z = x + y
#     return z

# def multiplication(x, y):
#     z = x * y
#     return z

# def distribution(x, y):
#     z = x / y
#     return z

# def subtraction(x, y):
#     z = x - y
#     return z

# print(sum(3,4))
# print(multiplication(4,5))
# print(distribution(4,2))
# print(subtraction(3, 6))

# def creat_name(first, last):
#     first = first.capitalize()
#     last = last.capitalize()
#     return first + " " + last

# call_name = creat_name("iqbal", "dr")
# print(call_name)

# default arguments = A default value for certain parameters
#                     default is used when that argument is omitted
#                     make your functions more flexible, reduces # of arguments
#                     1. positional, 2.default, 3.keyword, 4.arbitrary

# def net_price(net_price, discount, tax):
#     return net_price * ( 1 - discount)  * (1+ tax)
# print(net_price(500, 0.50, 0.06))

# def net_price(list_price, discount = 0, tax = 0.05):
#     return list_price * (1 - discount) * (1 +tax)
# print(net_price(500,))
# print(net_price(500, 0.1))
# print(net_price(500, 0.1, 0))

# import time

# def stopwatch(end, start=0):
#     for x in range(start, end+1):
#         time.sleep(1)
#         print(x)
#     print("well done")
# stopwatch(20, 10)

# keyword arguments = an argument preceded by identifier
#                     help with readability
#                     order of arguments doesn't matter

# def hello(greating, title, first, last):
#     print(f"{greating} {title}{first}{last}")
# hello("Hallo",last="Dwi Rachmad",first="Iqbal", title="Mr")

# for x in range(1, 11):
#     print(x, end="-")

# print("1", "2","3","4","5" ,sep = "-")

# def get_phone(country, area, first, last):
#     return f"{country}-{area}-{first}-{last}"

# num_phone = get_phone(country=+62, area=889, first=988, last=212)
# print(num_phone, sep="-")

# *args      =allows you to pass multiple non-key arguments
# **kwargs(keyword argument)   =allows you to pass multiple keyword-arguments
#             * unpacking operator

# def add(*args):
#     total = 0
#     for x in args:
#         total += x
#     return total

# print(add(1, 5, 19))

# def name(*args):
#     for x in args:
#         print(x, end=" ")

# name("iqbal", "dwi", "rachmad")

# def address(**kwargs):
#     for key,value in kwargs.items():
#         print(f"{key:10}:{value}")

# address(nama="iqbal",
#         address="Trader and Wb3 and blockchain",
#         age=17,
#         money="unlimited")

# def introduction(*args,**kwargs):
#     for x in args:
#         print(x, end=" ")

#     if "nama" in kwargs:
#         print(f"{kwargs.get('nama')}, and my age {kwargs.get('age')}, my job exacly {kwargs.get('job')}")
#     else:
#         print("HALLO SALAH BOSKU")

# introduction("HALLO MY NAME IS",
#                 nama="iqbal",
#                 age=17,
#                 job="Trader and the owner of blockchain tecknology in indonesia")