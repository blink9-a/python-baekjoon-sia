# 1330
a, b = map(int, input().split())

if a > b:
    print(">")
elif a < b:
    print("<")
else:
    print("==")


# 9498
a = int(input())

if 100 >= a and a >= 90:
    print("A")
elif 89 >= a and a >= 80:
    print("B")
elif 79 >= a and a >= 70:
    print("C")
elif 69 >= a and a >= 60:
    print("D")
else:
    print("F")


# 2753
a = int(input())

if a % 4 == 0 and a % 100 != 0:
    print("1")
elif a % 400 == 0:
    print("1")
else:
    print("0")


# 14681
a = int(input())
b = int(input())

if a > 0 and b > 0:
    print(1)
elif a < 0 and b > 0:
    print(2)
elif a < 0 and b < 0:
    print(3)
else:
    print(4)
