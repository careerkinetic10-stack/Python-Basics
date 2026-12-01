# for  i in range(5):
#     print(i)



# n = int(input("Enter a number: "))

# for i in range(n+1):
#     if i % 2 == 0:
#         print(i, "is even")


# def print_even(n: int) -> None:
#     for i in range(n + 1):
#         if i % 2 == 0:
#             print(i, "is even")

# num= int(input("Enter a number: "))
# print_even(num)


# def add_nums(n: int) -> int:
#     total = 0
#     for i in range(1,n + 1):
#         total += i
#     return total

# num= int(input("Enter a number: "))
# print(add_nums(num))



# def add_even(n: int) -> int:
#     total = 0
#     for i in range(1, n + 1):
#         if i % 2 == 0:
#             total += i
#     return total

# num = int(input("Enter a number: "))
# print(add_even(num))



# def calculator() -> None:
#     exit = False
#     while not exit:
#         user_input = int(input("1. addition, 2. sub, 3. Mul, 4. div, 0:exit"))
#         if user_input == 1:
#             num1 = int(input("Enter a number"))
#             num2 = int(input("Enter a number"))
#             print(num1, num2, "addition is", num1+num2)
#         elif user_input == 2:
#             num1 = int(input("Enter a number"))
#             num2 = int(input("Enter a number"))
#             print(num1, num2, "sub is", num1-num2)
#         elif user_input == 3:
#             num1 = int(input("Enter a number"))
#             num2 = int(input("Enter a number"))
#             print(num1, num2, "mul is", num1*num2)
#         elif user_input == 4:
#             num1 = int(input("Enter a number"))
#             num2 = int(input("Enter a number"))
#             print(num1, num2, "div is", num1//num2)
#         elif user_input == 0:
#             exit = True


# calculator()



# for i in range(1,11):
#     if i == 6:
#         continue
#     print(i)

for i in range(1,11):
    if i == 6:
        break
    print(i)