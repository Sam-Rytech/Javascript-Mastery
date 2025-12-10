# import math
# print(round(2.6))
# print(math.fabs(-8.23))
# print(math.ceil(2))

# x = input("x: ")
# x= int(x)
# y = x + 1
# print(f"x: {x}, y: {y}")

# fruits = "Apple"
# print(fruits[-1:])

# temperature = 31
# if temperature > 30:
#     print("It's warm outside")
#     print("Drink water")
# elif temperature > 20:
#     print("A little bit warm")
# else:
#     print("It's cold out here")
# print("Done")

# age = 17

# message = "Eligible" if age >= 18 else "Not eligible"
# print(message)

# high_income = False
# good_credit = True

# if high_income and good_credit:
#     print("Eligible")
# else:
#     print("Not eligible")


# high_income = True
# good_credit = False

# if high_income or good_credit:
#     print("Eligible")
# else:
#     print("Not eligible")

# student = False
# if not student:
#     print("Eligible")
# else:
#     print("Not eligible")

high_income = True
good_credit = False
student = False

if (high_income or good_credit) and not student:
    print("Eligible")
else:
    print("Not eligible")