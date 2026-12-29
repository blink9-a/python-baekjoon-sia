# 2525
a, b = map(int, input().split())
c = int(input())

a += c // 60
b += c % 60

if b >= 60:
    a += 1
    b -= 60

if a >= 24:
    a -= ((a // 24) * 24)

print(a, b)


# 2480
a, b, c = map(int, input().split())

if a == b == c:
    print(10000 + a * 1000)
elif a == b or a == c:
    print(1000 + a * 100)
elif b == c:
    print(1000 + b * 100)
else:
    print(max(a, b, c) * 100)
