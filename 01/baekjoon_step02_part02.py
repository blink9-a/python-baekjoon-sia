# 2884
a, b = map(int, input().split())

if b < 45:
    if a == 0:
        a = 23
        b = b + 60
    else:
        a = a - 1
        b = b + 60

print(a, b - 45)


# 2884
a, b = map(int, input().split())

if b >= 45:
    print(a, b - 45)
elif a == 0 and b >= 45:
    print(23, b - 45)
elif a == 0 and b < 45:
    print(23, (b + 60) - 45)
else:
    print(a - 1, (b + 60) - 45)
