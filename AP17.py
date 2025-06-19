def maxMultipl(arr):
    if len(arr) == 2:
        return arr

    max1 = max(arr)
    arr.remove(max1)
    max2 = max(arr)

    min1 = min(arr)
    arr.remove(min1)
    min2 = min(arr)

    if (max1*max2 > min1*min2):
        return max1, max2
    else:
        return min1, min2

arr = list(map(int, input().split()))
ans = maxMultipl(arr)
print(min(ans[0], ans[1]), max(ans[0], ans[1]))



