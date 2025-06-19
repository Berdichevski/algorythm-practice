import math

k1, m, k2, p2, n2 = map(int, input().split())
n2 += (p2-1) * m

if (k2<n2):
    print(-1, -1)

else:
    if (n2==1):
        if (m==1):
            print(0, 1)
        else:
            print(0, 0)

    else:
        kPerFloor = math.ceil(k2/n2)
        absFloor = math.ceil(k1/kPerFloor) #абсолютным этажом
        # назовем этаж, на котором квартира оказалась бы, если
        # поставить все подъезды друг на друга.


        p1 = 1
        while (absFloor > m):
            absFloor -= m
            p1 += 1

        print(p1, absFloor)

