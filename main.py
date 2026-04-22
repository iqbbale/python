# # # string
# name = "iqbal"
# age = 17
# addres = "jember"
# study = "informatika engginering"

# print(f"hello my name is {name}, and now my age is {age}, and i now living in {addres}, bcs i want to continue my study in major {study}")

# # # boolean
# i_have_eat = True
# i_not_smoking = True

# if i_have_eat:
#     print("yess i have")
# else:
#     print("no i not eat yet")

# if i_not_smoking:
#     print("im not smoking bcs it will make me sesek")
# else:
#     print("yeyeys")

# # # calculation 
# square = 30
# length = 15
# high = 15
# totall = square / length * high

# print(f"this is teh totally form this {totall}") 
# # float 
# angka = 9082
# modulus = 87
# total = float(angka % pembaginya)

# print(f"this is the amont frnom this {total}")

# #math circle
# import math

# radius = float(input("input your result from radius "))
# circumtance = 2 * math.pi * radius

# print(f"this is the result form your quetino {round(circumtance), 2} ")

# # kuadrat 

# amount = pow(4, 5)

# print(amount)

# # # math sqrt
# amount1 = 109.9
# average = 80
# totek = amount1 / average

# toootal = math.sqrt(totek)
# toott = math.ceil(amount1)
# toottt = math.floor(amount1)
# print(f"amount this {toootal:.2f}")
# print(f"hehe {toott}")

# # #varible

# nama = input('put your name broku')
# kelas= int(input("wht your class"))
# wht = input("wht the name present in english")

# print(nama)
# print(kelas)
# print(wht)

# # import math

# a = float(input("enter side a: "))
# b = float(input("enter side b: "))

# c = math.sqrt(pow(a, 2) + pow(b, 2))

# print(f"side C = {c}")

# # side other
# age = int(input("put your age"))

# if age > 100:
#     print("hello grandfather")
# elif age >= 18:
#     print("woo lest go to get the rich")
# elif age < 0:
#     print("you havent born yet")
# else:
#     print("im so sleppy")

# # side other
# response = input("would like food? (Y/N) ").upper()

# if response == "Y":
#     print("have some food?")
# else:
#     print("not food for you1")

# # other way
# name = input("enter your name")

# if name == "":
#     print("you did not put your name ")
# else:
#     print(f"hello {name}")

# # other way
# progamer = input("wheter you online now?(y/n) ").lower()

# if progamer == "y":
#     print("you online now")
# elif progamer == "n":
#     print("Your Offline now")
# else:
#     print("you offline now")

# # other way
# age  = int(input("please input your age"))

# if age >= 18:
#     print("you agee now? ")
# elif age >= 15:
#     print("you still cildern")
# elif age < 0:
#     print("you havent born yet")
# else:
#     print("kuntulll")


# #  calculate program from beginer

# operator = input("input this one  + - * / ! ")
# num1 = float(input("input num 1st number "))
# num2 = float(input("input num 2st in here"))

# if operator == "+":
#     print(num1 + num2)
# elif operator == "-":
#     print(num1 - num2)
# elif operator == "*":
#     print(num1 * num2)
# elif operator == "/":
#     print(num1 / num2)
# else:
#     print(f"{operator}, is not valid")

# # python weight converted

# operator = "you want to know you IMK?, lets answer this question "
# print(operator)
# heigh = float(input("input your heigh in here! "))
# weight = float(input("input your weight in here! "))
# total = heigh * heigh
# note = "cm = centi meter, m = meter"
# print(note)
# imk = input("cm or m ?")

# if imk == "cm" :
#     heigh = total / weight
#     print(f"your imk id {round(heigh)}")
# elif imk == "m":
#     heigh = total / weight
#     print(f"this is your imk {round(heigh)}")
# else:
#     print("sorry your imk is nod valid")

# # other ways
# unit = input("you want to check you farenheight? (c/f) ")
# temp = float(input("put your temporate "))

# if unit == "c":
#    unit = (round(temp * 9, 2)) /5 + 32
#    print(f"this is you farenheight {unit}")
# elif unit == "f":
#     unit = (round(temp - 32, 2)) * 5/9
#     print(f"this is you celcius {unit}")
# else:
#     print(f" sorry your input {temp} not avaiable")

# # logical operator = evaluate multipe condition (or, and, not)
# #               or = at least on condition must be true
# #               and = both condition must be true
# #               not = inversi the condition (not false, not true) 

# temp1 = float(input("input your temperature in here"))
# temp = int(input("put your teperature now ? "))
# is_hoot = False

# if temp1 > 28 or temp < 0 :
#     print("is so hoot")
# elif temp1 > 10 or  temp < 20 :
#     print("wheter your place down raily")
# else:
#     print("you so smart")

# other but same with on
# temp = 20
# is_HOOT = False

# if temp > 28 and is_HOOT:
#     print("is soo hoot now")
# elif temp >= 20 and is_HOOT:
#     print("iss warm")

# if temp > 28 and not is_HOOT:
#     print("is soo hoot now")
# elif temp >= 20 and not is_HOOT:
#     print("iss warmee")

# comditional expresion = A one-line shortcut for the if else statemen(ternary comdition)
#                         print or assign on two value based on a condition
#                         X if condition else Y

# wheater = int(input("piy your weather "))
# circumtance = "rally" if wheater >= 20 else "hot"
# print(circumtance)

# food = float(10000)
# result = "expensive" if food > 10000 else "cheap"
# print(result)

# # same us
# num1 = 10
# num2 = 4
# calculate = num1 * num2
# print("true" if calculate >= 39 else "false")

# # same but different question
# num = 5
# a = 6
# b = 7
# age = 18
# temporate = 20
# user_role = "admin"
# print( "positive" if num > 0 else "negative")
# result =  "even" if num % 2 == 0 else "odd"
# print(result)
# max_num =  a if a > b else b
# min_num =  a if a < b else b
# status = "adult" if age >= 18 else "chold"
# wheater = "hod" if temporate >= 20 else "cold"
# acces_level = "acces gifted" if user_role == "admin" else "you not get the accses so go on"

# print(acces_level)
# different
# result = len(name)
# result = name.find("l")
# result = name.rfind("r")
# name = name.capitalize()
# name = name.upper()
# name = name.lower()
# result = name.isdigit()
# result = name.isalpha()
# name = input("enter your full name")
# phone_number =input("enter your phone number ")
# result = phone_number.count("-")
# result = phone_number.replace( "-"," ")

# print(result)

# print(help(str))

# # validate user input excercise 
# # 1 username is no more than 12 character 
# # 2 username must not contain spaces
# # 3 username must not contain digits

# username = input("enter username ")
# username.isalpha()
# username.find(" ")

# if len(username) > 12:
#     print("your username can't be more than 12 character")
# elif not username.find(" ") == -1 :
#     print("your username can't contain spaces")
# elif not username.isalpha(): 
#     print("your username cab't contain number")
# else:
#     print(f"welcomee {username}") 

# index = accessing elements of a sequence using [] (index operator,)
#         [start : end : step]

# credit_number = "12334-5678-3190"

# print(credit_number[0])
# print(credit_number[:4])
# print(credit_number[5:9])
# print(credit_number[5:])
# print(credit_number[-1])
# print(credit_number[-3])
# print(credit_number[::2])
#  last_digit = credit_number[-4:]
# print(f"XXX-XXX-XXX-{last_digit}")
# credit_number = credit_number[::-2]
# print(credit_number)

# format specifiers = {value :flags} format a value based on what, flag are inserted
# :(number)f = round to that many decimal places (fixed point)
# :(number) = allocate that many space
# :03 = alocate and zero pad that many spaces
# :< = left justify
# :> = right justify
# :^ = center align
# :+ = use a plus sign to indicate positive value
# := = palce sign to leftmost position
# : = insert a space before positive numbers
# :, = comma separator

# number1 = 9000.189
# number2 = -3000.145672
# number3 = 1070.1834

# print(f"amount your number1: {number1:,}")
# print(f"amount your number2: {number2:,}")
# print(f"amount your number3: {number3:,}")

# # while loop = excecute some code WHILE some condition remains true

# name = input("enter your name")

# while name == "":
#     print("you didnt enter your name")
#     name = input("enter your name")
# print(f"Hello {name}")
# # other way
# age = int(input("put your age"))

# while age < 0:
#     print("age cant be negative")
#     age = int(input("put your age"))
# print(f"this is your age now? {age}")
# # other way
# food = input("enter food you like")

# while not food == "q":
#     print(f"ypu like {food}")
#     food = input("enter anothe food you like (q to quit): ")

# print("byee")

# # other way
# num = int(input("enter a number betwen 1 - 10"))

# while num < 1 or num > 10:
#     print(f"ohh right this is your num {num}")
#     num = int(input("enter a number betwen 1 - 10"))
