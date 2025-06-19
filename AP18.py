def maxMultipl(arr):
    if len(arr) == 3:
        return arr

    max1 = max(arr)
    arr.remove(max1)
    max2 = max(arr)
    arr.remove(max2)
    max3 = max(arr)

    min1 = min(arr)
    arr.remove(min1)
    min2 = min(arr)

    if (max1*max2*max3 > min1*min2*max1):
        return max1, max2, max3
    else:
        return min1, min2, max1

arr = list(map(int, input().split()))
ans = maxMultipl(arr)
print(ans[0], ans[1], ans[2])



