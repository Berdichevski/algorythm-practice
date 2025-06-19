from math import sqrt

a = int(input())
b = int(input())
c = int(input())

d = b*b - 4*a*c

if (a==0) and (b==0) and (c==0):
    print("MANY SOLUTIONS")
elif (a==0) and (b==0):
    print("NO SOLUTION")
elif (a==0):
    print(-c/b)

if d < 0:
    print("NO SOLUTION")
elif d==0:
    print(-b/2*a)
else:
    x1 = (-b - sqrt(d)) / (2 * a)
    x2 = (-b + sqrt(d)) / (2 * a)
    if x1>x2:
        print(x2,x1)
    else:
        print(x1,x2)



