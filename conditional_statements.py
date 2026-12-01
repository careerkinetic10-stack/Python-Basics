# # conditional statements


# # student score, if score is below 60 Fail, 60-70 D, 70-80 C, 80-90 B, 90-100 A, invalid innput

# score = int(input("Enter the score of student: "))

# if score > 90 and score <= 100: # 105
#     print("A grade")
# elif score > 80:
#     print("B grade")
# elif score > 70:
#     print("c grade")
# elif score > 60:
#     print("D grade")
# elif score <= 60:
#     print("Fail")
# else:
#     print("Invalid input")

# check a leap year or not

# year = int(input("Enter the a choice of the year: "))

# if year % 4 == 0:
#     if year % 100 == 0:   # nested if
#         print("Not a leap year") 
#     else:
#         print("It is leap year")
# else:
#     print("Not a leap year")


num = int(input("Enter a num: "))

if num % 3 == 0 and num % 5 == 0:
    print("FizzBuzz")
elif num % 3 == 0:
    print("Fizz")
elif num % 5 == 0:
    print("Buzz")
else: 
    print(num)