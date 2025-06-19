def monInc(arr):
    prev = arr[0]
    for i in range (1, len(arr)):
        if arr[i] <= prev:
            return "NO"
        prev = arr[i]
    return "YES"

a = list(map(int, input().split()))
print(monInc(a))


