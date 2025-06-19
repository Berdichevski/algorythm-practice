a = int(input())
b = int(input())
n = int(input())
m = int(input())

max1 = (1 + a) * n + a
max2 = (1 + b) * m + b
min1 = max1 - 2*a
min2 = max2 - 2*b

if (min1 > max2) or (min2 > max1):
    print(-1)
else:
    print(max(min1, min2), min(max1, max2))