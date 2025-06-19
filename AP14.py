def locMaxCounter(arr):
    counter = 0
    for i in range(1, len(arr) - 1):
        if (arr[i] > arr[i + 1]) and (arr[i] > arr[i - 1]):
            counter += 1
    return counter

arr = list(map(int, input().split()))
print(locMaxCounter(arr))

