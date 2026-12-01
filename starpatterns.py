# 1. print square of n

# def print_square(n: int):
#     for i in range(1,n+1):   # 
#         star = "*"*n
#         print(star)

# print_square(5)


# Printing a star rectangle

# m = int(input("enter the no of cols: "))
# n = int(input("no of rows: "))

# for i in range(n):
#     for j in range(m):
#         print("*",end="")
#     print()
n = int(input())

for i in range(1,n+1):
    for j in range(i):
        print("*",end="")
    print()