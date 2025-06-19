def notARepFinder(arr):
    arr = arr[::-1]
    prevEl = arr[0]
    el = arr[1]
    counter = 0
    while (prevEl == el) and (counter < len(arr)-2):
        counter += 1
        prevEl = el
        el = arr[counter+1]
    return counter+2

def symmetrizer(n, s):
    if len(s) == 1:
        return ""
    pointer = n-notARepFinder(s)
    addition = []
    while (s != s[::-1]):
        s.append(s[pointer])
        addition.append(s[pointer])
        pointer -= 1
    return addition

def toString(arr):
    res = ""
    for i in range (len(arr)):
        res += str(arr[i]) + " "
    res = res[:-1]
    return res

n = int(input())
s = list(map(int, input().split()))
ans = symmetrizer(n,s)
print(len(ans))
print(toString(ans))
