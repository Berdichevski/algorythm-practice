def closestNum(n, arr, x):
    minDif = abs(x - arr[0])
    clNum = arr[0]
    for i in range(1, n):
        if abs(x - arr[i]) < minDif:
            minDif = abs(x - arr[i])
            clNum = arr[i]
    return clNum

n = int(input())
arr = list(map(int, input().split()))
x = int(input())

print(closestNum(n,arr,x))



