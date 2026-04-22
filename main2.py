# # pyhton compound interest calculate (menghitung bunga majemuk )
# 0
# trading = 0
# win_rate = 0
# time_frame = 0

# while trading <= 0 :
#     trading = float(input("Put Your Trading: "))
#     if trading <= 0:
#         print("BE BETTER THEN PASS")

# while win_rate <= 0:
#     win_rate = float(input("Put Your Win Rate In Trading: "))
#     if trading <= 0:
#         print("BE PATIENT OKEI")

# while time_frame <= 0 :
#     time_frame = int(input("Your Time Frame: "))
#     if time_frame <= 0 :
#         print("YOUR TIMEFRAME SO SHORT")

# total = trading * pow((1 + win_rate /100),time_frame ) 
# print(f"this is your total bro ${total}")

# # for loop = excecute a block of code a fixed number of times
# #           you can iterate over a  range, string, sequence, etc

# credit_chart = "123-456-789"

# for x in credit_chart:
#     print(x, end="")

# for x in range(1,20):
#     if x == 12:
#         continue
#     print(x)

# # make alaram
# import time

# my_alaram = int(input("Put your stopwatch"))

# for x in range(my_alaram,0, -1):
#     second = x % 60
#     minutes = int(x / 60)%60
#     hours = int(x / 3600) % 60 
#     print(f"{hours:02}:{minutes:02}:{second:02}")
#     print("TIME OUT")
#     time.sleep(1)


# nested loop = A loop whitin another loop (outer, inner)
#               outer loop:
#                   inner loop:

# for x in range(1, 10):
#     print(x, end="-")

# row = int(input("Put Your Row! "))
# column = int(input("Put Your Column! "))
# symbol = input("Put Your Symbol! ")

# for i in range(row):
#     for x in range(column):
#         print(symbol, end=" ")
#     print()

# collection = single "variable" used to store multiple values
#   LIST = [] ordered and changeable. duplicates OK
#   SET  = {} unordered and immutable, but Add/Remove OK. NO duplicates
#   TUPLE= () ordered and unchangeable. Duplicates OK. FASTER

# fruits = ["apple", "orange", "bannaa", "coconut"]
# fruits = {"apple", "orange", "bannaa", "coconut"}
# fruits = ("apple", "orange", "bannaa", "coconut")

# print(dir(fruits))
# print(help(fruits))
# print(len(fruits))
# print("coconut" in fruits)

# this is to []
# furits[0] = "pinaples"
# fruits.append("pinaple")
# fruits.remove("apple")
# fruits.insert(0, "pinaples")
# fruits.sort()
# fruits.reverse()
# fruits.clear()
# print(fruits.index("apple"))
# print(fruits.count("apple"))
# print(fruits)
# end in this

# this is to {}
# fruits.add("pinaple")
# fruits.remove("apple")
# fruits.pop()
# fruits.clear()
# print(fruits)
# end in this{}

# () now this
# print(fruits.index("apple"))
# print(fruits.count("coconut"))

# print(fruits)
# end ()

# print(furits)
# for fruit in fruits:
#     print(fruit, end=" ")

# shoping chart

# things = []
# prices = []
# total = 0

# while True:

#     thing = input("choice whtever you want!(q to quit) ")

#     if thing == "q":
#         break
#     else:
#         price = float(input("put the price! "))
#         things.append(thing)
#         prices.append(price)
# print("---------TOTAL----------")

# for x in things:
#     print(x, end=" ")
# print()

# for y in prices:
#     total += y
# print(f"this is your total structure: {total}")

# 2dlis = dimension

# fruits =     ["apple", "orange", "banana", "coconut"] 
# vegetables = ["celery", "carrots", "potatoes"]
# meast =      ["chiken", "fish", "turkey"]

# groceries = [(fruits), (vegetables), (meast)]
# print(groceries[0][3])

# or like this

# groceries = ({"apple", "orange", "banana", "coconut"} ,
#              {"celery", "carrots", "potatoes"}, 
#              {"chiken", "fish", "turkey"})

# for x in groceries:
#     for y in x:
#         print(y, end=" ")
#     print()

# # # list study colection in python

# num = ({1,2,3},
#        {4,5,6},
#        {7,8,9},
#        {"*",0,"#"})

# for no in num:
#     for nu in no:
#         print(nu, end=" ")
#     print()

# # python quizz game

# questions = ("how many elements are in the periodic table?: ", 
#              "Which animal lays the largest eggs?: ",
#              "What is the most abudant gas in earth's atsmospher?: ",
#              "How many bones are in the human body?: ",
#              "Which planet in the solar system is the hottest?: ")
# options = (("A. 116", "B. 117", "C. 167","D. 199"),
#           ("A. chiken", "B. bird", "C. crocodile","D. camel"),
#           ("A. Nitrogen", "B.Oxygen ", "C. Carbon-Dioxida","D. Hydrogen"),
#           ("A. 206", "B. 207", "C. 208","D. 209"),
#           ("A. Mercury", "B. Jupiter", "C. Earth","D. Sartunus"),)

# answers = ["A", "D", "C", "B","A"]
# guesses = []
# score = 0
# questions_num = 0

# for i in questions:
#     print(i)
#     for x in options[questions_num]:
#         print(x)
    
#     guess = input("Put Your Answer! ").upper()
#     guesses.append(guess)
#     if guess == answers[questions_num]:
#         print("CORRECT!")
#         score += 1
#     else:
#         print("INCORECT")
#         print(f"The Right Numbe Answer is {answers[questions_num]}")
#     questions_num += 1
#     print()

# print("------------------------")
# for answer in answers:
#     print(answer, end=" ")
# print()

# print("---------GUESS-----------")
# for guess in guesses:
#     print(guess, end=" ")
# print()

# print("----------SCORE-----------")
# score = int(score / len(questions) * 100)
# print(f"YOUR SCORE NOW {score}%")


# dictionary = collection of {key:value} pairs
#              ordered and changeable. No duplicates

# capitals = {"USA": "Washington D.C",
#            "India": "New Delhi",
#            "China": "Beijing",
#            "Russia": "Moscow"}

# print(capitals.get("Japan"))

# if capitals.get("india"):
#     print("tht capitals exist")
# else:
#     print("the capitals is noting")

# capitals.update({"Germany": "Berlin"})
# capitals.update({"USA": "DESTROI"})
# print(capitals.pop("China"))
# print(capitals.popitem())
# print(capitals.clear())

# keys = capitals.keys()

# for key in capitals.keys():
    # print(key)

# value = capitals.values()
# print(value)

# for value in capitals.values():
#     print(value)

# for key in capitals.keys():
#     print(key)

# items = capitals.items()
# for key, value in capitals.items():
#     print(f"{key}: {value}")

# # conssesion stand program

# menu = {"pizza": 3.00,
#         "nachos": 4.50,
#         "popcron": 6.00,
#         "friess": 2.50,
#         "chips": 1.00,
#         "pretzel": 3.50,
#         "soda": 3.00,
#         "lemonade": 4.25}

# cart = []
# total = 0

# for key, value in menu.items():
#     print(f"{key:10}:{value}")

# while True:

#     food = input("Put Your Order!(Q to Quit)! ").lower()

#     if food == "q":
#         break
#     elif menu.get(food) is not None:
#         cart.append(food)
# print()

# print("------ORDER-------")
# for i in cart:
#     print(i, end=" ")
# print()

# print("-------TOTAL------")
# for i in cart:
#     total = total + menu.get(i)
# print(f"This is your total: {total}")